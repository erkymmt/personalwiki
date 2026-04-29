# Wiki log — append-only

**TL;DR:** Operational history for this wiki. **Append only** at the end (newest entries at the bottom). Do not rewrite past entries except to fix clear corruption; corrections should add a new entry that references the fix.

---

## Entry format (machine- and human-friendly)

Each entry is one markdown **h2** line followed by optional body text.

### Pattern

```text
## [YYYY-MM-DD] <kind> | <field1> | <field2>
```

- **`YYYY-MM-DD`** — UTC date unless you annotate a local timezone in the body.
- **`kind`** — one of: `ingest`, `query`, `lint`, `maintenance`, `meta` (use `meta` for index-only or policy updates).
- **Pipe-separated fields** — keep **exactly two** `|` separators (three fields after the date), so scripts can parse:

| kind | field1 | field2 |
|------|--------|--------|
| `ingest` | `source-id` | short title |
| `query` | topic slug or keyword | short label |
| `lint` | scope (`wiki`, `sources`, …) | short label |
| `maintenance` | issue id or slug | short label |
| `meta` | what changed | short label |

### Optional body

After the `##` line, add bullets for:

- **Files touched** (paths relative to repo root)
- **One-line summary** of the change
- **Follow-ups** if any

---

**Log entries (each entry is one `##` line; append only):**

## [2026-04-05] meta | seed | initial wiki scaffold

- Initialized `wiki/` structure per `AGENTS.md`.
- Files: `wiki/index.md`, `wiki/log.md`, section indexes under `wiki/*/index.md`.
- No raw sources ingested yet.

---

_End of log — append new entries below this line._
