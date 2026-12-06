#!/usr/bin/env python3
"""
Check for broken internal links in the hessenbox and suite docs (EN and DE).
Handles relative paths and anchor links (e.g., ../intro.md#accessibility).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EN_DIR = ROOT / "site" / "hessenbox-docs"
DE_DIR = ROOT / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs-hessenbox" / "current"
SUITE_EN_DIR = ROOT / "site" / "suite-docs"
SUITE_DE_DIR = ROOT / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs-suite" / "current"
SCAN_DIRS = [EN_DIR, DE_DIR, SUITE_EN_DIR, SUITE_DE_DIR]

# Regex patterns
MdLinkPattern = re.compile(r"\[(.*)\]\((.*)(#.*)?\)")  # [text](path#anchor)
MdAnchorPattern = re.compile(r"^#[^#].*$")


def extract_links(content: str) -> list[tuple[str, str | None]]:
    """Extract internal links and anchor links from markdown content."""
    links = []
    for match in MdLinkPattern.finditer(content):
        base_path = match.group(2)
        anchor = match.group(3)  # e.g., '#accessibility'
        links.append((base_path.strip(), anchor))
    return links


def read_md_file(file_path: Path) -> str:
    """Read the content of a markdown file."""
    return file_path.read_text(encoding="utf-8")


def resolve_relative_path(file_dir: Path, relative_path: str) -> Path | None:
    """Resolve a relative path to an absolute path within the document directory."""
    # Handle older-style '..' paths (assume relative to the document not root)
    abs_path = (file_dir.parent / relative_path).absolute()
    if abs_path.exists():
        return abs_path
    # If the path starts with '../', keep traversing up until root
    if relative_path.startswith("../"):
        for _i in range(relative_path.count("/")):
            tmp_path = file_dir.parent.parent
            if tmp_path == ROOT:
                break
            abs_path = (tmp_path / relative_path[len("../") :]).absolute()
            if abs_path.exists():
                return abs_path
    return None


def is_valid_anchor(content: str, anchor: str | None) -> bool:
    """Check if an anchor flag exists in the document content."""
    if not anchor or not anchor.lstrip("#"):
        return True  # No anchor or invalid
    return any(MdAnchorPattern.search(line) for line in content.splitlines())


def check_links_in_file(
    file_path: Path, dir_path: Path, errors: list[str], worsenings: list[str]
) -> None:
    """Check all links in a markdown file."""
    content = read_md_file(file_path)
    links = extract_links(content)

    for base, anchor in links:
        if not base.endswith(".md") and not base.endswith(".html"):
            worsenings.append(
                f"Skipping unknown file suffix '{base}' in {file_path.relative_to(dir_path)}"
            )
            continue

        abs_path = resolve_relative_path(file_path, base)

        # Resolve to the same directory if navigating relative links within docs
        if not abs_path:
            abs_path = file_path.parent / base

        if not abs_path.exists():
            errors.append(f"Missing target: {file_path.name} references {abs_path}")
            continue

        # Check for anchor
        if abs_path.suffix == ".md":
            target_content = read_md_file(abs_path)
            if not is_valid_anchor(target_content, anchor):
                errors.append(
                    f"Missing anchor {anchor!r} in {abs_path.name} (ref: {file_path.name})"
                )


def check_directory(dir_path, errors, worsenings):
    """
    Check all markdown files for broken links in a directory.
    Prints summary and returns potential broken links.
    """
    for file_path in dir_path.glob("**/*.md"):
        check_links_in_file(file_path, dir_path, errors, worsenings)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()

    errors: list[str] = []
    worsenings: list[str] = []

    for d in SCAN_DIRS:
        if not d.is_dir():
            print(f"!! skipping missing dir {d}", file=sys.stderr)
            continue
        print(f"Scanning {d.relative_to(ROOT)} for broken links...")
        check_directory(d, errors, worsenings)

    if errors:
        print("\nFailed link validation:", file=sys.stderr)
        for item in errors:
            print(f"ERROR: {item}", file=sys.stderr)
        for item in worsenings:
            print(f"WARN : {item}", file=sys.stderr)
        return 1

    print(
        f"✔ All links ({len(errors)} errors, {len(worsenings)} warnings) "
        f"valid in {len(SCAN_DIRS)} doc directories"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
