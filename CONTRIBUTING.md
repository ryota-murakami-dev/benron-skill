# コントリビューションガイド

## 基本方針

- スキルの目的は「私たちが求める品質の出力を得る」ことです。一般論ではなく、**私たち固有のやり方・判断基準** を書きます。
- 抽象的な指示（「信頼できる情報を使う」）より、具体的な指示と実例（「数字には資料名・発行者・年・URL・原文を付ける」）を優先します。
- `SKILL.md` は短く保ち（目安 500 行以内）、詳細は `references/` に分けて `SKILL.md` から参照します。

## スキルを修正する手順

1. ブランチを切る（例: `research/freshness-check`）
2. 該当ファイルを編集する
   - 全スキル共通の指示 → `shared/common.md`（各スキルの `references/common.md` は自動コピーなので直接編集しない）
   - スキル固有の手順・ルール → `skills/<名前>/SKILL.md`
   - `skills/benron-research/` の詳細資料：
     - 曖昧な依頼の要件化 → `references/request-brief.md`
     - 探し方・打ち切り基準 → `references/search-strategy.md`
     - 出典の信頼度・発行元の一覧 → `references/source-reliability.md`
     - 反証・既存施策 → `references/counter-evidence.md`
     - 裏付けの確認 → `references/verification.md`
     - 分析 → `references/analysis.md`
     - 出力の形式 → `templates/`
3. `python3 scripts/build.py` を実行し、更新された `references/common.md` と `dist/` も一緒にコミットする（忘れると CI のチェックが失敗します）
4. 修正後のスキルで実際に調査を 1 件以上させ、意図どおりの出力になるか確認する（大きな変更では `benchmarks/` と同じ方法で比較する）
5. プルリクエストに「何がずれていたか」「どう直したか」「生成結果の抜粋」を書く

## 新しいスキルを追加する手順

1. `template/` を `skills/<スキル名>/` にコピーする（スキル名は `benron-<機能>`）
2. `SKILL.md` のフロントマターを書き換える
   - `name`: 英小文字・数字・ハイフンのみ（フォルダ名と一致させる）
   - `description`: 「何をするスキルか」と「いつ使うか」を、依頼の言い回しの例とともに具体的に書く（エージェントが使うかどうかを判断する唯一の材料です）
3. 本文には **このスキル固有のことだけ** を書く。必須の見出しは `## Scope` `## Inputs` `## Output` `## Rules` `## Workflow` `## References`。共通の指示（`references/common.md`）と重なることは書かない
   - `## Rules` は「しない → 代わりにこうする」の対で書く
   - quick モードで省く手順には「（quick では省略）」と書く
   - 必要なら `## Failure modes`（想定される失敗と対策）と `## Checklist`（固有の点検項目）を足す
4. `references/xxx.md` と `templates/output.md` を、内容に合わせて名前を変えて書く
5. `.claude-plugin/marketplace.json` の `skills` 配列にパスを追加する
6. `README.md` のスキル一覧に追記する
7. `python3 scripts/build.py` を実行する（共通の指示書のコピー、構成チェック、`dist/` の生成）

## 公開リポジトリであることへの注意

- 個人名・連絡先など、公開してはいけない情報は書かないでください。
- 第三者の著作物は、権利上問題がないものだけを置いてください。
