#!/usr/bin/env python3
"""Entry for make.fun bounty: Planet Earth v2.0 Patch Notes.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "v2.0 Patch: Fixed climate change, removed microplastics, disabled mosquito bites, doubled all pizza's nutrition value."
# Gate: 1-180 chars, UTF-8, not only whitespace. This entry is 118 chars.


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
