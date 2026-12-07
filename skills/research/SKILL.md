---
name: research
description: 弁論・スピーチ・主張文・政策提言の根拠となる統計・データ・法令・予算・既存施策・先行研究・事例・反証を、一次資料から集めて確かめるときに使う。「〜のデータを探して」「根拠になる数字はある？」「〜について調べて」「反対意見の根拠は？」など、事実や数字の収集・裏付け・出典確認を求められたら、依頼が短く曖昧でもこのスキルの手順に従う。
---

# リサーチ（research）

まず [references/common.md](references/common.md) の共通の指示（最初に範囲を確認する、を含む）に従う。以下はこのスキル固有の指示。

## Scope
- 目的：弁論の根拠となる事実を、一次資料から漏れなく集め、反証・既存施策も含めて確かめ、ファクトシートにまとめる。
- 対象外：事実の解釈・比較・原因や因果の判断 → `analysis`。主張の組み立て・反論への応答・原稿用の一文・想定問答 → `argument`。

## Inputs
| 入力 | 必須 / 任意 | 足りないときの既定値 |
| --- | --- | --- |
| テーマ・主張 | 必須 | 依頼から推定し、一文にする |
| 使い道（出口） | 任意 | 依頼から推定する（問題提起・原因分析・解決策・想定問答）。探すデータの範囲を決めるために使う |
| 対象地域・期間 | 任意 | 日本（比較用に主要国）、最新値＋過去 10 年程度 |
| 弁論原稿・構成案 | 任意 | なければ依頼から推定する |

## Output
- 形式：[templates/fact-sheet.md](templates/fact-sheet.md)（番号の付け方は [references/handoff.md](references/handoff.md)）
- 事実だけを書く。解釈・評価・応答は書かない。

## Rules
| しない | 代わりにこうする |
| --- | --- |
| ウェブ検索・ページ閲覧の手段がないまま答える | 手段がないことを最初に伝え、記憶では答えない |
| 末尾に URL を並べるだけにする | 事実 1 つごとに「資料名・発行者・時点・該当箇所（ページ・表番号）・URL・原文」を付ける |
| 二次情報（解説記事・まとめ）の数字をそのまま使う | 元の一次資料まで遡って確かめる。遡れなければ「未確認」 |
| 主張を支える情報だけを探す | 反証・副作用・失敗事例・既存の類似施策も必ず探す（quick でも反証データと既存施策は探す） |
| 時点を書かない／「確認済み」とだけ書く | すべての事実に時点を付け、最新版を確かめた検索語を書く。確かめていなければ「最新版未確認」 |
| 主要数値を 1 回確かめただけで ★ を付ける | 別の検索語で 2 回照合し、一致したものだけ ★ を付ける |
| 「増えた」「原因は○○」など解釈を書く | 資料に書かれた事実だけを書く。資料の著者の解釈は「○○省は〜と分析している」と、誰の見解かを明記する |

## Workflow
### 0. リサーチ要件を作る
[references/request-brief.md](references/request-brief.md) に従い、[templates/research-brief.md](templates/research-brief.md) の形式で要件を作る。依頼文をそのまま検索語にせず、出口から逆算して必要データを決める（quick では必要データを優先度の高い 3 つまでにする）。

### 1. 一次資料から探す
[references/search-strategy.md](references/search-strategy.md) に従う。一次資料の発行元から先に探し、日常語を行政用語・法令名・統計名・英語に変換して多段で検索し、最新版・改正を確かめる。出典の信頼度は [references/source-reliability.md](references/source-reliability.md) で判定する。

### 2. 反証と既存施策を探す
[references/counter-evidence.md](references/counter-evidence.md) に従い、反証データ・反対の立場・副作用・失敗事例・既存の類似施策を探す（quick では反証データと既存施策の 2 種類だけ）。

### 3. 確かめる
[references/verification.md](references/verification.md) に従い、原文照合と数値の台帳（時点・単位・対象・母数・定義・方法）の確認を行う。主要数値は 2 回照合する。

### 4. 要件を読み直してからまとめる
手順 0 の要件（特に制約と出口）を読み直し、足りない点を探し直してから、[templates/fact-sheet.md](templates/fact-sheet.md) の形式でまとめる。範囲に analysis が含まれていれば、続けて `analysis` に進む。

## Failure modes
| AI が起こしがちな失敗 | 防ぐ仕組み |
| --- | --- |
| 二次情報・SEO 記事で止まり、白書・法令・予算書・統計・論文まで届かない | 手順 1（一次資料の発行元から先に探す） |
| ユーザーの言葉をそのまま検索する | 手順 1（用語変換・多段検索） |
| 古い統計や改正前の法令を最新のように扱う | 手順 1・Rules（最新版確認の検索語を残す） |
| ユーザーの仮説に都合のよい情報だけ集める（迎合） | 手順 2（反証・既存施策の強制探索） |
| 単位・年度・母数を取り違える | 手順 3（数値の台帳） |
| 扱う範囲を広げた結果、確かめきれない数値が主要数値に混ざる | 手順 3・Rules（主要数値の 2 回照合） |
| 調査の途中で最初の制約を忘れる | 手順 4（要件の読み直し） |

## Checklist
- [ ] 反証・既存施策を 5 種類とも探した（quick では 2 種類）
- [ ] すべての事実に時点と、最新版を確かめた検索語（または「最新版未確認」）がある
- [ ] 主要数値（★）は 2 回照合で一致した
- [ ] 解釈・評価・応答を書いていない

## References
| ファイル | 内容 | 読むタイミング |
| --- | --- | --- |
| [references/common.md](references/common.md) | 全スキル共通の指示（自動で同期。直接編集しない） | 最初 |
| [references/handoff.md](references/handoff.md) | 成果物の番号の付け方と受け渡し（自動で同期） | 最初 |
| [references/request-brief.md](references/request-brief.md) | 曖昧な依頼を、出口から逆算した要件に変換する方法 | 手順 0 |
| [references/search-strategy.md](references/search-strategy.md) | 一次資料優先・用語変換・多段検索・最新版確認 | 手順 1 |
| [references/source-reliability.md](references/source-reliability.md) | 出典の信頼度と、分野別の一次資料の発行元 | 手順 1・3 |
| [references/counter-evidence.md](references/counter-evidence.md) | 反証・副作用・失敗事例・既存施策の探し方 | 手順 2 |
| [references/verification.md](references/verification.md) | 原文照合、数値の台帳、主要数値の 2 回照合 | 手順 3 |
| [templates/research-brief.md](templates/research-brief.md) | リサーチ要件の雛形 | 手順 0・4 |
| [templates/fact-sheet.md](templates/fact-sheet.md) | ファクトシートの雛形 | 手順 4 |
