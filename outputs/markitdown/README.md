# outputs/markitdown/

**TL;DR:** [MarkItDown](https://github.com/microsoft/markitdown) で `raw/` のファイルから生成した **派生 Markdown** を置く場所です。**正本は `raw/`** のままです（このフォルダは読み取り用の前処理結果）。

## 何のためか

- PDF や Office などを、エージェントが読みやすい **プレーンテキスト寄りの MD** に変換して **ingest の質**を上げる。
- `wiki/` の **コンパイルされた知識**ではなく、**ソースの機械可読コピー**に近い層です。

## 生成方法

**おすすめ:** Cursor のチャットで「`raw/inbox/example.pdf` を MarkItDown で変換して」と依頼し、エージェントに `pip` / `python scripts/convert_with_markitdown.py` を実行してもらう（ルートの **`README.md`** 参照）。

手元のターミナルからやる場合の例:

```bash
pip install -r scripts/requirements-markitdown.txt
python scripts/convert_with_markitdown.py raw/inbox/example.pdf
```

出力パスは `raw/inbox/example.pdf` → `outputs/markitdown/raw/inbox/example.md` のように **リポジトリ相対パスをミラー**します。

## ingest 時のすすめ

- バイナリだけだと抜け漏れしやすい場合は、**同じ論理ソースについて**上記パスに派生 MD があるか確認し、**ソース summary の材料**にする（可能なら `wiki/sources/` の frontmatter に `derived_markdown_path` を書く — `AGENTS.md` 参照）。
- 重要主張の根拠は引き続き **`raw/` のパス**を優先して citation に含める。
