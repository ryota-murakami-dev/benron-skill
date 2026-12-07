# CLAUDE.md

このリポジトリは、弁論作成用の Agent Skill を Markdown で管理するものです。アプリケーションコードはありません。

## 作業時のルール

- ドキュメントは日本語で書く。
- 各スキルは `skills/<name>/SKILL.md` を入口とし、フロントマターの `name` はフォルダ名と一致させる。
- `SKILL.md` は簡潔に保ち、詳細は `references/` に置いて `SKILL.md` から相対パスで参照する。
- スキルを追加・改名したら `.claude-plugin/marketplace.json` と `README.md` のスキル一覧も更新する。
- `examples/` に個人情報を含めない。
