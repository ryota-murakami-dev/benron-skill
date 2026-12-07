# ChatGPT・Gemini などで使う

このリポジトリのスキルは、Claude 以外の AI でも使えます。
使い方は、その AI が **スキル（SKILL.md 形式）を読み込めるか** で 2 通りに分かれます。

| 方式 | 対応する環境 | 使うファイル |
| --- | --- | --- |
| **A. スキルとして入れる** | Claude（Code / Claude.ai / API）、ChatGPT の Skills、OpenAI Codex、Gemini CLI | `skills/<スキル名>/` フォルダ、または `dist/<スキル名>.zip` |
| **B. 指示＋ナレッジとして入れる** | ChatGPT のカスタム GPT・プロジェクト、Gemini の Gem | `dist/<スキル名>/instructions.md` と `dist/<スキル名>/knowledge/` |
| **C. 1 ファイルで渡す** | ファイルを添付できない環境、API のシステムプロンプト | `dist/<スキル名>/all-in-one.md` |

`dist/` 以下は `skills/` から自動生成したものです（`python3 scripts/build.py`）。
GitHub の画面から各ファイルを開き、「Download raw file」でダウンロードできます。

> 各サービスの画面や上限は変わることがあります。手順どおりに見つからない場合は、各サービスのヘルプを確認してください（2026 年 12 月時点の情報）。

---

## ChatGPT

### Skills 機能を使う（方式 A）

Skills 機能が使えるプランの場合は、スキルをそのまま入れられます。

1. `dist/benron-research.zip` をダウンロードする
2. ChatGPT の「Skills」から作成 →「コンピュータからアップロード」で zip を選ぶ
3. スキャンが終わると使えるようになる（反映まで時間がかかることがあります）

### カスタム GPT を作る（方式 B）

1. ChatGPT の「GPT を探す」→「作成する」→「構成」タブを開く
2. **指示**：`dist/benron-research/instructions.md` の中身をすべて貼り付ける（上限 8,000 文字。生成時に超えていないことを確認しています）
3. **知識（ナレッジ）**：`dist/benron-research/knowledge/` の `.md` ファイルをすべてアップロードする
4. **機能**：「ウェブ検索」をオンにする（リサーチスキルでは必須）
5. 名前（例：弁論リサーチ）を付けて保存する

### プロジェクトを使う（方式 B）

1. 新しいプロジェクトを作り、「指示」に `instructions.md` の中身を貼り付ける
2. プロジェクトの「ファイル」に `knowledge/` の `.md` ファイルを追加する

---

## Gemini

### Gem を作る（方式 B）

1. Gemini の「Gem マネージャー」→「新しい Gem」を開く
2. **カスタム指示**：`dist/benron-research/instructions.md` の中身をすべて貼り付ける
3. **知識**：`dist/benron-research/knowledge/` の `.md` ファイルをアップロードする（上限は 10 ファイル程度。生成時に超えていないことを確認しています）
4. 名前（例：弁論リサーチ）を付けて保存する

Gem は Google 検索を使って回答できます。調べものの依頼では「ウェブで調べて」と添えると確実です。

### Gemini CLI（方式 A）

Gemini CLI のスキル機能は実験的機能のため、設定で有効にしてから使います。

```bash
# 例：個人用のスキルフォルダに入れる
mkdir -p ~/.gemini/skills
cp -r skills/benron-research ~/.gemini/skills/
# または、このリポジトリのフォルダをリンクする
gemini skills link ./skills/benron-research
```

`/skills` コマンド（または `gemini skills list`）で読み込まれたか確認できます。

---

## OpenAI Codex（方式 A）

```bash
mkdir -p ~/.agents/skills
cp -r skills/benron-research ~/.agents/skills/
```

`~/.agents/skills/` は Gemini CLI も読み込むため、両方を使う場合は 1 か所に置けば済みます。
Codex の古い版では `~/.codex/skills/` を使います。`/skills` で読み込まれたか確認できます。

---

## 方式 B・C の注意点

- 方式 A では、AI が必要なときに必要な資料だけを読み込みます。方式 B・C では、指示文から「ナレッジファイル「○○」」として資料を参照させています。資料を読まずに進めることがあれば、「ナレッジの search-strategy.md に従って」のように明示してください。
- `benron` スキルは `benron-research` スキルと組み合わせる前提で書かれています。GPT や Gem では別々の GPT・Gem として作るか、`benron` のナレッジに `benron-research/knowledge/` のファイルも加えてください（Gem では合計 10 ファイル程度までに収めてください）。
- [ベンチマーク](../benchmarks/2026-12-research/README.md) は Claude で測定したものです。ChatGPT・Gemini での効果は測定していません。
