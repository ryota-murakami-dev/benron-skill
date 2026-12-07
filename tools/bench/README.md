# ベンチマークの仕組み（/test）

スキルを変えたときに、出力が本当に良くなったかを測るための仕組み。
同じモデル・同じ依頼で **スキルなし／現在のスキル／過去の版のスキル** を実行し、出力を匿名化して別の AI に採点させる。

## 使い方

Claude Code でこのリポジトリを開き、次のように実行する。

```
/test research                     # スキルなし と 現在のスキル を比べる
/test research --compare main      # main ブランチ時点のスキルとも比べる
/test analysis --quick             # 深さ quick で測る
/test research --tasks T1,T3       # 課題を絞る
```

| 引数 | 意味 |
| --- | --- |
| `<skill>` | 測るスキル（`skills/` のフォルダ名） |
| `--compare <git-ref>` | 比べる過去の版（ブランチ・タグ・コミット） |
| `--compare-path <path>` | 過去の版でのスキルのパス（改名前のとき。例：`skills/benron-research`） |
| `--quick` | 深さを quick にする（既定は standard） |
| `--label <label>` | 結果フォルダ名の後半（既定は `run`、`--compare` があれば `compare`） |
| `--tasks T1,T2` | 実行する課題を絞る |
| `--no-base` | スキルなしの条件を省く |

結果は `benchmarks/<skill>/<日付>-<label>/` に残る。

## 流れ

```
prepare.py init      条件ごとのスキルを用意し、実行役への指示を作る（plan.json）
      ↓
（前段）              analysis・argument は、前の段階のスキルで入力資料を課題ごとに 1 つ作り、全条件に同じものを渡す
      ↓
実行役エージェント    課題 × 条件ごとに 1 回ずつ（runs/）
      ↓
prepare.py blind     出力を匿名化して順序を入れ替え、採点役への指示を作る
      ↓
採点役エージェント    課題ごとに 1 つ。照合（ウェブ検索 or 入力資料）と採点（grades/）
      ↓
aggregate.py         集計（summary.json）
chart.py + shot.js   グラフ（summary.png）
      ↓
README.md            報告（report-template.md に従う）
```

## ファイル

| ファイル | 内容 |
| --- | --- |
| [../../.claude/commands/test.md](../../.claude/commands/test.md) | `/test` コマンド（エージェントへの手順） |
| [prepare.py](prepare.py) | 準備（`init`）と匿名化（`blind`） |
| [aggregate.py](aggregate.py) | 集計 |
| [chart.py](chart.py)・[shot.js](shot.js) | グラフの HTML と画像 |
| [common-metrics.json](common-metrics.json) | 全スキル共通の指標（総合点・使いやすさ）と照合の方法 |
| [prompts/runner.md](prompts/runner.md) | 実行役への指示の雛形 |
| [prompts/grader.md](prompts/grader.md) | 採点役への指示の雛形 |
| [report-template.md](report-template.md) | 報告の雛形 |

## 課題と指標を決める：`skills/<name>/evals/eval.json`

各スキルの課題と、そのスキル固有の指標を書く。雛形は [../../template/evals/eval.json](../../template/evals/eval.json)。

| キー | 内容 |
| --- | --- |
| `check` | 照合の方法。`web`：ウェブ検索で原典と照合／`input`：入力資料と照合 |
| `input_from` | 前段のスキルの並び（例：`["research", "analysis"]`）。空なら前段なし |
| `tasks[].prompt` | ユーザーの依頼文。実際にありそうな短く曖昧なものにする |
| `tasks[].upstream_prompt` | 前段の最初のスキルに渡す依頼文（`input_from` があるとき） |
| `tasks[].aim` | その課題で何を試すか |
| `metrics[]` | `key`（英字）・`label`（グラフの名前）・`desc`（採点者への説明）・`max`・`direction`（`high`／`low`）・`chart`（グラフに出すか） |

- 指標は、スキルの Rules・Failure modes が防ごうとしている失敗に対応させる（例：research の「反証・既存施策」）。
- 課題は 3〜5 個。依頼が曖昧なもの・反証が強いもの・最新値が変わったばかりのものを混ぜる。
- 課題を変えると過去の結果と比べられなくなる。変えるときは報告に書く。

## 注意

- 条件の違いは、指示文の中のスキルのパスだけにする。
- 採点役には条件の名前を伝えない。対応表（`grades/blind-mapping.json`）は採点が終わるまで読ませない。
- 作業フォルダ `.bench/` はコミットしない（`.gitignore` 済み）。
- 1 回ずつの比較なので、差が小さいときは「差なし」と読む。
