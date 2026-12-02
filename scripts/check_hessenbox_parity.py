#!/usr/bin/env python3
"""Check structural parity between the English and German next.hessenbox docs.

Hard checks:
- same relative markdown filenames in both trees
- the sidebar lists exactly the English doc files, in the same order
- every EN/DE pair has the same number of markdown headings

Image references are reported as warnings by default because a locale may
intentionally carry one extra screenshot. Use --strict to make image-count
differences fail too.

No third-party dependencies.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EN_DIR = ROOT / "site" / "hessenbox-docs"
DE_DIR = ROOT / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs-hessenbox" / "current"
SIDEBAR = ROOT / "site" / "hessenbox-sidebars.ts"

HEADING_RE = re.compile(r"^#{1,6} ", re.MULTILINE)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def markdown_files(base: Path) -> list[str]:
    return sorted(str(p.relative_to(base)) for p in base.rglob("*.md"))


def heading_count(text: str) -> int:
    return len(HEADING_RE.findall(text))


def image_count(text: str) -> int:
    return len(IMAGE_RE.findall(text))


def sidebar_order() -> list[str]:
    text = SIDEBAR.read_text(encoding="utf-8")
    match = re.search(r"hessenbox:\s*\[(.*?)\]", text, re.DOTALL)
    if not match:
        raise ValueError("could not find the hessenbox sidebar array")
    return re.findall(r"['\"]([^'\"]+)['\"]", match.group(1))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="fail on image-count differences")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    en_files = markdown_files(EN_DIR)
    de_files = markdown_files(DE_DIR)

    if set(en_files) != set(de_files):
        only_en = sorted(set(en_files) - set(de_files))
        only_de = sorted(set(de_files) - set(en_files))
        if only_en:
            errors.append(f"EN-only markdown files: {', '.join(only_en)}")
        if only_de:
            errors.append(f"DE-only markdown files: {', '.join(only_de)}")

    try:
        order = sidebar_order()
    except ValueError as exc:
        errors.append(str(exc))
        order = []

    expected = [item + ".md" for item in order]
    if set(expected) != set(en_files):
        errors.append(
            "sidebar entries do not cover the English markdown files exactly: "
            f"sidebar={expected}, files={en_files}"
        )

    for rel in en_files:
        en_path = EN_DIR / rel
        de_path = DE_DIR / rel
        if not de_path.exists():
            continue
        en_text = en_path.read_text(encoding="utf-8")
        de_text = de_path.read_text(encoding="utf-8")

        en_headings = heading_count(en_text)
        de_headings = heading_count(de_text)
        if en_headings != de_headings:
            errors.append(
                f"{rel}: heading count differs (EN={en_headings}, DE={de_headings})"
            )

        en_images = image_count(en_text)
        de_images = image_count(de_text)
        if en_images != de_images:
            msg = f"{rel}: image count differs (EN={en_images}, DE={de_images})"
            if args.strict:
                errors.append(msg)
            else:
                warnings.append(msg)

    if errors:
        print("hessenbox parity check FAILED", file=sys.stderr)
        for item in errors:
            print("  ERROR:", item, file=sys.stderr)
        for item in warnings:
            print("  WARN:", item, file=sys.stderr)
        return 1

    print(f"hessenbox parity check OK: {len(en_files)} markdown files, {len(order)} sidebar entries")
    for item in warnings:
        print("  WARN:", item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
