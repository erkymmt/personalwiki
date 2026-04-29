#!/usr/bin/env python3
"""
Convert a file under this repo to Markdown using Microsoft MarkItDown.
Writes derived markdown under outputs/markitdown/<mirrors raw/... path>.md

Does NOT modify raw/ — output is a derived artifact in outputs/

Install (optional):
  pip install -r scripts/requirements-markitdown.txt
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def _find_repo_root(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "AGENTS.md").is_file():
            return p
    return start.resolve()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert a file to Markdown via MarkItDown → outputs/markitdown/…",
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Path to a source file (e.g. raw/inbox/paper.pdf)",
    )
    parser.add_argument(
        "-o",
        "--output-root",
        type=Path,
        default=None,
        help="Override output root (default: <repo>/outputs/markitdown)",
    )
    args = parser.parse_args()

    src = args.input.resolve()
    if not src.is_file():
        print(f"error: not a file: {src}", file=sys.stderr)
        return 1

    repo = _find_repo_root(src)
    if args.output_root is None:
        out_root = repo / "outputs" / "markitdown"
    else:
        out_root = args.output_root.resolve()

    try:
        rel = src.relative_to(repo)
    except ValueError:
        print(
            "error: input must live under the repository root (same tree as AGENTS.md)",
            file=sys.stderr,
        )
        return 1

    out_path = out_root / rel
    out_path = out_path.with_suffix(".md")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        from markitdown import MarkItDown
    except ImportError:
        print(
            "error: markitdown is not installed.\n"
            "  pip install -r scripts/requirements-markitdown.txt\n"
            "See: https://github.com/microsoft/markitdown",
            file=sys.stderr,
        )
        return 2

    md = MarkItDown(enable_plugins=False)
    result = md.convert(str(src))
    text = result.text_content if result else ""
    header = (
        f"<!-- derived by MarkItDown | source: {rel.as_posix()} -->\n"
        f"<!-- not canonical — canonical binary/text is under raw/ -->\n\n"
    )
    out_path.write_text(header + text, encoding="utf-8", newline="\n")
    print(out_path.as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
