# ChatGPT・Gemini などで使う

このリポジトリのスキルは、Claude 以外の AI でも使えます。
使い方は、その AI が **スキル（SKILL.md 形式）を読み込めるか** で 2 通りに分かれます。

| 方式 | 対応する環境 | 使うファイル |
| --- | --- | --- |
| **A. スキルとして入れる** | Claude（Code / Claude.ai / API）、ChatGPT の Skills、OpenAI Codex、Gemini CLI | `skills/` の 4 フォルダ、または `dist/research.zip`・`dist/analysis.zip`・`dist/argument.zip`・`dist/logic-check.zip` |
| **B. 指示＋ナレッジとして入れる** | ChatGPT のカスタム GPT・プロジェクト、Gemini の Gem | `dist/gpt-gem/instructions.md` と `dist/gpt-gem/knowledge/`（3 ファイル） |
| **C. 1 ファイルで渡す** | ファイルを添付できない環境、API のシステムプロンプト | `dist/all-in-one.md` |

`dist/` 以下は `skills/` と `shared/` から自動生成したものです（`python3 tools/build.py`）。
方式 A では 4 つのスキルをすべて入れてください（段階をまたいで次のスキルに進むため）。
方式 B・C は、4 つのスキル（research・analysis・argument・logic-check）を **1 つの GPT・Gem** にまとめたものです。指示文に共通の指示と段階の案内が入り、各段階の手順はナレッジの `research.md`・`analysis.md`・`argument.md`・`logic-check.md` にあります。

logic-check は、Lean（定理証明系）を実行できる環境では機械で確かめ、実行できない環境（ChatGPT・Gem の中など）では Lean の形で書いた点検と、ブラウザの Lean Playground（https://live.lean-lang.org/）に貼って確かめる手順を出します。
GitHub の画面から各ファイルを開き、「Download raw file」でダウンロードできます。

> 各サービスの画面や上限は変わることがあります。手順どおりに見つからない場合は、各サービスのヘルプを確認してください（2026 年 12 月時点の情報）。

---

## ChatGPT

### Skills 機能を使う（方式 A）

Skills 機能が使えるプランの場合は、スキルをそのまま入れられます。

1. `dist/` の 4 つの zip をダウンロードする
2. ChatGPT の「Skills」から作成 →「コンピュータからアップロード」で zip を選ぶ（4 つとも）
3. スキャンが終わると使えるようになる（反映まで時間がかかることがあります）

### カスタム GPT を作る（方式 B）

1. ChatGPT の「GPT を探す」→「作成する」→「構成」タブを開く
2. **指示**：`dist/gpt-gem/instructions.md` の中身をすべて貼り付ける（上限 8,000 文字。生成時に超えていないことを確認しています）
3. **知識（ナレッジ）**：`dist/gpt-gem/knowledge/` の `.md` ファイル（4 つ）をすべてアップロードする
4. **機能**：「ウェブ検索」をオンにする（research の段階では必須）
5. 名前（例：弁論アシスタント）を付けて保存する

### プロジェクトを使う（方式 B）

1. 新しいプロジェクトを作り、「指示」に `instructions.md` の中身を貼り付ける
2. プロジェクトの「ファイル」に `knowledge/` の `.md` ファイルを追加する

---

## Gemini

### Gem を作る（方式 B）

1. Gemini の「Gem マネージャー」→「新しい Gem」を開く
2. **カスタム指示**：`dist/gpt-gem/instructions.md` の中身をすべて貼り付ける
3. **知識**：`dist/gpt-gem/knowledge/` の `.md` ファイル（4 つ）をアップロードする（上限は 10 ファイル程度。生成時に超えていないことを確認しています）
4. 名前（例：弁論アシスタント）を付けて保存する

Gem は Google 検索を使って回答できます。調べものの依頼では「ウェブで調べて」と添えると確実です。

### Gemini CLI（方式 A）

Gemini CLI のスキル機能は実験的機能のため、設定で有効にしてから使います。

```bash
# 例：個人用のスキルフォルダに入れる
mkdir -p ~/.gemini/skills
cp -r skills/research skills/analysis skills/argument skills/logic-check ~/.gemini/skills/
# または、このリポジトリのフォルダをリンクする
for s in research analysis argument logic-check; do gemini skills link ./skills/$s; done
```

`/skills` コマンド（または `gemini skills list`）で読み込まれたか確認できます。

---

## OpenAI Codex（方式 A）

```bash
mkdir -p ~/.agents/skills
cp -r skills/research skills/analysis skills/argument skills/logic-check ~/.agents/skills/
```

`~/.agents/skills/` は Gemini CLI も読み込むため、両方を使う場合は 1 か所に置けば済みます。
Codex の古い版では `~/.codex/skills/` を使います。`/skills` で読み込まれたか確認できます。

---

## 方式 B・C の注意点

- 方式 A では、AI が必要なときに必要な資料だけを読み込みます。方式 B・C では、指示文から「ナレッジファイル「○○」」として資料を参照させています。資料を読まずに進めることがあれば、「ナレッジの research.md の「references/search-strategy.md」節に従って」のように明示してください。
- [ベンチマーク](../benchmarks/research/2026-12-07-v2/README.md) は Claude で測定したものです。ChatGPT・Gemini での効果は測定していません。
