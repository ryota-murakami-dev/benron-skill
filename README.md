# benron-skill

弁論（スピーチ・主張文・政策提言）の準備を支援する AI エージェント向けの **Agent Skill** 集です。

私たちのやり方を Markdown で定義し、AI（Claude・ChatGPT・Gemini など）に読み込ませることで、
**私たちが求める品質の出力** を安定して得ることを目的としています。

## スキル一覧

弁論の準備を 3 つの段階に分け、段階ごとに 1 つのスキルが担当します。できあがった原稿の論理は、4 つ目のスキルで検証できます。

| 段階 | スキル | 答える問い | 成果物 | 番号 |
| --- | --- | --- | --- | --- |
| 1 | [`research`](skills/research/SKILL.md) | 何が事実か | ファクトシート：一次資料から集めて確かめた事実（反証・既存施策を含む） | C・R・G |
| 2 | [`analysis`](skills/analysis/SKILL.md) | 事実から何が言えるか | 分析メモ：推移・比較・原因の構造・証拠の強さ・分かっていないこと | A・U |
| 3 | [`argument`](skills/argument/SKILL.md) | どう主張すれば通るか | 論証マップ：論点・反論への応答・既存施策との違い・想定問答 | P・Q |
| 4 | [`logic-check`](skills/logic-check/SKILL.md) | 論理に抜け穴はないか | 抜け穴レポート：原稿の推論を Lean（定理証明系）の形にして、隠れた前提・飛躍・すり替え・矛盾と、ふさぐ一文を示す | L |

- どのスキルも、最初に **どこまで行うか**（research のみ／analysis まで／argument まで／途中から／原稿の検証のみ）と **深さ**（standard／quick）を聞いてから始めます。
- 後の段階は、前の段階の番号（C1・A2 など）で根拠を示します。新しい事実が必要になったら research に戻ります（[shared/handoff.md](shared/handoff.md)）。

### 解決したい課題

汎用のリサーチ AI（ウェブ検索付きの AI や Deep Research 系）が抱える課題を、段階ごとに分けて防ぎます。

| 課題 | 担当 | 対応 |
| --- | --- | --- |
| 二次情報・SEO 記事への偏り／古い統計・改正前の法令 | research | 一次資料の発行元から先に探す。最新版を確かめた検索語を残す（[search-strategy.md](skills/research/references/search-strategy.md)） |
| ユーザーの仮説を肯定する情報ばかり集める | research | 反証・反対の立場・副作用・失敗事例・既存施策の 5 種類を必ず探す（[counter-evidence.md](skills/research/references/counter-evidence.md)） |
| 引用が粗い・数値の取り違え | research | 事実ごとに該当箇所・原文・数値の台帳。主要数値は 2 回照合（[verification.md](skills/research/references/verification.md)） |
| 要約止まり・相関と因果の混同・比べてはいけない数字の比較 | analysis | 原因の構造とボトルネック、証拠の強さ、比べてよいかの確認（[methods.md](skills/analysis/references/methods.md)） |
| 原稿の論理の飛躍・隠れた前提・語のすり替え・前提どうしの矛盾に気づかない | logic-check | 推論を Lean の形に置き換えて証明を試み、通らない所を抜け穴として、ふさぐ一文とともに示す。Lean を実行できる環境では機械で確かめる（[gap-types.md](skills/logic-check/references/gap-types.md)） |
| 根拠の薄い主張・反論の無視・「既に同じ施策がある」に答えられない | argument | 番号付きの根拠と論拠、反証からの反論と応答、既存施策との違い（[argument-structure.md](skills/argument/references/argument-structure.md)） |
| 事実・推論・未確認が混ざる | 全段階 | 段階を分け、各成果物で事実・推論・未確認を分けて書く（[shared/common.md](shared/common.md)） |

## 使い方

| 使う AI | 方法 | 詳しい手順 |
| --- | --- | --- |
| Claude Code | プラグインとして追加、または `skills/<名前>` を `~/.claude/skills/` にコピー | 下記 |
| Claude.ai | `dist/<名前>.zip` を「設定 → Capabilities（機能）→ Skills」からアップロード（すべて） | 下記 |
| ChatGPT | Skills 機能に zip をアップロード、またはカスタム GPT・プロジェクトに指示＋ナレッジを設定 | [docs/platforms.md](docs/platforms.md#chatgpt) |
| Gemini | Gem に指示＋ナレッジを設定、または Gemini CLI にスキルとして追加 | [docs/platforms.md](docs/platforms.md#gemini) |
| OpenAI Codex | `skills/<名前>` を `~/.agents/skills/` にコピー | [docs/platforms.md](docs/platforms.md#openai-codex方式-a) |
| その他・API | `dist/all-in-one.md` をシステムプロンプトに入れる | [docs/platforms.md](docs/platforms.md) |

### Claude Code

プラグインとして追加する場合:

```
/plugin marketplace add ryota-murakami-dev/benron-skill
/plugin install benron-skills@benron-skill
```

手動で入れる場合は、`skills/` の各フォルダを次のどちらかにコピーします。

- 個人用: `~/.claude/skills/<名前>/`
- プロジェクト用: `<プロジェクト>/.claude/skills/<名前>/`

### Claude.ai（Web / デスクトップアプリ）

`dist/research.zip`・`dist/analysis.zip`・`dist/argument.zip` をダウンロードし、設定の「Capabilities（機能）→ Skills」からアップロードします。

> research にはウェブ検索・ページ取得の機能が必要です。機能がない環境では、エージェントはその旨を伝え、記憶で答えません。

## ベンチマーク（/test）

スキルを変えたときに出力が良くなったかを、**スキルなし／現在のスキル／過去の版** で比べて測ります。
Claude Code でこのリポジトリを開き、次のように実行します（詳しくは [tools/bench/README.md](tools/bench/README.md)）。

```
/test research                  # スキルなし と 現在のスキル を比べる
/test analysis --compare main   # main 時点のスキルとも比べる
```

課題と指標は各スキルの `evals/eval.json` に書きます。結果は `benchmarks/<スキル>/<日付>-<label>/` に残ります。

### 結果：スキルあり vs スキルなし

同じモデル・同じ依頼で、スキルの有無だけを変えて比べた結果です（匿名化した出力を別の AI が採点、10 点満点）。

| スキル | 総合点（なし → あり） | 1 位の数 | 主に伸びた指標 | 下がった指標 | 詳細 |
| --- | --- | --- | --- | --- | --- |
| research | 6.0 → **7.8** | 5 課題中 4 | 反証・既存施策 2.0 → 4.6（5 点満点）、扱ったデータの種類 6.4 → 8.6 | 所要時間 約 2.8 倍 | [第 2 回](benchmarks/research/2026-12-07-v2/README.md) |
| analysis | 7.3 → **8.7** | 3 課題中 3 | 根拠番号 77% → 95%、原因の構造・反証の評価・分かっていないことが満点、誤り＋確認不能 3 件 → 0 件 | 使いやすさ 5.0 → 3.0 | [初回](benchmarks/analysis/2026-12-07-run/README.md) |
| argument | 7.3 → **9.0** | 3 課題中 3 | 根拠番号 74% → 100%、論拠・既存施策との違い・言い方の強さ・想定問答が満点、言い換えの誤り 1.3 → 0.3 件 | なし（所要時間 約 1.5 倍） | [初回](benchmarks/argument/2026-12-07-run/README.md) |
| logic-check | 6.3 → **8.7** | 3 課題中 3 | 仕込んだ抜け穴の検出 83% → 100%、誤検出 0.7 → 0 件、直し方・推論の構造・検証状態の正直さが満点 | 使いやすさ 4.0 → 3.0（所要時間 約 3.1 倍） | [初回](benchmarks/logic-check/2026-12-14-run/README.md) |

#### research

![research スキルの効果：スキルあり vs スキルなし](benchmarks/research/2026-12-07-v2/summary-skill-vs-base.png)

research の結果は、分割前の 1 つのスキル（旧名 `benron-research`）で測ったものです（[第 1 回](benchmarks/research/2026-12-07-v1/README.md)）。数値の正確さは旧版を下回りました。

#### analysis

![analysis スキルのベンチマーク](benchmarks/analysis/2026-12-07-run/summary.png)

使いやすさが下がったため、分析メモの冒頭に結論 3 行と「弁論で使えること」を置く形に改めました（[比較](benchmarks/analysis/2026-12-07-v2-compare/README.md)）。

#### argument

![argument スキルのベンチマーク](benchmarks/argument/2026-12-07-run/summary.png)

#### logic-check

![logic-check スキルのベンチマーク](benchmarks/logic-check/2026-12-14-run/summary.png)

抜け穴を 4 つずつ仕込んだ原稿 3 本で、仕込んだ 12 個をすべて検出し、誤検出は 0 件でした（スキルなしは 10 個・誤検出 2 件）。出力した Lean のコードは、実際に Lean で実行してエラーなしで通りました（[詳細](benchmarks/logic-check/2026-12-14-run/README.md)）。

## リポジトリ構成

```
benron-skill/
├── skills/                    # スキル本体（1 フォルダ＝1 スキル）
│   ├── research/
│   │   ├── SKILL.md           #   入口（エージェントが最初に読む）
│   │   ├── references/        #   詳しい手順（common.md・handoff.md は shared/ から自動コピー）
│   │   ├── templates/         #   出力の雛形
│   │   └── evals/eval.json    #   ベンチマークの課題と指標
│   ├── analysis/              #   （同じ構成）
│   ├── argument/              #   （同じ構成）
│   └── logic-check/           #   （同じ構成＋ scripts/verify.sh：Lean の実行）
├── shared/
│   ├── common.md              # 全スキル共通の指示（範囲の確認・事実と推論の分離・モードなど）
│   └── handoff.md             # 成果物の番号（C・R・G・A・U・P・Q・L）と受け渡し
├── template/                  # 新しいスキルの雛形（evals/ を含む）
├── tools/
│   ├── build.py               # 共通の指示のコピー・構成チェック・dist/ の生成
│   └── bench/                 # ベンチマークの仕組み（/test から使う）
├── .claude/commands/test.md   # /test コマンド
├── benchmarks/<スキル>/<日付>-<label>/   # ベンチマークの結果
├── dist/                      # 配布物（tools/build.py が生成。直接編集しない）
│   ├── <名前>.zip             #   スキルとしてアップロードする zip
│   ├── gpt-gem/               #   カスタム GPT・Gem 用（全段階をまとめた指示文＋スキルごとのナレッジ）
│   └── all-in-one.md          #   1 ファイル版
├── docs/platforms.md          # ChatGPT・Gemini・Codex での使い方
├── .claude-plugin/marketplace.json
├── CONTRIBUTING.md            # スキルの追加・修正の手順
└── CLAUDE.md                  # このリポジトリで作業する AI エージェント向けの指示
```

### スキルの書き方

全スキルに共通する指示は [`shared/`](shared/) に 1 か所だけ書き、各スキルの `SKILL.md` にはそのスキル固有のことだけを、次の見出しで書きます。

| 見出し | 内容 |
| --- | --- |
| `name` / `description` | スキル名と、いつ使うか |
| `## Scope` | 目的と対象外（どの段階に任せるか） |
| `## Inputs` | 要る入力と、足りないときの既定値 |
| `## Output` | 出力の形式と番号 |
| `## Rules` | このスキル固有の「しない → 代わりにこうする」 |
| `## Workflow` | 手順（quick で省く手順に印を付ける） |
| `## References` | 参照資料と読むタイミング |
| `## Failure modes` / `## Checklist` | 任意。想定される失敗と対策、固有の点検項目 |

`python3 tools/build.py` で `shared/` が各スキルの `references/` にコピーされるため、スキルのフォルダは単体で（zip や GPT・Gem でも）動きます。必須の見出し・リンク切れ・`evals/eval.json` の有無も同じスクリプトで確認します。

## 今後の作業

1. analysis の修正版（反証は 1 件ずつ評価）を測り直す（`/test analysis --compare <前の版>`）
2. logic-check の使いやすさを上げる（冒頭に直す一文の一覧を置き、Lean の付録を後ろに回す）
3. `skills/research/references/source-reliability.md` に、よく扱うテーマで頼りにしている発行元を追記する
4. 実際の弁論準備で使い、期待と違った点を各スキルに反映する

詳しくは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。
