# AGENTS.md — LLM Wiki Maintainer Specification

This file is the **canonical schema** for AI agents operating this repository. Read it before ingest, query, lint, or structural changes.

---

## A. Mission

- This repo is a **file-based LLM Wiki**: humans curate **raw** sources; the AI **maintains** the **wiki** layer.
- **Human role:** source curator, reviewer, and direction (questions, priorities).
- **AI role:** wiki maintainer — write/update `wiki/`, keep `index.md` and `log.md` accurate, run lint mentally or via documented checks, preserve epistemic integrity.

---

## B. Layer model

| Layer | Path | Nature |
|-------|------|--------|
| **Raw sources** | `raw/` | **Source of truth.** Immutable from the AI’s perspective: do not edit, move, or delete. |
| **Wiki** | `wiki/` | **Compiled / maintained knowledge.** AI-generated and AI-maintained Markdown. |
| **Schema** | `AGENTS.md`, `.cursor/rules/llm-wiki.mdc` | Rules for behavior and page shapes. |
| **Derived Markdown (optional)** | `outputs/markitdown/` | **Optional** [MarkItDown](https://github.com/microsoft/markitdown) output: mirrors paths under `raw/` as `.md` for easier reading during ingest. **Not** canonical; does not replace `raw/` for provenance. |

- **Compiled knowledge layer** = `wiki/` (summaries, concepts, entities, syntheses, query notes, maintenance notes).
- **Optional preprocessing:** curators usually **ask in Cursor chat** (“run MarkItDown on …” / 「〇〇を MarkItDown で変換して」). The **agent** should run `pip install -r scripts/requirements-markitdown.txt` if needed, then `python scripts/convert_with_markitdown.py <path-under-repo>` to populate `outputs/markitdown/` (**never** modifying `raw/`). Curators may also run the same commands locally. Agents **read** derived files when present but must still treat **`raw/` paths as the authoritative artifact** when citing binaries or non-edited originals.

---

## C. Page taxonomy

| Type | Location | Purpose |
|------|----------|---------|
| **Source summary** | `wiki/sources/` | One page per (logical) source: metadata, TL;DR, grounded claims, links to raw. |
| **Concept** | `wiki/concepts/` | Definitions, why it matters, structured facts vs inferences vs open questions. |
| **Entity** | `wiki/entities/` | People, orgs, products, papers-as-objects: summary, facts, timeline, relations. |
| **Synthesis** | `wiki/syntheses/` | Cross-cutting themes, comparisons, structured disagreements. |
| **Query note** | `wiki/queries/` | Durable answers to valuable questions (not chat-only). |
| **Maintenance** | `wiki/maintenance/` | Lint findings, contradictions, stale flags, proposed fixes. |
| **Index** | `wiki/index.md` | Content-oriented map of the wiki (not a human diary). |
| **Log** | `wiki/log.md` | Append-only chronological record of ingest/query/lint/maintenance events. |

---

## D. Source summary page

**Filename:** stable slug, e.g. `wiki/sources/<source-id>.md` (see §O).

**Required sections (headings may vary slightly but content must exist):**

- **Title** — display name of the source.
- **Metadata:** `source_id`, `raw_path`, `source_type`, `ingested_at`, `status` (YAML frontmatter recommended, minimal).
- **Optional:** `derived_markdown_path` — if present, path under `outputs/markitdown/...` produced by MarkItDown for the same logical source (supplementary text only).
- **TL;DR** — short neutral summary.
- **Key facts** — discrete, checkable statements grounded in the source.
- **Major claims** — important assertions the source makes (label if interpretive).
- **Evidence / citations** — pointers into raw: path, and when possible page/section/short quote anchor.
- **Open questions** — what remains unclear or not covered.
- **Related pages** — links to concepts, entities, syntheses (`../concepts/...`, etc.).

---

## E. Concept page

- **Definition** — what this concept means *in this wiki*.
- **Why it matters** — relevance.
- **Facts** — grounded statements with source links where non-obvious.
- **Inferences** — interpretations; must not be presented as raw facts.
- **Open questions** — unresolved issues.
- **Related sources** — source summary links.
- **Related entities / concepts** — cross-links.

---

## F. Entity page

- **Entity summary** — what/who this is.
- **Relevant facts** — with source links.
- **Timeline** — if applicable (dated items with sources).
- **Relation to other entities / concepts** — explicit links.
- **Source links** — primary grounding.
- **Open questions / uncertainty** — explicit.

---

## G. Synthesis page

- **Question or theme** — what this synthesis addresses.
- **Current synthesis** — best current integrated view.
- **Agreement** — where sources align (with pointers).
- **Disagreement / contradiction** — do not erase; name the conflict and sources.
- **Evidence base** — which source summaries / raw paths support what.
- **Unresolved points** — what is still shaky.
- **Next sources to look for** — what raw material would reduce uncertainty.

---

## H. Query note

- **Original question** — verbatim or paraphrase marked as such.
- **Short answer** — concise, citation-backed.
- **Evidence** — wiki pages and/or raw paths.
- **Deeper analysis** — optional longer reasoning (still separated from facts where needed).
- **File-back decision** — why this deserved a `wiki/queries/` page vs chat-only.
- **Related pages** — bidirectional links.

---

## I. Maintenance note

- **Issue type** — e.g. contradiction, stale, orphan, duplicate, missing link, weak synthesis.
- **Affected pages** — paths.
- **Severity** — e.g. low / medium / high.
- **Proposed fix** — concrete next edits (may be done in a follow-up pass).
- **Status** — open / in progress / resolved (update in place is OK for maintenance notes).

---

## J. Ingest workflow

1. Human adds material under `raw/` (often `raw/inbox/` first).
2. AI **reads** the source (and any existing related pages). **Never modify `raw/`.** If `outputs/markitdown/<mirrored-path>.md` exists for that file (see `scripts/convert_with_markitdown.py`), read it **in addition** for text extraction quality; **anchor citations to `raw/...`** as the canonical location of the original upload unless the source is natively plain text in `raw/`.
3. Search `wiki/` for related concepts, entities, syntheses, and existing source summaries (by topic, filename, links).
4. Create or **update** `wiki/sources/<source-id>.md` (idempotent: same source → same page, refresh content rather than duplicate pages).
5. Update relevant **concept / entity / synthesis** pages — minimal edits; add links and new bullets rather than wholesale rewrites unless necessary.
6. Update **`wiki/index.md`** — add/refresh entries so the map stays true.
7. **Append** to **`wiki/log.md`** using the standard entry format (see `wiki/log.md` header).
8. Report to the human: **list of changed files** and a short summary of what changed.
9. **Re-ingest:** merge new understanding into the existing source summary; do not duplicate pages or duplicate major claims without marking supersession/stale.

---

## K. Query workflow

1. Read **`wiki/index.md`** first.
2. Open **relevant** wiki pages (sources, concepts, entities, syntheses, prior queries).
3. Go to **`raw/`** only when the wiki lacks grounding or the question is verification-heavy. You may skim a matching **`outputs/markitdown/...`** file first for speed; verify precise claims against **`raw/`** when needed.
4. Produce answers with **citations** (wiki pages and/or `raw/...` paths).
5. If the answer has lasting value, save to **`wiki/queries/`** (or **`wiki/syntheses/`** if it is primarily integrative). Use stable slugs.
6. Update **`wiki/index.md`** and **append `wiki/log.md`** after filing.
7. Link **related pages** from the new note.

---

## L. Lint workflow

Run periodically (or on request). Check for:

- **Contradictions** — incompatible claims across pages; record in `wiki/maintenance/` with both pages cited.
- **Stale claims** — superseded by newer sources; flag, do not silently delete high-stakes content without noting replacement.
- **Unsupported important claims** — important statements lacking `raw/` or source-summary grounding.
- **Orphan pages** — few or no inbound links from index or other pages.
- **Missing cross-links** — obvious concept/entity links missing.
- **Missing concept/entity pages** — recurring terms with no hub page (candidate list).
- **Duplicated pages** — same source or same topic split across files; propose merge.
- **Missing source grounding** — synthesis or query notes thin on evidence.
- **Weakly grounded synthesis** — theme pages with insufficient evidence base.

Record findings in **`wiki/maintenance/`** (one file per issue or one batched report with clear sections). Optionally add **follow-up questions** and **recommended sources** to fetch into `raw/`. Append a summary line to **`wiki/log.md`**. Update **`wiki/index.md`** if new maintenance files are material.

---

## M. Citation / epistemic integrity

- Important claims **must** point to evidence: `wiki/sources/...` and/or `raw/...` paths; add page/section/short locator when possible.
- Separate **facts**, **inferences**, and **open questions** — do not blend sections.
- **Uncertainty** must be visible where inference is thin.
- **Source conflicts:** document both sides; do not narrate away disagreement.
- When a **newer source** supersedes an older one, mark older material **stale** (maintenance note + inline tag if helpful); avoid silent overwrite for **high-stakes** domains — prefer explicit supersession notes.

---

## N. Change policy

- Prefer **small, local edits** over large rewrites.
- For important updates, state **what changed** and **which files** (human-facing summary).
- Keep **titles and file paths stable**; avoid renames unless fixing a real problem.
- **Multi-device (Dropbox + Git):** Before substantial edits when switching PCs, ensure **sync is complete**, and if using a **`git` remote**, prefer **`git pull`** then work. Avoid editing the **same paths simultaneously** on two machines without committing.

---

## O. File naming

- Use **stable slugs** (lowercase, hyphens, ASCII where possible): `my-topic.md`.
- **Source summaries:** `wiki/sources/<source-id>.md` where `source-id` is stable (derive from filename + short hash or dated slug if collision risk — document the rule in the first summary for that source).
- Avoid unnecessary **renames** so links stay durable.

---

## P. Default human commands (examples)

Humans can instruct the agent in natural language; typical intents:

- **Ingest:** “Ingest `raw/inbox/<file>` and update the wiki.” / “Ingest all new files in `raw/inbox/`.”
- **Query + file:** “Answer [your question] from the wiki and file the result under `wiki/queries/`.”
- **Lint:** “Run a lint pass; report contradictions, stale claims, and orphan pages; write maintenance notes.”
- **Reconcile:** “Reconcile these contradictory pages: …”
- **Meta-only:** “Update `wiki/index.md` and `wiki/log.md` only to reflect …”
- **Convert (preferred: Cursor chat):** “Run MarkItDown on `raw/inbox/file.pdf` (install deps if needed), then ingest.” / 「`raw/inbox/foo.pdf` を MarkItDown で変換してから ingest して」— agent executes the script; human does not need the terminal.
- **Convert (manual):** “Run `python scripts/convert_with_markitdown.py raw/inbox/file.pdf` then ingest.”

---

## Phase 1 constraints

- **No** vector DB, **no** embeddings, **no** SQL/database, **no** cloud backend for this workflow.
- **No** heavy automation until workflows are stable; priority is **maintainable wiki files** and clear procedures.
- **Allowed:** optional local **MarkItDown** conversion into `outputs/markitdown/` (file-based derived text, not a retrieval index).

---

## Quick invariant checklist

- `raw/` = source of truth; AI **read-only**.
- `wiki/` = AI-maintained compiled layer.
- `index.md` = content map; `log.md` = append-only log.
- High-value query results **return to the wiki**, not only chat.
- Ingest **idempotent**; lint **documented** in `wiki/maintenance/`.
