---
description: スキルのベンチマークを実行する（例：/test research --compare main）
argument-hint: <skill> [--compare <git-ref>] [--compare-path <path>] [--quick] [--label <label>] [--tasks T1,T2] [--no-base]
---

スキルのベンチマークを実行する。引数：`$ARGUMENTS`

仕組みと各ファイルの説明は [tools/bench/README.md](../../tools/bench/README.md)。以下の手順で進める。

1. **準備**：`python3 tools/bench/prepare.py init $ARGUMENTS` を実行する。出力の `run`（結果フォルダ）と `work`（作業フォルダ）を控え、`<run>/plan.json` を読む。
   - 引数がなければ、`skills/` のスキル一覧を示してどれを測るか聞く。
   - 課題数 × 条件数（＋前段）がエージェントの起動数になる。10 を超える場合は、起動数を伝えてから進める。
2. **前段（plan.json の `upstream` があるとき）**：課題ごとに `order` の順にエージェントを起動する（課題どうしは並列でよい）。各エージェントには `prompt` のファイルの中身をそのまま渡す。すべての `output` ができたことを確かめる。
3. **実行**：plan.json の `runs` ごとにエージェントを 1 つずつ並列で起動し、`prompt` のファイルの中身をそのまま渡す。条件の違いは指示文の中のスキルのパスだけにし、ほかの指示を足さない。
   - 各エージェントの終了時に、道具の使用回数・所要秒数・トークン数（千）を `<run>/process.tsv` に記録する（列：`task cond tools sec ktok`、タブ区切り、1 行目は見出し）。取れない値は空欄にする。
   - `output` ができていなければ 1 回だけやり直し、それでもなければ欠けたまま進めて報告に書く。
4. **匿名化**：`python3 tools/bench/prepare.py blind <run>` を実行する。
5. **採点**：plan.json の `grades` ごとに、別のエージェントを並列で起動し、`prompt` のファイルの中身をそのまま渡す。採点役に条件の名前や結果フォルダの場所を伝えない。すべての `output` の冒頭に json があることを確かめる。
6. **集計とグラフ**：
   ```
   python3 tools/bench/aggregate.py <run>
   python3 tools/bench/chart.py <run>
   node tools/bench/shot.js <run>/chart.html <run>/summary.png
   ```
   画像を開いて、ラベルの重なり・欠けがないか確かめる（`chart.html` はコミットしない）。
7. **報告**：[tools/bench/report-template.md](../../tools/bench/report-template.md) に従って `<run>/README.md` を書く。数字は summary.json と採点結果から写し、講評は grades/ から引く。最後にユーザーへ、結論・グラフ・改善案を日本語で短く報告する。
8. 作業フォルダ（`.bench/`）は消してよい（コミットしない）。
