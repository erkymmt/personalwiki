# scripts/

Phase 1 の主眼は **`AGENTS.md` に沿った ingest / query / lint** です。ここには **任意の前処理**として [MarkItDown](https://github.com/microsoft/markitdown) を置いています。

---

## MarkItDown（任意・品質向上）

**目的:** `raw/` の PDF / Office / その他を Markdown 風テキストにし、ingest 時の **読み取り品質**を上げる。  
**前提:** **`raw/` は書き換えない**。派生ファイルは **`outputs/markitdown/`** にだけ出る（正本は常に `raw/`）。

### おすすめ: Cursor チャットから依頼する

ユーザーは **ターミナルを開かなくてよい**。例:

- 「`raw/inbox/example.pdf` を MarkItDown で変換して」

エージェントは **初回など必要なとき** `pip install -r scripts/requirements-markitdown.txt` を実行し、続けて下記の `python scripts/convert_with_markitdown.py ...` を実行する。

### インストール（手動の場合）

```bash
pip install -r scripts/requirements-markitdown.txt
```

形式だけ絞る場合は MarkItDown 側のドキュメントに従い、`markitdown[pdf,docx]` などに変更してよいです。

### 使い方（手動・リポジトリルートから）

変換したい **`raw/` 内のファイル**を渡します。

```bash
python scripts/convert_with_markitdown.py raw/inbox/example.pdf
```

出力は **`outputs/markitdown/` 以下に `raw/` と同じ相対パス**で `.md` になります（例: `outputs/markitdown/raw/inbox/example.md`）。標準出力にそのパスを1行で出します。

### ingest とエージェント

- エージェントは **`AGENTS.md`** に従い、派生 MD があれば **補助的に読む**一方、**引用・出所の主軸は `raw/`** に置きます。
- `wiki/sources/` の frontmatter に任意で `derived_markdown_path` を書いてよいです。

---

## その他（将来）

安定したら、例えば次のような補助を足せます（必須ではありません）。

- `wiki/` 内リンクの存在チェック  
- `wiki/log.md` エントリ形式の検証  
