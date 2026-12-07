---
name: benron-research
description: 弁論・スピーチ・主張文・政策提言の根拠となる統計・データ・法令・予算・既存施策・先行研究・事例を調べるときに使う。「〜のデータを探して」「根拠になる数字はある？」「〜について調べて」「この主張の反論は？」など、事実や数字の収集・裏付け・出典確認・反証探しを求められたら、依頼が短く曖昧でもこのスキルの手順に従う。
---

# 弁論リサーチスキル

弁論の根拠を、**一次資料から集め**、**反証と既存施策まで確かめ**、**事実・推論・未確認を分けて** 届けるための手順です。

## 3 つの核

| 核 | 防ぐ失敗 | 詳細 |
| --- | --- | --- |
| ① **一次資料優先の検索** | 二次情報・SEO 記事への偏り、検索語の単調さ、古い情報との混同 | [references/search-strategy.md](references/search-strategy.md) |
| ② **反証・既存施策の強制探索** | ユーザーの仮説に都合のよい情報だけを集める（迎合） | [references/counter-evidence.md](references/counter-evidence.md) |
| ③ **事実・推論・未確認の分離** | 分かっていないことを隠し、それらしく完結させる | [references/analysis.md](references/analysis.md)、[templates/research-report.md](templates/research-report.md) |

## 絶対に守るルール

1. **記憶から数字を出さない。** 数字・固有名詞・発言・引用は、この作業中に検索・閲覧して確認したものだけを書く。
2. **主張ごとに出典を付ける。** 末尾に URL を並べるだけにしない。主張 1 つごとに「資料名・発行者・年（時点）・該当箇所（ページ・表番号）・URL・原文」を付ける。
3. **ユーザーの仮説に反する情報も同じ熱量で探す。** 反証・副作用・失敗事例・既存の類似施策の探索は省略できない。見つからなければ、探した範囲を書く。
4. **事実・推論・未確認を混ぜない。** 資料に書かれていること（事実）、資料から自分が導いたこと（推論）、確認できなかったこと（未確認）を別の欄に書く。
5. **時点を必ず書く。** すべてのデータに調査年・公表日、法令には施行日を付け、より新しい版がないかを確かめる。
6. **見つからないものは「見つからない」と書く。** 似た数字で代用しない。推計を事実のように書かない。
7. **ウェブ検索・ページ閲覧の手段がない場合は、その旨を最初に伝える。** 手段がないまま記憶で答えない。

## 作業の流れ

### 0. リサーチ要件を作る

[references/request-brief.md](references/request-brief.md) に従い、[templates/research-brief.md](templates/research-brief.md) の形式で要件を作る。

- 依頼文をそのまま検索語にせず、**弁論のどこで何に使うか（出口）** から逆算して必要データを決める。
- 依頼にある **制約**（「一次資料のみ」「国内のみ」「2020 年以降」など）を要件の冒頭に書き写す。
- 不明点は推測で補い「前提」として明記する。質問は結果が大きく変わる点だけ、最大 3 つ。

### 1. 探す（核①）

[references/search-strategy.md](references/search-strategy.md) に従う。要点:

- **一次資料の発行元から先に探す。** 一般検索は手がかり探しに使い、二次情報で見つけた数字は元の資料まで遡る。
- **用語を変換して多段で探す。** 日常語 → 行政用語・法令名・統計名・専門用語・英語に言い換えて検索する。
- **最新版を確かめる。** 各データ・法令について、より新しい版・改正がないかを検索する。

### 2. 反証と既存施策を探す（核②）

[references/counter-evidence.md](references/counter-evidence.md) に従い、ユーザーの主張について
**反証データ・副作用・失敗事例・既存の類似施策・反対の立場の主張** を探す。

### 3. 確かめる

[references/verification.md](references/verification.md) に従い、原文との照合、時点・定義・単位・母数の確認、
比較の妥当性の確認を行い、信頼度と裏付けの強さを判定する。

### 4. 分析する（核③）

[references/analysis.md](references/analysis.md) に従い、
集めた情報を並べるだけでなく **原因の構造（何がボトルネックか）** と **証拠の強さ（相関か因果か）** を整理し、
**分かっていないこと** を洗い出す。

### 5. 要件を読み直してから報告する

報告を書く前に、手順 0 の要件（特に **制約** と **出口**）を読み直し、満たしていない点を直す。
そのうえで [templates/research-report.md](templates/research-report.md) の形式で出力する。

- 冒頭に「結論」と「原稿にそのまま使える根拠（上位 5 件）」を置く。
- 各根拠は主張 ID（C1, C2…）で管理し、事実・推論・未確認を分けて書く。
- 反証・既存施策、分かっていないこと、想定問答を必ず含める。

## 参照資料

| ファイル | 内容 | 読むタイミング |
| --- | --- | --- |
| [references/request-brief.md](references/request-brief.md) | 曖昧な依頼を、出口から逆算した要件に変換する方法 | 手順 0 |
| [references/search-strategy.md](references/search-strategy.md) | 一次資料優先・用語変換・多段検索・最新版確認 | 手順 1 |
| [references/source-reliability.md](references/source-reliability.md) | 出典の信頼度と、分野別の一次資料の発行元 | 手順 1・3 |
| [references/counter-evidence.md](references/counter-evidence.md) | 反証・副作用・失敗事例・既存施策の探し方 | 手順 2 |
| [references/verification.md](references/verification.md) | 原文照合、時点・定義・単位・母数の確認 | 手順 3 |
| [references/analysis.md](references/analysis.md) | 原因の構造、証拠の強さ、事実・推論・未確認の分け方 | 手順 4 |
| [templates/research-brief.md](templates/research-brief.md) | リサーチ要件の雛形 | 手順 0・5 |
| [templates/research-report.md](templates/research-report.md) | 報告書の雛形 | 手順 5 |
