# benron-skill

弁論（スピーチ・主張文）作成を支援する AI エージェント向けの **Agent Skill** 集です。

私たちが普段書く弁論の「構成・語り口・論証の型」を Markdown で定義し、AI（Claude・ChatGPT・Gemini など）に読み込ませることで、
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
│   ├── benron-research/          # リサーチスキル（根拠データの収集・裏付け）
│   │   ├── SKILL.md
│   │   ├── references/           #   要件化・探索・出典の信頼度・裏付け確認の手順
│   │   └── templates/            #   リサーチ要件と報告書の雛形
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
├── dist/                         # 配布物（scripts/build.py が skills/ から自動生成。直接編集しない）
│   ├── <名前>.zip                #   スキルとしてアップロードする zip
│   └── <名前>/                   #   カスタム GPT・Gem 用の指示文・ナレッジ・1 ファイル版
├── docs/
│   └── platforms.md              # ChatGPT・Gemini・Codex での使い方
├── scripts/
│   └── build.py                  # dist/ の生成スクリプト
├── benchmarks/                   # スキルの効果測定（スキルあり／なしの比較）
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

| 使う AI | 方法 | 詳しい手順 |
| --- | --- | --- |
| Claude Code | プラグインとして追加、または `skills/<名前>` を `~/.claude/skills/` にコピー | 下記 |
| Claude.ai | `dist/<名前>.zip` を「設定 → Capabilities（機能）→ Skills」からアップロード | 下記 |
| ChatGPT | Skills 機能に zip をアップロード、またはカスタム GPT・プロジェクトに指示＋ナレッジを設定 | [docs/platforms.md](docs/platforms.md#chatgpt) |
| Gemini | Gem に指示＋ナレッジを設定、または Gemini CLI にスキルとして追加 | [docs/platforms.md](docs/platforms.md#gemini) |
| OpenAI Codex | `skills/<名前>` を `~/.agents/skills/` にコピー | [docs/platforms.md](docs/platforms.md#openai-codex方式-a) |
| その他・API | `dist/<名前>/all-in-one.md` をシステムプロンプトに入れる | [docs/platforms.md](docs/platforms.md) |

### Claude Code

プラグインとして追加する場合:

```
/plugin marketplace add ryota-murakami-dev/benron-skill
/plugin install benron-skills@benron-skill
```

手動で入れる場合は、`skills/<名前>` フォルダを次のどちらかにコピーします。

- 個人用: `~/.claude/skills/<名前>/`
- プロジェクト用: `<プロジェクト>/.claude/skills/<名前>/`

### Claude.ai（Web / デスクトップアプリ）

`dist/<名前>.zip` をダウンロードし、設定の「Capabilities（機能）→ Skills」からアップロードします。

## スキル一覧

| スキル | 概要 |
| --- | --- |
| [`benron-research`](skills/benron-research/SKILL.md) | 弁論の根拠となるデータの収集・裏付け・出典確認 |
| [`benron`](skills/benron/SKILL.md) | 弁論原稿の作成・推敲・講評 |

### benron-research が解決したい課題

| 課題 | スキルでの対策 |
| --- | --- |
| 欲しいデータを集められない（自分で調べると出てくる） | 1 つのデータにつき言い換え・公式用語・英語で 5 通り以上検索し、一次資料の発行元を直接探し、ページ・PDF を開いて読む。打ち切り基準を定義 |
| 信ぴょう性に欠けるデータを出す | 記憶から数字を出すことを禁止。出典の 5 点セット（資料名・発行者・年・URL・原文）を必須にし、信頼度 A〜D と裏付けの強さを判定 |
| プロンプトを正確に書かないと欲しいデータが来ない | 短い依頼から「弁論で何に使うか」を推定し、規模・推移・比較・原因などの必要データに分解したリサーチ要件をエージェント自身が作る |

![benron-research スキルの効果](benchmarks/2026-12-research/summary.png)

効果測定の結果は [benchmarks/2026-12-research](benchmarks/2026-12-research/README.md) を参照してください（4 課題すべてでスキルありが勝利、事実誤り 1 → 0 件、URL 付与率 61% → 97%）。

> リサーチにはウェブ検索・ページ取得の機能が必要です。機能がない環境では、エージェントはその旨を伝え、記憶で答えません。

## 今後の作業

1. `skills/benron-research/references/source-reliability.md` に、よく扱うテーマで頼りにしている発行元を追記する
2. `skills/benron/references/style-guide.md` に私たちの文体・語り口を具体的に書き込む
3. `skills/benron/examples/` に、お手本となる過去の弁論を追加する
4. 実際に生成させた出力を比較し、ずれた点を `SKILL.md` / `references/` に反映する

詳しくは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。
