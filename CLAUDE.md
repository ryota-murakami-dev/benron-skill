# CLAUDE.md

このリポジトリは、弁論作成用の Agent Skill（現在はリサーチスキルのみ） を Markdown で管理するものです。アプリケーションコードはありません。

## 作業時のルール

- ドキュメントは日本語で書く。
- 各スキルは `skills/<name>/SKILL.md` を入口とし、フロントマターの `name` はフォルダ名と一致させる。
- `SKILL.md` は簡潔に保ち、詳細は `references/` に置いて `SKILL.md` から相対パスで参照する。
- 全スキル共通の指示は `shared/common.md` に書き、各スキルの `SKILL.md` には固有のことだけを書く（必須の見出し：Scope・Inputs・Output・Rules・Workflow・References）。`references/common.md` は自動コピーなので直接編集しない。
- スキルを追加・改名したら `.claude-plugin/marketplace.json` と `README.md` のスキル一覧も更新する。
- 個人情報を含めない（公開リポジトリ）。
- `skills/` か `shared/` を変更したら `python3 scripts/build.py` を実行し、`references/common.md` と `dist/` も更新する。`dist/` は直接編集しない。
- ChatGPT・Gemini では GPT・Gem の指示文として使われるため、スキル本文は特定の AI のツール名に依存しない書き方にする。
