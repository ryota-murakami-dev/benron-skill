#!/usr/bin/env python3
"""skills/ 以下の各スキルから、プラットフォーム別の配布物を dist/ に生成する。

生成物（スキルごと）:
  dist/<name>.zip                 SKILL.md 形式のスキル（Claude.ai / ChatGPT の Skills にアップロード）
  dist/<name>/instructions.md     カスタム GPT・Gemini の Gem の「指示」欄に貼る文章
  dist/<name>/knowledge/*.md      カスタム GPT・Gem の「ナレッジ」にアップロードするファイル
  dist/<name>/all-in-one.md       指示とナレッジを 1 ファイルにまとめたもの（ファイルを添付できない環境・API 用）

使い方:
  python3 scripts/build.py           # 生成
  python3 scripts/build.py --check   # dist/ が最新かを確認（差分があれば終了コード 1）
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


def same_tree(a, b):
    fa = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
    fb = {p.relative_to(b): p.read_bytes() for p in b.rglob("*") if p.is_file()}
    return fa == fb


def main():
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp))
            if not DIST.exists() or not same_tree(Path(tmp), DIST):
                print("dist/ が skills/ と一致しません。python3 scripts/build.py を実行してコミットしてください。")
                sys.exit(1)
        print("dist/ は最新です。")
        return
    if DIST.exists():
        shutil.rmtree(DIST)
    if not build(DIST):
        sys.exit(1)


if __name__ == "__main__":
    main()
