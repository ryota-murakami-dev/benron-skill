#!/usr/bin/env python3
"""共通の指示書の同期、スキルの構成チェック、プラットフォーム別の配布物の生成を行う。

1. shared/common.md を、各スキルと template/ の references/common.md にコピーする
2. 各スキルの SKILL.md に必須の見出しがあるかなどを確認する
3. skills/ 以下の各スキルから、プラットフォーム別の配布物を dist/ に生成する

生成物（スキルごと）:
  dist/<name>.zip                 SKILL.md 形式のスキル（Claude.ai / ChatGPT の Skills にアップロード）
  dist/<name>/instructions.md     カスタム GPT・Gemini の Gem の「指示」欄に貼る文章
  dist/<name>/knowledge/*.md      カスタム GPT・Gem の「ナレッジ」にアップロードするファイル
  dist/<name>/all-in-one.md       指示とナレッジを 1 ファイルにまとめたもの（ファイルを添付できない環境・API 用）

使い方:
  python3 scripts/build.py           # 同期・チェック・生成
  python3 scripts/build.py --check   # 同期と dist/ が最新か・構成が正しいかを確認（問題があれば終了コード 1）
"""
import io
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
SHARED_COMMON = ROOT / "shared" / "common.md"
TEMPLATE = ROOT / "template"
REQUIRED_SECTIONS = ["Scope", "Inputs", "Output", "Rules", "Workflow", "References"]
COMMON_HEADER = "<!-- このファイルは scripts/build.py が shared/common.md からコピーします。直接編集せず、shared/common.md を編集してください。 -->\n"
GPT_INSTRUCTIONS_LIMIT = 8000  # カスタム GPT の「指示」欄の上限（文字数）
GEM_KNOWLEDGE_LIMIT = 10  # Gem にアップロードできるファイル数の目安
ZIP_DATE = (2026, 1, 1, 0, 0, 0)  # zip を毎回同じ内容にするための固定日時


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


def knowledge_name(rel):
    """スキル内の相対パスを、ナレッジとしてアップロードするときのファイル名にする。"""
    p = Path(rel)
    if p.name.upper() == "README.MD":
        return f"{p.parent.name}-README.md" if p.parent.name else "README.md"
    return p.name


def rewrite_links(text, here, skill_dir):
    """Markdown の相対リンクを、ナレッジファイル名での参照に書き換える。"""

    def repl(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+://", target) or target.startswith("#"):
            return m.group(0)
        path = (here / target).resolve()
        try:
            rel = path.relative_to(skill_dir)
        except ValueError:
            return label
        if path.is_dir():
            return f"ナレッジファイルのうち「{rel.as_posix()}」由来のもの（{knowledge_name(rel / 'README.md')} など）"
        return f"ナレッジファイル「{knowledge_name(rel)}」"

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)


def build_skill(skill_dir, out):
    meta, body = split_frontmatter((skill_dir / "SKILL.md").read_text(encoding="utf-8"))
    name = meta["name"]
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file() and p.name != "SKILL.md")

    # 1. zip（SKILL.md 形式）
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for p in [skill_dir / "SKILL.md", *files]:
            info = zipfile.ZipInfo(f"{name}/{p.relative_to(skill_dir).as_posix()}", ZIP_DATE)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())
    (out / f"{name}.zip").write_bytes(buf.getvalue())

    # 2. ナレッジファイル
    kdir = out / name / "knowledge"
    kdir.mkdir(parents=True)
    knowledge = []
    for p in files:
        if p.suffix != ".md":
            continue
        rel = p.relative_to(skill_dir)
        kname = knowledge_name(rel)
        text = rewrite_links(p.read_text(encoding="utf-8"), p.parent, skill_dir)
        (kdir / kname).write_text(text, encoding="utf-8")
        knowledge.append((kname, text))

    # 3. 指示文（GPT・Gem 用）
    header = (
        f"<!-- このファイルは scripts/build.py が skills/{name}/SKILL.md から生成します。直接編集しないでください。 -->\n"
        f"# 役割と使い方\n\n"
        f"あなたは次の場面で働くアシスタントです：{meta['description']}\n\n"
        f"- 以下の手順と規約に従ってください。\n"
        f"- 「ナレッジファイル「○○」」とある箇所では、アップロードされたナレッジの該当ファイルを必ず読んでから作業してください。\n"
        f"- ウェブ検索が使える場合は必ず使い、検索結果やページの内容に基づいて答えてください。\n\n"
    )
    instructions = header + rewrite_links(body, skill_dir, skill_dir)
    (out / name / "instructions.md").write_text(instructions, encoding="utf-8")

    # 4. 1 ファイル版
    parts = [instructions.replace("アップロードされたナレッジの該当ファイル", "このファイル末尾の「ナレッジ」節の該当ファイル"), "\n---\n\n# ナレッジ\n"]
    for kname, text in knowledge:
        parts.append(f"\n## ファイル：{kname}\n\n{text.strip()}\n")
    (out / name / "all-in-one.md").write_text("".join(parts), encoding="utf-8")

    n = len(instructions)
    warn = []
    if n > GPT_INSTRUCTIONS_LIMIT:
        warn.append(f"指示文が {n} 文字で、カスタム GPT の上限 {GPT_INSTRUCTIONS_LIMIT} 文字を超えています")
    if len(knowledge) > GEM_KNOWLEDGE_LIMIT:
        warn.append(f"ナレッジが {len(knowledge)} ファイルで、Gem の上限の目安 {GEM_KNOWLEDGE_LIMIT} を超えています")
    print(f"{name}: 指示文 {n} 文字 / ナレッジ {len(knowledge)} ファイル" + "".join(f"\n  警告: {w}" for w in warn))
    return not warn


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    ok = True
    for skill_dir in sorted(p.parent for p in SKILLS.glob("*/SKILL.md")):
        ok = build_skill(skill_dir, out) and ok
    return ok


def common_targets():
    dirs = [p.parent for p in SKILLS.glob("*/SKILL.md")] + [TEMPLATE]
    return [d / "references" / "common.md" for d in sorted(dirs)]


def sync_common(check):
    """shared/common.md を各スキルにコピーする。check のときは差分の有無だけ返す。"""
    expected = COMMON_HEADER + SHARED_COMMON.read_text(encoding="utf-8")
    stale = []
    for target in common_targets():
        if target.exists() and target.read_text(encoding="utf-8") == expected:
            continue
        stale.append(target.relative_to(ROOT))
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(expected, encoding="utf-8")
    return stale


def lint():
    """各スキルの構成を確認し、問題のリストを返す。"""
    problems = []
    for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
        rel = skill_md.relative_to(ROOT)
        try:
            meta, body = split_frontmatter(skill_md.read_text(encoding="utf-8"))
        except ValueError as e:
            problems.append(f"{rel}: {e}")
            continue
        if meta.get("name") != skill_md.parent.name:
            problems.append(f"{rel}: name（{meta.get('name')}）がフォルダ名（{skill_md.parent.name}）と一致しません")
        if not meta.get("description"):
            problems.append(f"{rel}: description がありません")
        headings = re.findall(r"^## (.+?)\s*$", body, re.M)
        for sec in REQUIRED_SECTIONS:
            if sec not in headings:
                problems.append(f"{rel}: 必須の見出し「## {sec}」がありません")
        if "references/common.md" not in body:
            problems.append(f"{rel}: 共通の指示（references/common.md）を参照していません")
    return problems


def same_tree(a, b):
    fa = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
    fb = {p.relative_to(b): p.read_bytes() for p in b.rglob("*") if p.is_file()}
    return fa == fb


def main():
    check = "--check" in sys.argv
    stale = sync_common(check)
    if check and stale:
        print("共通の指示書が同期されていません：" + "、".join(map(str, stale)))
        print("python3 scripts/build.py を実行してコミットしてください。")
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
                print("dist/ が skills/ と一致しません。python3 scripts/build.py を実行してコミットしてください。")
                sys.exit(1)
        print("共通の指示書・構成・dist/ はすべて最新です。")
        return
    if DIST.exists():
        shutil.rmtree(DIST)
    if not build(DIST):
        sys.exit(1)


if __name__ == "__main__":
    main()
