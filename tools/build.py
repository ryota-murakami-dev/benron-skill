#!/usr/bin/env python3
"""共通の指示書の同期、スキルの構成チェック、プラットフォーム別の配布物の生成を行う。

1. shared/*.md を、各スキルと template/ の references/ にコピーする
2. 各スキルの SKILL.md に必須の見出しがあるか、evals/eval.json があるかなどを確認する
3. skills/ 以下のスキルから、プラットフォーム別の配布物を dist/ に生成する

生成物:
  dist/<name>.zip              スキルごとの SKILL.md 形式（Claude.ai・ChatGPT の Skills にアップロード）
  dist/gpt-gem/instructions.md カスタム GPT・Gemini の Gem の「指示」欄に貼る文章（共通の指示＋段階の案内）
  dist/gpt-gem/knowledge/*.md  同じくナレッジにアップロードするファイル（スキルごとに 1 ファイル）
  dist/all-in-one.md           指示とナレッジを 1 ファイルにまとめたもの（ファイルを添付できない環境・API 用）

使い方:
  python3 tools/build.py           # 同期・チェック・生成
  python3 tools/build.py --check   # 同期と dist/ が最新か・構成が正しいかを確認（問題があれば終了コード 1）
"""
import io
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
SHARED = ROOT / "shared"
TEMPLATE = ROOT / "template"
STAGE_ORDER = ["research", "analysis", "argument", "logic-check"]  # 並べる順。ここにないスキルは後ろに名前順で並べる
REQUIRED_SECTIONS = ["Scope", "Inputs", "Output", "Rules", "Workflow", "References"]
SYNC_HEADER = "<!-- このファイルは tools/build.py が shared/{name} からコピーします。直接編集せず、shared/{name} を編集してください。 -->\n"
GPT_INSTRUCTIONS_LIMIT = 8000  # カスタム GPT の「指示」欄の上限（文字数）
GEM_KNOWLEDGE_LIMIT = 10  # Gem にアップロードできるファイル数の目安
ZIP_DATE = (2026, 1, 1, 0, 0, 0)  # zip を毎回同じ内容にするための固定日時
ZIP_EXCLUDE = {"evals"}  # 配布物に含めないフォルダ（ベンチマーク用）


def split_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError("SKILL.md に YAML フロントマターがありません")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2).lstrip("\n")


def skill_dirs():
    dirs = [p.parent for p in SKILLS.glob("*/SKILL.md")]
    return sorted(dirs, key=lambda d: (STAGE_ORDER.index(d.name) if d.name in STAGE_ORDER else len(STAGE_ORDER), d.name))


def shared_files():
    return sorted(SHARED.glob("*.md"))


def skill_files(skill_dir):
    """配布物に含めるファイル（SKILL.md・evals/ 以外）。"""
    return sorted(
        p for p in skill_dir.rglob("*")
        if p.is_file() and p.name != "SKILL.md" and p.relative_to(skill_dir).parts[0] not in ZIP_EXCLUDE
    )


# ---------- 1. 同期 ----------

def sync_shared(check):
    """shared/*.md を各スキルと template/ の references/ にコピーする。check のときは差分の有無だけ返す。"""
    stale = []
    for d in [*skill_dirs(), TEMPLATE]:
        for src in shared_files():
            target = d / "references" / src.name
            expected = SYNC_HEADER.format(name=src.name) + src.read_text(encoding="utf-8")
            if target.exists() and target.read_text(encoding="utf-8") == expected:
                continue
            stale.append(target.relative_to(ROOT))
            if not check:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(expected, encoding="utf-8")
    return stale


# ---------- 2. 構成チェック ----------

def lint():
    """各スキルの構成を確認し、問題のリストを返す。"""
    problems = []
    for d in skill_dirs():
        rel = (d / "SKILL.md").relative_to(ROOT)
        try:
            meta, body = split_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
        except ValueError as e:
            problems.append(f"{rel}: {e}")
            continue
        if meta.get("name") != d.name:
            problems.append(f"{rel}: name（{meta.get('name')}）がフォルダ名（{d.name}）と一致しません")
        if not meta.get("description"):
            problems.append(f"{rel}: description がありません")
        headings = re.findall(r"^## (.+?)\s*$", body, re.M)
        for sec in REQUIRED_SECTIONS:
            if sec not in headings:
                problems.append(f"{rel}: 必須の見出し「## {sec}」がありません")
        if "references/common.md" not in body:
            problems.append(f"{rel}: 共通の指示（references/common.md）を参照していません")
        for target in re.findall(r"\]\(([^)#]+)\)", body):
            if not re.match(r"^[a-z]+://", target) and not (d / target).exists():
                problems.append(f"{rel}: リンク先 {target} がありません")
        ev = d / "evals" / "eval.json"
        if not ev.exists():
            problems.append(f"{d.relative_to(ROOT)}: evals/eval.json がありません（ベンチマーク用）")
        else:
            try:
                data = json.loads(ev.read_text(encoding="utf-8"))
                if data.get("skill") != d.name:
                    problems.append(f"{ev.relative_to(ROOT)}: skill がフォルダ名と一致しません")
                if not data.get("tasks") or not data.get("metrics"):
                    problems.append(f"{ev.relative_to(ROOT)}: tasks と metrics が必要です")
                for stage in data.get("input_from", []):
                    if not (SKILLS / stage / "SKILL.md").exists():
                        problems.append(f"{ev.relative_to(ROOT)}: input_from のスキル {stage} がありません")
            except json.JSONDecodeError as e:
                problems.append(f"{ev.relative_to(ROOT)}: JSON として読めません（{e}）")
    return problems


# ---------- 3. 配布物 ----------

def rewrite_links(text, here, skill_dir, name):
    """Markdown の相対リンクを、GPT・Gem 用の参照に書き換える。"""

    def repl(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+://", target) or target.startswith("#"):
            return m.group(0)
        path = (here / target).resolve()
        if path.name in {p.name for p in shared_files()} and path.parent.name in {"references", "shared"}:
            return f"指示文の「{label}」"
        try:
            rel = path.relative_to(skill_dir).as_posix()
        except ValueError:
            return label
        if path.suffix != ".md":  # スクリプトなどはナレッジに入らない（スキルとして入れた環境でだけ使える）
            return f"`{rel}`（スキルとして入れた環境でだけ使える）"
        return f"ナレッジファイル「{name}.md」の「{rel}」節"

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)


def build_zip(skill_dir, name, out):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for p in [skill_dir / "SKILL.md", *skill_files(skill_dir)]:
            info = zipfile.ZipInfo(f"{name}/{p.relative_to(skill_dir).as_posix()}", ZIP_DATE)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())
    (out / f"{name}.zip").write_bytes(buf.getvalue())


def build_knowledge(skill_dir, name, meta, body):
    """スキル 1 つを、ナレッジ用の 1 ファイルにまとめる。"""
    parts = [
        f"<!-- このファイルは tools/build.py が skills/{name}/ から生成します。直接編集しないでください。 -->\n",
        f"# スキル：{name}\n\n使う場面：{meta['description']}\n\n",
        rewrite_links(body, skill_dir, skill_dir, name).replace("\n## ", "\n### ").replace("\n# ", "\n## "),
    ]
    shared_names = {p.name for p in shared_files()}
    for p in skill_files(skill_dir):
        if p.suffix != ".md" or (p.parent.name == "references" and p.name in shared_names):
            continue
        rel = p.relative_to(skill_dir).as_posix()
        text = rewrite_links(p.read_text(encoding="utf-8"), p.parent, skill_dir, name)
        text = re.sub(r"^(#+) ", lambda m: "#" * min(len(m.group(1)) + 2, 6) + " ", text, flags=re.M)
        parts.append(f"\n\n## 「{rel}」節\n\n{text.strip()}\n")
    return "".join(parts)


def build_instructions(skills):
    rows = "".join(f"| {name} | ナレッジファイル「{name}.md」 | {meta['description'].split('。')[0]} |\n" for name, meta in skills)
    shared = "".join(
        "\n---\n\n" + re.sub(r"\[([^\]]+)\]\(([^)]+\.md)\)", "下の「Handoff format」", p.read_text(encoding="utf-8"))
        .replace("各スキルの SKILL.md", "各段階の手順のファイル").replace("SKILL.md", "各段階の手順のファイル").strip() + "\n"
        for p in shared_files()
    )
    return (
        "<!-- このファイルは tools/build.py が shared/ と skills/ から生成します。直接編集しないでください。 -->\n"
        "# 役割と使い方\n\n"
        "あなたは弁論（スピーチ・主張文・政策提言）の準備を手伝うアシスタントです。\n\n"
        "- まず下の「共通の指示」に従い、最初に範囲（どの段階まで行うか）を確認してください。\n"
        "- 各段階の手順は、次のナレッジファイルにあります。その段階を始める前に必ず読み、その手順に従ってください。\n"
        "- ウェブ検索が使える場合は必ず使い、検索結果やページの内容に基づいて答えてください。\n\n"
        "| 段階 | 手順のファイル | 内容 |\n| --- | --- | --- |\n" + rows + shared
    )


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    skills, knowledge = [], []
    for d in skill_dirs():
        meta, body = split_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
        name = meta["name"]
        build_zip(d, name, out)
        skills.append((name, meta))
        knowledge.append((name, build_knowledge(d, name, meta, body)))

    gg = out / "gpt-gem"
    (gg / "knowledge").mkdir(parents=True)
    instructions = build_instructions(skills)
    (gg / "instructions.md").write_text(instructions, encoding="utf-8")
    for name, text in knowledge:
        (gg / "knowledge" / f"{name}.md").write_text(text, encoding="utf-8")

    allin = instructions.replace("次のナレッジファイルにあります", "このファイル末尾の「ナレッジ」にあります")
    allin += "\n---\n\n# ナレッジ\n" + "".join(f"\n## ファイル：{name}.md\n\n{text.split(chr(10), 1)[1].strip()}\n" for name, text in knowledge)
    (out / "all-in-one.md").write_text(allin, encoding="utf-8")

    n = len(instructions)
    warn = []
    if n > GPT_INSTRUCTIONS_LIMIT:
        warn.append(f"指示文が {n} 文字で、カスタム GPT の上限 {GPT_INSTRUCTIONS_LIMIT} 文字を超えています")
    if len(knowledge) > GEM_KNOWLEDGE_LIMIT:
        warn.append(f"ナレッジが {len(knowledge)} ファイルで、Gem の上限の目安 {GEM_KNOWLEDGE_LIMIT} を超えています")
    print(f"スキル {len(skills)} 個（{'・'.join(n for n, _ in skills)}）／GPT・Gem の指示文 {n} 文字／ナレッジ {len(knowledge)} ファイル"
          + "".join(f"\n  警告: {w}" for w in warn))
    return not warn


def same_tree(a, b):
    fa = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
    fb = {p.relative_to(b): p.read_bytes() for p in b.rglob("*") if p.is_file()}
    return fa == fb


def main():
    check = "--check" in sys.argv
    stale = sync_shared(check)
    if check and stale:
        print("共通の指示書が同期されていません：" + "、".join(map(str, stale)))
        print("python3 tools/build.py を実行してコミットしてください。")
        sys.exit(1)
    for path in stale:
        print(f"同期：{path}")
    problems = lint()
    if problems:
        print("スキルの構成に問題があります：\n" + "\n".join(f"  - {p}" for p in problems))
        sys.exit(1)
    if check:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp))
            if not DIST.exists() or not same_tree(Path(tmp), DIST):
                print("dist/ が skills/ と一致しません。python3 tools/build.py を実行してコミットしてください。")
                sys.exit(1)
        print("共通の指示書・構成・dist/ はすべて最新です。")
        return
    if DIST.exists():
        shutil.rmtree(DIST)
    if not build(DIST):
        sys.exit(1)


if __name__ == "__main__":
    main()
