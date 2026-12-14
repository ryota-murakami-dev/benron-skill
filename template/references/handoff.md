<!-- このファイルは tools/build.py が shared/handoff.md からコピーします。直接編集せず、shared/handoff.md を編集してください。 -->
# Handoff format

research・analysis・argument・logic-check の成果物の共通の形。後の段階は、前の段階の番号で事実や分析を参照する。

## 番号の付け方

| 記号 | 意味 | 付けるスキル |
| --- | --- | --- |
| **C1, C2…** | 主張を支える側の事実（Claim evidence） | research |
| **R1, R2…** | 反証・反対の立場・副作用・失敗事例・既存の類似施策の事実（Rebuttal evidence） | research |
| **G1, G2…** | 見つからなかったもの・確認できなかったもの（Gap） | research |
| **A1, A2…** | 分析の結果（Analysis） | analysis |
| **U1, U2…** | 分析で分かったことのうち、まだ分かっていないこと（Unknown） | analysis |
| **P1, P2…** | 論証の主張（Point） | argument |
| **Q1, Q2…** | 想定問答（Question） | argument |
| **L1, L2…** | 論理の抜け穴（Logic gap） | logic-check |

- 番号は成果物の中で通し番号にし、後から変えない。
- 後の段階で番号を引くときは「（C3, R1）」のように括弧で示す。

## 成果物の流れ

```
research  → ファクトシート：C・R・G（事実だけ。解釈は書かない）
   ↓
analysis  → 分析メモ：A・U（必ず C・R の番号を根拠として示す）
   ↓
argument  → 論証マップ：P・Q（必ず A・C・R の番号を根拠として示す）
   ↓（原稿にする）
logic-check → 抜け穴レポート：L（原稿の箇所を引用し、関係する P・C・A の番号を示す）
```

## 受け渡しの決まり

- 成果物の冒頭に、テーマ・主張（一文）・範囲・深さ・前提・制約を書く。次の段階はこれを引き継ぐ。
- 前の段階の成果物に誤りや不足を見つけたら、自分で直さず、指摘として書き、必要なら前の段階に戻ることを提案する。
- 手元にファクトシートがない状態で analysis・argument を頼まれた場合は、ユーザーが渡した資料を読み、資料に書かれた事実に C 番号を振ってから始める（資料の外の事実は使わない）。
