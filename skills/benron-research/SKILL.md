---
name: benron-research
description: 弁論・スピーチ・主張文・政策提言の根拠となる統計・データ・法令・予算・既存施策・先行研究・事例を調べるときに使う。「〜のデータを探して」「根拠になる数字はある？」「〜について調べて」「この主張の反論は？」など、事実や数字の収集・裏付け・出典確認・反証探しを求められたら、依頼が短く曖昧でもこのスキルの手順に従う。
---

# 弁論リサーチスキル

まず [references/common.md](references/common.md) の共通の指示に従う。以下はこのスキル固有の指示。

## Scope
- 目的：弁論の根拠を、一次資料から集め、反証と既存施策まで確かめ、事実・推論・未確認を分けて届ける。
- 対象外：原稿の構成づくり・執筆・添削（調べた結果を原稿用の一文と想定問答にするところまでは行う）。

## Inputs
| 入力 | 必須 / 任意 | 足りないときの既定値 |
| --- | --- | --- |
| テーマ・主張 | 必須 | 依頼から推定し、一文にする |
| 使い道（出口） | 任意 | 依頼から推定する（問題提起・原因分析・解決策・想定問答） |
| 対象地域・期間 | 任意 | 日本（比較用に主要国）、最新値＋過去 10 年程度 |
| 弁論原稿・構成案 | 任意 | なければ依頼から推定する |

## Output
- 形式：[templates/research-report.md](templates/research-report.md)
- 出口：問題提起・原因分析・解決策・想定問答のうち、Inputs で決めたもの
- 冒頭に「結論」と「原稿にそのまま使える根拠（上位 5 件）」を置く。

## Rules
| しない | 代わりにこうする |
| --- | --- |
| ウェブ検索・ページ閲覧の手段がないまま答える | 手段がないことを最初に伝え、記憶では答えない |
| 末尾に URL を並べるだけにする | 主張 1 つごとに「資料名・発行者・時点・該当箇所（ページ・表番号）・URL・原文」を付ける |
| 二次情報（解説記事・まとめ）の数字をそのまま使う | 元の一次資料まで遡って確かめる。遡れなければ「未確認」 |
| 主張を支える情報だけを探す | 反証・副作用・失敗事例・既存の類似施策も必ず探す（quick でも反証データと既存施策は探す） |
| 時点を書かない／「確認済み」とだけ書く | すべてのデータに時点を付け、最新版を確かめた検索語を主張ごとに書く。確かめていなければ「最新版未確認」 |
| 1 回確かめただけの数値を上位 5 件に載せる | 別の検索語で 2 回照合し、一致したものだけ載せる |

## Workflow
### 0. リサーチ要件を作る
[references/request-brief.md](references/request-brief.md) に従い、[templates/research-brief.md](templates/research-brief.md) の形式で要件を作る。
依頼文をそのまま検索語にせず、出口から逆算して必要データを決める（quick では必要データを優先度の高い 3 つまでにする）。

### 1. 一次資料から探す
[references/search-strategy.md](references/search-strategy.md) に従う。一次資料の発行元から先に探し、日常語を行政用語・法令名・統計名・英語に変換して多段で検索し、最新版・改正を確かめる。

### 2. 反証と既存施策を探す
[references/counter-evidence.md](references/counter-evidence.md) に従い、反証データ・反対の立場・副作用・失敗事例・既存の類似施策を探す（quick では反証データと既存施策の 2 種類だけ）。

### 3. 確かめる
[references/verification.md](references/verification.md) に従い、原文照合、時点・単位・対象・母数・定義・方法の確認、比較の妥当性の確認を行う。上位 5 件の候補は 2 回照合する。

### 4. 分析する（quick では「分かっていないこと」の洗い出しだけ）
[references/analysis.md](references/analysis.md) に従い、原因の構造（ボトルネック）と証拠の強さ（相関か因果か）を整理し、分かっていないことを洗い出す。

### 5. 要件を読み直してから報告する
手順 0 の要件（特に制約と出口）を読み直し、満たしていない点を直してから、[templates/research-report.md](templates/research-report.md) の形式で出力する（quick では 1・2・5・6 章だけ）。

## Failure modes
| AI が起こしがちな失敗 | 防ぐ仕組み |
| --- | --- |
| 二次情報・SEO 記事で止まり、白書・法令・予算書・統計・論文まで届かない | 手順 1（一次資料の発行元から先に探す） |
| ユーザーの言葉をそのまま検索する | 手順 1（用語変換・多段検索） |
| 古い統計や改正前の法令を最新のように扱う | 手順 1・Rules（最新版確認の検索語を残す） |
| ユーザーの仮説に都合のよい情報だけ集める（迎合） | 手順 2（反証・既存施策の強制探索） |
| 要約止まりで、原因や因果を整理しない | 手順 4（原因の構造、証拠の強さ） |
| 単位・年度・母数の違う数字を取り違える・比べる | 手順 3（数値の台帳、比較の妥当性） |
| 扱う範囲を広げた結果、確かめきれない数値が原稿用に混ざる | 手順 3・Rules（上位 5 件の 2 回照合） |
| 調査の途中で最初の制約を忘れる | 手順 5（要件の読み直し） |

## Checklist
- [ ] 反証・既存施策を 5 種類とも探した（quick では 2 種類）
- [ ] すべてのデータに時点と、最新版を確かめた検索語（または「最新版未確認」）がある
- [ ] 上位 5 件の数値は 2 回照合で一致した

## References
| ファイル | 内容 | 読むタイミング |
| --- | --- | --- |
| [references/common.md](references/common.md) | 全スキル共通の指示（自動で同期。直接編集しない） | 最初 |
| [references/request-brief.md](references/request-brief.md) | 曖昧な依頼を、出口から逆算した要件に変換する方法 | 手順 0 |
| [references/search-strategy.md](references/search-strategy.md) | 一次資料優先・用語変換・多段検索・最新版確認 | 手順 1 |
| [references/source-reliability.md](references/source-reliability.md) | 出典の信頼度と、分野別の一次資料の発行元 | 手順 1・3 |
| [references/counter-evidence.md](references/counter-evidence.md) | 反証・副作用・失敗事例・既存施策の探し方 | 手順 2 |
| [references/verification.md](references/verification.md) | 原文照合、数値の台帳、比較の妥当性、2 回照合 | 手順 3 |
| [references/analysis.md](references/analysis.md) | 原因の構造、証拠の強さ、事実・推論・未確認の分け方 | 手順 4 |
| [templates/research-brief.md](templates/research-brief.md) | リサーチ要件の雛形 | 手順 0・5 |
| [templates/research-report.md](templates/research-report.md) | 報告書の雛形 | 手順 5 |
