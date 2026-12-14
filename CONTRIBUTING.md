# コントリビューションガイド

## 基本方針

- スキルの目的は「私たちが求める品質の出力を得る」ことです。一般論ではなく、**私たち固有のやり方・判断基準** を書きます。
- 抽象的な指示（「信頼できる情報を使う」）より、具体的な指示と実例（「数字には資料名・発行者・年・URL・原文を付ける」）を優先します。
- `SKILL.md` は短く保ち（目安 500 行以内）、詳細は `references/` に分けて `SKILL.md` から参照します。
- 1 つのスキルは 1 つの段階だけを担当します（research＝事実、analysis＝解釈、argument＝主張、logic-check＝論理の検証）。担当外のことは `## Scope` の対象外に書き、別のスキルに任せます。

## どこを直すか

| 直したいこと | ファイル |
| --- | --- |
| 全スキル共通の指示（範囲の確認・事実と推論の分離・モードなど） | `shared/common.md` |
| 成果物の番号と受け渡し | `shared/handoff.md` |
| スキル固有の手順・ルール | `skills/<名前>/SKILL.md` |
| 詳しい手順 | `skills/<名前>/references/` |
| 出力の形 | `skills/<名前>/templates/` |
| ベンチマークの課題と指標 | `skills/<名前>/evals/eval.json` |

各スキルの `references/common.md`・`references/handoff.md` と `dist/` は自動生成なので直接編集しません。

## スキルを修正する手順

1. ブランチを切る（例: `research/freshness-check`）
2. 該当ファイルを編集する
3. `python3 tools/build.py` を実行し、更新された `references/` と `dist/` も一緒にコミットする（忘れると CI のチェックが失敗します）
4. 効果を測る：Claude Code で `/test <名前> --compare main` を実行し、main 時点のスキルと比べる（[tools/bench/README.md](tools/bench/README.md)）。小さな修正なら、実際に 1 件使って出力を確かめるだけでもよい
5. プルリクエストに「何がずれていたか」「どう直したか」「ベンチマークの結果または出力の抜粋」を書く

## 新しいスキルを追加する手順

1. `template/` を `skills/<スキル名>/` にコピーする（スキル名は英小文字の 1 語。例：`delivery`）
2. `SKILL.md` のフロントマターを書き換える
   - `name`: 英小文字・数字・ハイフンのみ（フォルダ名と一致させる）
   - `description`: 「何をするスキルか」と「いつ使うか」を、依頼の言い回しの例とともに具体的に書く（エージェントが使うかどうかを判断する唯一の材料です）
3. 本文には **このスキル固有のことだけ** を書く。必須の見出しは `## Scope` `## Inputs` `## Output` `## Rules` `## Workflow` `## References`。共通の指示（`references/common.md`）と重なることは書かない
   - `## Rules` は「しない → 代わりにこうする」の対で書く
   - quick モードで省く手順には「（quick では省略）」と書く
   - 必要なら `## Failure modes`（想定される失敗と対策）と `## Checklist`（固有の点検項目）を足す
4. `references/xxx.md` と `templates/output.md` を、内容に合わせて名前を変えて書く
5. 新しい段階を増やす場合は、`shared/common.md` の Stages と範囲の質問、`shared/handoff.md` の番号に追記する
6. `evals/eval.json` に課題（3〜5 個）と、そのスキルの Rules・Failure modes に対応する指標を書く
7. `.claude-plugin/marketplace.json` の `skills` 配列と、`README.md` のスキル一覧に追記する（段階の順に並べる場合は `tools/build.py` の `STAGE_ORDER` にも足す）
8. `python3 tools/build.py` を実行する（共通の指示のコピー、構成チェック、`dist/` の生成）
9. `/test <名前>` で初回のベンチマークを取る

## 公開リポジトリであることへの注意

- 個人名・連絡先など、公開してはいけない情報は書かないでください。
- 第三者の著作物は、権利上問題がないものだけを置いてください。
