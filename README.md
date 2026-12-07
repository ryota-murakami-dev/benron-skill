# benron-skill

弁論（スピーチ・主張文）作成を支援する AI エージェント向けの **Agent Skill** 集です。

私たちのやり方を Markdown で定義し、AI（Claude・ChatGPT・Gemini など）に読み込ませることで、
**私たちが求める品質の出力** を安定して得ることを目的としています。

現在は、弁論の根拠となるデータを集める **リサーチ** に特化したスキルを整備しています。

## リポジトリ構成

```
benron-skill/
├── README.md                     # このファイル
├── CONTRIBUTING.md               # スキルの追加・修正の手順
├── CLAUDE.md                     # このリポジトリで作業する AI エージェント向けの指示
├── .claude-plugin/
│   └── marketplace.json          # Claude Code のプラグインとしてインストールするための定義
├── skills/
│   └── benron-research/          # リサーチスキル（根拠データの収集・裏付け）
│       ├── SKILL.md              #   スキルの入口（エージェントが最初に読むファイル）
│       ├── references/           #   要件化・探索・出典の信頼度・裏付け確認の手順（common.md は自動コピー）
│       └── templates/            #   リサーチ要件と報告書の雛形
├── dist/                         # 配布物（scripts/build.py が skills/ から自動生成。直接編集しない）
│   ├── <名前>.zip                #   スキルとしてアップロードする zip
│   └── <名前>/                   #   カスタム GPT・Gem 用の指示文・ナレッジ・1 ファイル版
├── shared/
│   └── common.md                 # 全スキル共通の指示書（各スキルの references/common.md に自動コピー）
├── docs/
│   └── platforms.md              # ChatGPT・Gemini・Codex での使い方
├── scripts/
│   └── build.py                  # dist/ の生成スクリプト
├── benchmarks/                   # スキルの効果測定（第 1 回・第 2 回）
└── template/                     # 新しいスキルを作るときの雛形（スキル固有の項目だけを書く）
    ├── SKILL.md
    ├── references/
    └── templates/
```

## スキルとは

スキルは `SKILL.md` を入口とするフォルダです。`SKILL.md` の先頭には YAML フロントマターで
`name`（スキル名）と `description`（いつ使うべきか）を書きます。エージェントは `description` を見て
スキルを使うかどうかを判断し、使うと決めたときに本文と `references/` 以下の資料を読み込みます。

### 共通の指示書とスキル固有の指示

全スキルに共通する指示（質問の仕方、事実と推論の分け方、standard / quick のモード、出力の基本形など）は
[`shared/common.md`](shared/common.md) に 1 か所だけ書き、各スキルの `SKILL.md` にはそのスキル固有のことだけを書きます。

| 見出し | 内容 |
| --- | --- |
| `name` / `description` | スキル名と、いつ使うか |
| `## Scope` | 目的と対象外 |
| `## Inputs` | このスキルで要る入力と、足りないときの既定値 |
| `## Output` | 出力の形式と、弁論のどこで使うか |
| `## Rules` | このスキル固有の「しない → 代わりにこうする」 |
| `## Workflow` | 手順（quick で省く手順に印を付ける） |
| `## References` | 参照資料と読むタイミング |
| `## Failure modes` / `## Checklist` | 任意。想定される失敗と対策、固有の点検項目 |

`shared/common.md` は `python3 scripts/build.py` で各スキルの `references/common.md` にコピーされるため、
スキルのフォルダは単体で（zip や GPT・Gem でも）動きます。必須の見出しがあるかも同じスクリプトで確認します。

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

### benron-research が解決したい課題

汎用のリサーチ AI（ウェブ検索付きの AI や Deep Research 系）が抱える構造的な課題を、次の 3 つの核で解決します。

| 核 | 解決する課題 | 参照資料 |
| --- | --- | --- |
| ① **一次資料優先の検索** | 二次情報・SEO 記事への偏り／ユーザーの言葉をそのまま検索する単調さ／改正前の法令や古い統計との混同 | [search-strategy.md](skills/benron-research/references/search-strategy.md) |
| ② **反証・既存施策の強制探索** | ユーザーの仮説を肯定する情報ばかり集める迎合バイアス | [counter-evidence.md](skills/benron-research/references/counter-evidence.md) |
| ③ **事実・推論・未確認の分離** | 要約止まりで原因や因果を整理しない／分かっていないことを隠す | [analysis.md](skills/benron-research/references/analysis.md) |

あわせて、次の課題にも手順と出力形式で対応しています。

| 課題 | 対応 |
| --- | --- |
| 引用の粒度が粗い（URL を末尾に並べるだけ） | 主張 ID ごとに資料名・時点・ページ／表番号・原文を付ける（[verification.md](skills/benron-research/references/verification.md)） |
| 数値・定義の取り違え | 時点・単位・対象・母数・定義・方法の「台帳」を作り、揃っていない数字は比較しない |
| 使い道との断絶 | 弁論のどこで使うか（出口）から逆算して要件を作り、原稿用の一文・想定問答まで出力する（[request-brief.md](skills/benron-research/references/request-brief.md)） |
| 調査の途中で最初の制約を忘れる | ユーザーの制約を要件に書き写し、各段階の始めと報告前に読み直す |

![benron-research スキルの効果（第2回）](benchmarks/2026-12-research-v2/summary.png)

効果測定の結果は [benchmarks/2026-12-research-v2](benchmarks/2026-12-research-v2/README.md) を参照してください（5 課題中 4 課題で新スキルが 1 位。反証・既存施策の扱い 2.0 → 4.6／5。一方で数値の正確さは旧スキルを下回った）。第 1 回は [benchmarks/2026-12-research](benchmarks/2026-12-research/README.md)。

> リサーチにはウェブ検索・ページ取得の機能が必要です。機能がない環境では、エージェントはその旨を伝え、記憶で答えません。

## 今後の作業

1. `skills/benron-research/references/source-reliability.md` に、よく扱うテーマで頼りにしている発行元を追記する
2. 実際の調査依頼で使い、期待と違った点を `SKILL.md` / `references/` に反映する
3. 第 2 回ベンチマーク後の改善（原稿用の数値の 2 回照合、最新版確認の証拠、簡易モード）の効果を、ページを開ける環境で測り直す

詳しくは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。
