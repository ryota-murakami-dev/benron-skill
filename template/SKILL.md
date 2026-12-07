---
name: xxx
description: 【何をするか】。【いつ使うか：「〜して」「〜はある？」など依頼の言い回しの例】。依頼が短く曖昧でもこのスキルの手順に従う。
---

# 【スキルの日本語名】

まず [references/common.md](references/common.md) の共通の指示（最初に範囲を確認する、を含む）に従う。以下はこのスキル固有の指示。

## Scope
- 目的：【このスキルで達成すること（一文）】
- 対象外：【扱わないこと】→ `yyy`（担当する別のスキル）

## Inputs
| 入力 | 必須 / 任意 | 足りないときの既定値 |
| --- | --- | --- |
| 【例：テーマ】 | 必須 | 依頼から推定する |
| 【】 | 【】 | 【】 |

## Output
- 形式：[templates/output.md](templates/output.md)
- 番号：【このスキルの成果物に付ける記号。[references/handoff.md](references/handoff.md) に追加する】

## Rules
| しない | 代わりにこうする |
| --- | --- |
| 【このスキル固有の禁止】 | 【代わりの行動】 |

## Workflow
1. 【手順】（詳細：[references/xxx.md](references/xxx.md)）
2. 【手順】（quick では省略）
3. 【手順】

## References
| ファイル | 内容 | 読むタイミング |
| --- | --- | --- |
| [references/common.md](references/common.md) | 全スキル共通の指示（自動で同期。直接編集しない） | 最初 |
| [references/handoff.md](references/handoff.md) | 成果物の番号の付け方と受け渡し（自動で同期） | 最初 |
| [references/xxx.md](references/xxx.md) | 【】 | 手順 1 |
| [templates/output.md](templates/output.md) | 出力の雛形 | 提出時 |

<!--
任意の項目（必要なときだけ、References の前に追加する）
## Failure modes   … このスキルで AI が起こしがちな失敗と、防ぐ仕組み
## Checklist       … 共通の Pre-submit checklist にない、このスキル固有の点検項目
-->

<!--
ベンチマーク：evals/eval.json に課題と、このスキル固有の指標を書く（/test <name> で実行）。
-->
