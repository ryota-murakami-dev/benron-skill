# コントリビューションガイド

## 基本方針

- スキルの目的は「私たちが求める品質の出力を得る」ことです。一般論ではなく、**私たち固有のやり方・判断基準** を書きます。
- 抽象的な指示（「信頼できる情報を使う」）より、具体的な指示と実例（「数字には資料名・発行者・年・URL・原文を付ける」）を優先します。
- `SKILL.md` は短く保ち（目安 500 行以内）、詳細は `references/` に分けて `SKILL.md` から参照します。

## スキルを修正する手順

1. ブランチを切る（例: `research/freshness-check`）
2. 該当ファイルを編集する（`skills/benron-research/` の場合）
   - 手順・全体方針・絶対のルール → `SKILL.md`
   - 曖昧な依頼の要件化 → `references/request-brief.md`
   - 探し方・打ち切り基準 → `references/search-strategy.md`
   - 出典の信頼度・発行元の一覧 → `references/source-reliability.md`
   - 裏付けの確認 → `references/verification.md`
   - 出力の形式 → `templates/`
3. `python3 scripts/build.py` を実行し、更新された `dist/` も一緒にコミットする（ChatGPT・Gemini 用の配布物。忘れると CI のチェックが失敗します）
4. 修正後のスキルで実際に調査を 1 件以上させ、意図どおりの出力になるか確認する（大きな変更では `benchmarks/` と同じ方法で比較する）
5. プルリクエストに「何がずれていたか」「どう直したか」「生成結果の抜粋」を書く

## 新しいスキルを追加する手順

1. `template/` を `skills/<スキル名>/` にコピーする
2. `SKILL.md` のフロントマターを書き換える
   - `name`: 英小文字・数字・ハイフンのみ（フォルダ名と一致させる）
   - `description`: 「何をするスキルか」と「いつ使うか」を具体的に書く（エージェントが使うかどうかを判断する唯一の材料です）
3. `.claude-plugin/marketplace.json` の `skills` 配列にパスを追加する
4. `README.md` のスキル一覧に追記する
5. `python3 scripts/build.py` を実行して `dist/` を生成する

## 公開リポジトリであることへの注意

- 個人名・連絡先など、公開してはいけない情報は書かないでください。
- 第三者の著作物は、権利上問題がないものだけを置いてください。
