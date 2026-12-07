# benron-skill

弁論（スピーチ・主張文）作成を支援する AI エージェント向けの **Agent Skill** 集です。

私たちが普段書く弁論の「構成・語り口・論証の型」を Markdown で定義し、AI エージェント（Claude など）に読み込ませることで、
**私たちが書いたものと同じ品質・同じスタイルの出力** を安定して得ることを目的としています。

## リポジトリ構成

```
benron-skill/
├── README.md                     # このファイル
├── CONTRIBUTING.md               # スキルの追加・修正の手順
├── CLAUDE.md                     # このリポジトリで作業する AI エージェント向けの指示
├── .claude-plugin/
│   └── marketplace.json          # Claude Code のプラグインとしてインストールするための定義
├── skills/
│   └── benron/                   # 弁論作成スキル本体
│       ├── SKILL.md              # スキルの入口（エージェントが最初に読むファイル）
│       ├── references/           # 必要に応じて読み込まれる詳細資料
│       │   ├── structure.md      #   弁論の構成の型
│       │   ├── style-guide.md    #   私たちの文体・語り口の規約
│       │   └── checklist.md      #   提出前の品質チェックリスト
│       ├── templates/
│       │   └── outline.md        # 構成案（アウトライン）の雛形
│       └── examples/
│           └── README.md         # お手本となる弁論の置き場所と書き方
└── template/
    └── SKILL.md                  # 新しいスキルを作るときの雛形
```

## スキルとは

スキルは `SKILL.md` を入口とするフォルダです。`SKILL.md` の先頭には YAML フロントマターで
`name`（スキル名）と `description`（いつ使うべきか）を書きます。エージェントは `description` を見て
スキルを使うかどうかを判断し、使うと決めたときに本文と `references/` 以下の資料を読み込みます。

```markdown
---
name: benron
description: 弁論・スピーチ原稿・主張文を作成、推敲、講評するときに使う。...
---

# 本文（手順・規約・参照先）
```

## 使い方

### Claude Code

プラグインとして追加する場合:

```
/plugin marketplace add ryota-murakami-dev/benron-skill
/plugin install benron-skills@benron-skill
```

手動で入れる場合は、`skills/benron` フォルダを次のどちらかにコピーします。

- 個人用: `~/.claude/skills/benron/`
- プロジェクト用: `<プロジェクト>/.claude/skills/benron/`

### Claude.ai（Web / デスクトップアプリ）

`skills/benron` フォルダを zip に圧縮し、設定の「Capabilities（機能）→ Skills」からアップロードします。

### Claude API / その他のエージェント

Skills API を使ってアップロードするか、スキル機能のないエージェントでは
`SKILL.md` と `references/` の内容をシステムプロンプトに含めて利用してください。

## スキル一覧

| スキル | 概要 |
| --- | --- |
| [`benron`](skills/benron/SKILL.md) | 弁論原稿の作成・推敲・講評 |

## 今後の作業

1. `skills/benron/references/style-guide.md` に私たちの文体・語り口を具体的に書き込む
2. `skills/benron/examples/` に、お手本となる過去の弁論を追加する
3. 実際に生成させた出力を比較し、ずれた点を `SKILL.md` / `references/` に反映する

詳しくは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。
