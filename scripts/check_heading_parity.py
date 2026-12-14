#!/usr/bin/env python3
"""Check heading-count parity between an English docs tree and its German mirror.

For every markdown file present in the EN tree, the corresponding DE file must
exist and contain the same number of markdown headings (lines starting with
1-6 '#'). This mirrors the structural check scripts/check_hessenbox_parity.py
performs for the hessenbox corpus, generalized to any pair of trees.

Usage:
    python3 scripts/check_heading_parity.py <en_dir> <de_dir>

Exit code 0 when every EN/DE pair is heading-parity-equal; 1 otherwise (with a
per-file listing). Files present only in DE are reported but do not fail.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^#{1,6}\s+", re.MULTILINE)


def markdown_files(base: Path) -> list[str]:
    return sorted(str(p.relative_to(base)) for p in base.rglob("*.md") if p.is_file())


def heading_count(text: str) -> int:
    return len(HEADING_RE.findall(text))


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    en_dir = Path(sys.argv[1])
    de_dir = Path(sys.argv[2])
    if not en_dir.is_dir() or not de_dir.is_dir():
        print(f"error: EN or DE dir missing ({en_dir} / {de_dir})")
        return 2

    bad: list[str] = []
    for rel in markdown_files(en_dir):
        en, de = en_dir / rel, de_dir / rel
        if not de.is_file():
            bad.append(f"{rel}: MISSING DE file")
            continue
        n_en = heading_count(en.read_text(encoding="utf-8"))
        n_de = heading_count(de.read_text(encoding="utf-8"))
        if n_en != n_de:
            bad.append(f"{rel}: EN headings={n_en} DE headings={n_de}")

    if bad:
        print("Heading parity failures:")
        for line in bad:
            print(f"  - {line}")
        return 1
    print("OK: all EN/DE pairs are heading-parity-equal.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
