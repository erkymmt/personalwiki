# PersonalWiki — Karpathy-style LLM Wiki（ファイルベース）

## これは何か

このリポジトリは、人間が書き溜めたメモ置き場ではありません。**人間が `raw/` に一次ソースを集め、AI が `wiki/` を執筆・保守する**ための **LLM Wiki システム**です。正本は `raw/`、編集可能な知識層は主に `wiki/`（主筆は AI）です。

詳細な行動規範とスキーマは **[`AGENTS.md`](AGENTS.md)** を参照してください（AI エージェントの canonical document です）。

---

## 役割分担

| 役割 | 担当 | 内容 |
|------|------|------|
| **Source curator / reviewer** | 人間 | `raw/` への投入、優先度・問いの提示、レビュー |
| **Wiki maintainer** | AI | `wiki/` の作成・更新、`index.md` / `log.md` の保守、lint 観点の記録 |

---

## どこに何を置くか

| 場所 | 役割 |
|------|------|
| **`raw/`** | 一次ソース（PDF、クリップ、記事 MD、メモ、スライド等）。**ソース・オブ・トゥルース**。AI は原則 **読むだけ**（書き換えない） |
| **`raw/inbox/`** | 新着ソースの最初の投入先 |
| **`wiki/`** | AI が保守する永続 Markdown ナレッジベース（要約・概念・エンティティ・統合・クエリノート・メンテ） |
| **`outputs/`** | 任意。外向けレポートや一時成果物。**正本ではない** |
| **`outputs/markitdown/`** | （任意）[MarkItDown](https://github.com/microsoft/markitdown) で `raw/` をミラーした派生 Markdown。ingest の読みやすさ用。**正本は常に `raw/`** |
| **`scripts/`** | 補助スクリプト（任意で MarkItDown 変換など） |

---

## （任意）MarkItDown で前処理してから ingest

PDF / Office などを **Markdown 風テキストに変換**して読み取り品質を上げたい場合に使えます。変換は **`raw/` を書き換えません** — 出力は `outputs/markitdown/` のみです。

### おすすめ: Cursor のチャットで頼む（ターミナル不要）

エージェントに **コマンドを実行してもらう**形にできます（初回は依存の `pip install` もエージェントが実行する想定です）。

**例（日本語）:**

- 「`raw/inbox/〇〇.pdf` を MarkItDown で変換して」
- 「そのあと ingest もして」

**例（英語）:**

- `Run MarkItDown on raw/inbox/paper.pdf (install Python deps if needed), then ingest.`

→ スクリプトが **`outputs/markitdown/raw/inbox/...`** に派生 `.md` を書きます。

### 自分でターミナルからやる場合

```bash
pip install -r scripts/requirements-markitdown.txt
python scripts/convert_with_markitdown.py raw/inbox/your-file.pdf
# → outputs/markitdown/raw/inbox/your-file.md
```

そのあと通常どおり ingest を指示すれば、エージェントは `AGENTS.md` に従い **`raw/` を正本**にしつつ、派生 MD があれば **補助的に**参照できます。不要ならスキップで構いません。

---

## 基本運用

1. 収集したソースを **`raw/inbox/`**（など `raw/` 配下）に置く  
2. （任意）**チャットで**「MarkItDown で変換して」と頼む（または上記ターミナル手順）  
3. Cursor で **ingest** を指示する（下記コマンド例）  
4. AI が **`wiki/sources/`** に source summary を作り、関連する **concept / entity / synthesis** を更新し、**`wiki/index.md`** と **`wiki/log.md`** を更新する  
5. 調べ物（query）のうち **価値が高い結果**は **`wiki/queries/`** や **`wiki/syntheses/`** に戻す  
6. 定期的に **lint**（矛盾・古さ・孤立ページ等）を走らせ、**`wiki/maintenance/`** に記録する  

---

## Cursor に伝えるコマンド例（英語プロンプトの例）

実務では日本語でも構いません。意図が同じなら動きます。

- **Ingest（単一）**  
  `Ingest the new PDF in raw/inbox and update the wiki.`

- **MarkItDown してから ingest（任意・チャット推奨）**  
  `Run MarkItDown on raw/inbox/paper.pdf (install deps if needed), then ingest and update the wiki (cite raw/ as canonical).`  
  日本語例: 「`raw/inbox/paper.pdf` を MarkItDown で変換してから ingest して」

- **Ingest（複数）**  
  `Ingest all new sources in raw/inbox/ and update source summaries and the index.`

- **Query → wiki に保存**  
  `Answer this question from the wiki and file the result into wiki/queries/ with citations.`

- **Lint**  
  `Run a lint pass and report contradictions, stale claims, and orphan pages; write findings under wiki/maintenance/.`

- **矛盾の整理**  
  `Reconcile these contradictory wiki pages: wiki/concepts/foo.md and wiki/syntheses/bar.md — document conflicts, don’t erase disagreement.`

- **メタのみ**  
  `Update wiki/index.md and wiki/log.md only to reflect the new synthesis page at wiki/syntheses/baz.md.`

---

## Lint で見る観点（定期実行の目安）

AI に定期実行させる想定のチェックです（`README` と **`AGENTS.md`** の **Lint workflow** にも記載）。

- **contradictory claims** — ページ間で食い違う主張  
- **stale claims** — 新しいソースで陳腐化した記述  
- **unsupported important claims** — 根拠の薄い重要主張  
- **orphan pages** — 他からほとんどリンクされないページ  
- **missing backlinks / cross-links** — 概念・エンティティへのリンク不足  
- **duplicate pages** — 同じソース・同じテーマの重複  
- **missing concept / entity pages** — 繰り返し出てくる用語にハブがない  
- **weakly grounded synthesis** — エビデンスが薄い統合  
- **candidate next sources / next questions** — `raw/` に足すべき材料・未解決の問い  

結果は **`wiki/maintenance/`** に残し、**`wiki/log.md`** に一行サマリを append します。

---

## 複数PCで同じものを見る（Dropbox と Git）

このワークスペースは **`~/Dropbox/...`** 直下にあり得る構成です。**同じ Dropbox アカウントでログインしているPC同士では、フォルダが自動同期**されます。それに加えて **Git** を使うと、履歴が明確になり、競合にも対処しやすくなります。

### 使い分けのイメージ

| 手段 | 役割 |
|------|------|
| **Dropbox** | 複数機で **同じディレクトリの実ファイル** を揃える（同期が終われば同じ編集済みコンテンツが見える）。 |
| **Git** | **`commit` でスナップショット**、必要なら **リモート**（GitHub 等・**private を推奨**）へ `push` / 他PCで `pull`。誰がどの版か追いやすい。 |

**おすすめ:** Dropbox の同期 **に加え**、別途 **Git のリモート**を用意すると、別回線だけの機械やクラウンドライブだけのときでも **明示的な `pull` で状態を確定**できて安心です。**機密ソースを含むので private リポジトリを使ってください。**（公開リモートへはしないこと。）

### 初回（このフォルダで）

リポジトリルートで次のようにすると、複数機で共通の歴史を持てます。

```bash
cd /path/to/PersonalWiki
git status   # 既に `.git` があるか確認（なければ下記）
git init
git add -A
git commit -m "Initial commit: LLM Wiki scaffold"
```

リモート（例: GitHub の **private** 空リポジトリ）がある場合は:

```bash
git branch -M main
git remote add origin git@github.com:YOUR_USERNAME/PersonalWiki.git
git push -u origin main
```

### 日常の運用ルール（重要）

1. **作業する前**：他PCやインジェストで変更があったかもしれないときは、Dropbox の **同期完了**を待ち、できるなら **`git pull`**（リモートを使う場合）で最新を取り込んでから編集する。  
2. **作業したあと**：意味のある区切りで **`git add` / `commit`**。リモートを使っているなら **`git push`**。  
3. **同じファイルを二台で同時に編集しない**（競合や Dropbox の競合コピーを避ける）。Switch するときは一区切りコミットまたは同期確認。  
4. **Git の `.git` フォルダも Dropbox で同期される**場合、両方のPCでいっぺんに **`git gc` を走らせる**ようなことはしない、など過度に重い並列操作は避ける。通常の編集〜コミットは問題になりにくい。

### 別のPCだけで「Dropbox が無い」「別パスに置きたい」場合

```bash
git clone git@github.com:YOUR_USERNAME/PersonalWiki.git ~/どこでも/PersonalWiki
```

または既存 Dropbox 同期フォルダをそのPCで開くだけ。**同じブランチ運用するなら、常にコミット＋同期（＋pull）の順が安全**です。

### 競合したら

Markdown の競合マーカーを手で直すか、Cursor で直す。そのあと **`git add` と `commit`**（必要なら `wiki/maintenance/` に経緯を一行メモする程度でよい）。

---

## やってはいけないこと

- **`raw/` を AI に勝手に編集させる**（不変条件の例外は人間が明示したときのみ）  
- **`wiki/` を人間が全面的に手書きで置き換える**前提にしない（レビューと方針の反映は可）  
- **重要主張をソース無しで残す**  
- **query の結果をチャットだけで消費して蓄積しない**（価値があれば `wiki/` へ）  

---

## サンプル（説明のみ — ファイルは任意）

運用イメージの **synthetic example** です（実ファイルを置く必要はありません）。

- 人間が `raw/inbox/2026-04-05-example-clip.md` に Web クリップを保存  
- **source_id** を `2026-04-05-example-clip` のように安定させる  
- AI が `wiki/sources/2026-04-05-example-clip.md` を作成し、`wiki/index.md` のトピック一覧へリンク、`wiki/log.md` に  
  `## [2026-04-05] ingest | 2026-04-05-example-clip | Example clip`  
  を append  

---

## 将来拡張（phase 1 では主目的にしない）

- ブラウザ UI、ローカル検索 CLI、追加の自動化は **ワークフローが固まってから**（Git と Dropbox の並用は別枠として可）  
- **vector DB / embeddings / DB / クラウドバックエンド**は **phase 1 では導入しない**（`AGENTS.md` に明記）  
- **MkDocs / Obsidian / Quartz / GitHub Pages** は中枢にしない（必要なら後から薄く足す）  

phase 1 の主眼は **AI-maintained wiki の運用ループ**（ingest → query → file-back → lint）です。

---

## ドキュメントの読み順（エージェント・人間共通）

1. **`AGENTS.md`** — ミッション、ページ型、ingest/query/lint、引用方針  
2. **`wiki/index.md`** — 現在のコンテンツマップ  
3. **`wiki/log.md`** — 時系列の append-only ログ  

---

## ライセンス・機密

必要に応じてリポジトリルートにライセンスや取り扱い注意を追加してください（本テンプレートでは未定義です）。
