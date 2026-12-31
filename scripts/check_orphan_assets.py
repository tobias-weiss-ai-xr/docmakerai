#!/usr/bin/env python3
"""Offline orphaned-asset scanner for the docs site trees.

The unpublished current docs tree (site/docs) shipped 41 unreferenced
captures (34 mp4 + 7 png) that no markdown, no src/ component and no e2e
spec used — dead weight in every build and deploy. This script keeps that
from regrowing: it collects the asset references of one or more doc/static
trees plus the site's ``src/`` components and fails when a file in a tree's
``assets/`` directory is referenced by none of them.

    scripts/check_orphan_assets.py site/docs site/versioned_docs site/static

Semantics:
- Reference sources are every ``*.md`` under each given directory plus the
  sibling ``src/`` tree (extra sources can be added with ``--src``).
- A markdown token counts as a *reference* when it is actually used, i.e.
  it carries a directory part (``./assets/x.png``, ``/clips/x.mp4``) or it
  sits in an explicit usage position (markdown/image link ``](``, HTML/JSX
  attribute ``src="``, CSS ``url(``). Bare backticked filenames in prose
  inventory tables (``sogo-gaps.md``) are *not* usages, so they cannot keep
  a capture file alive.
- References from ``src/`` code count globally (a component may embed any
  tree's assets); markdown references count for the tree they live in, so a
  versioned-docs capture never masks an orphan in the current docs tree.
- Only the given trees' own ``<dir>/assets`` directories are scanned for
  orphans (versioned copies are owned by their own tasks).
- With ``--missing`` the scanner additionally reports referenced assets
  that do not resolve to a file on disk.

Exit status: 0 clean, 1 orphans/missing found, 2 usage error.
Stdlib only — no runtime dependencies.
"""

import argparse
import re
import sys
from pathlib import Path

#: File extensions treated as assets (matches what the docs trees ship).
ASSET_TOKEN_RE = re.compile(
    r"[A-Za-z0-9_./@~-]+\.(?:png|jpe?g|webp|gif|svg|avif|ico|mp4|webm|mov|avi)"
)
#: Text immediately before a token that puts it in an explicit usage
#: position even without a directory part (``](x.png)``, ``src="x.png"``,
#: ``url(x.png)``).
_USAGE_BEFORE = ("(", '="', "='", "url(")
_CODE_EXTS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".css", ".scss", ".md"}
_MAX_SOURCE_BYTES = 2_000_000  # skip generated bundles/binary blobs


def _is_usage_token(token: str, before: str) -> bool:
    """A token is a real usage when it has a dir part or a usage position."""
    if "/" in token:
        return True
    return before.endswith(_USAGE_BEFORE)


def _iter_source_files(root: Path):
    for path in sorted(root.rglob("*")):
        if (
            path.is_file()
            and not path.name.startswith(".")
            and path.stat().st_size <= _MAX_SOURCE_BYTES
        ):
            yield path


def collect_references(
    doc_roots: list[Path], src_roots: list[Path]
) -> tuple[dict[Path, set[str]], set[str]]:
    """Map each doc root to the asset basenames its markdown references,
    plus the global set of basenames referenced from ``src/`` code."""
    per_root: dict[Path, set[str]] = {}
    for root in doc_roots:
        names: set[str] = set()
        for md in _iter_source_files(root):
            if md.suffix != ".md":
                continue
            text = md.read_text(encoding="utf-8", errors="replace")
            for m in ASSET_TOKEN_RE.finditer(text):
                if _is_usage_token(m.group(0), text[max(0, m.start() - 4) : m.start()]):
                    names.add(m.group(0).rsplit("/", 1)[-1].lower())
        per_root[root] = names

    src_names: set[str] = set()
    for src in src_roots:
        for path in _iter_source_files(src):
            if path.suffix not in _CODE_EXTS:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for m in ASSET_TOKEN_RE.finditer(text):
                # Code usages (require/import/attribute) are always explicit.
                src_names.add(m.group(0).rsplit("/", 1)[-1].lower())
    return per_root, src_names


def scan_missing(doc_roots: list[Path]) -> list[str]:
    """Referenced-but-not-on-disk assets (relative references only)."""
    missing: list[str] = []
    for root in doc_roots:
        for md in _iter_source_files(root):
            if md.suffix != ".md":
                continue
            text = md.read_text(encoding="utf-8", errors="replace")
            for m in ASSET_TOKEN_RE.finditer(text):
                token = m.group(0)
                if token.startswith(("/", "@")) or "://" in token:
                    continue  # absolute URL / alias — cannot resolve offline
                if not _is_usage_token(token, text[max(0, m.start() - 4) : m.start()]):
                    continue
                if not (md.parent / token).exists():
                    line = text.count("\n", 0, m.start()) + 1
                    missing.append(f"{md.relative_to(root.parent)}:{line} -> {token}")
    return sorted(set(missing))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dirs", nargs="+", help="doc/static trees to check (site/docs ...)")
    parser.add_argument(
        "--src",
        action="append",
        default=[],
        help="extra source tree whose asset references count (repeatable; "
        "each given tree's sibling src/ is always included)",
    )
    parser.add_argument(
        "--missing",
        action="store_true",
        help="also report referenced assets that do not exist on disk",
    )
    args = parser.parse_args(argv)

    roots: list[Path] = []
    for raw in args.dirs:
        path = Path(raw)
        if not path.is_dir():
            print(f"error: '{raw}' is not a directory", file=sys.stderr)
            return 2
        roots.append(path)

    src_roots: dict[Path, None] = {}
    for raw in args.src:
        src = Path(raw)
        if not src.is_dir():
            print(f"error: --src '{raw}' is not a directory", file=sys.stderr)
            return 2
        src_roots[src] = None
    for root in roots:
        sibling_src = root.parent / "src"
        if sibling_src.is_dir():
            src_roots[sibling_src] = None

    per_root, src_names = collect_references(roots, list(src_roots))

    problems: list[str] = []
    asset_files = 0
    for root in roots:
        assets = root / "assets"
        if not assets.is_dir():
            continue
        referenced = per_root[root] | src_names
        orphans = [
            p.relative_to(root).as_posix()
            for p in sorted(assets.rglob("*"))
            if p.is_file() and p.name.lower() not in referenced
        ]
        asset_files += len(list(assets.rglob("*")))
        if orphans:
            problems.append(
                f"orphaned assets in {assets.as_posix()} ({len(orphans)}):\n  "
                + "\n  ".join(orphans)
            )

    if args.missing:
        missing = scan_missing(roots)
        if missing:
            problems.append(
                f"referenced assets missing on disk ({len(missing)}):\n  " + "\n  ".join(missing)
            )

    if problems:
        print(f"✗ {len(problems)} problem(s):")
        for problem in problems:
            print(f"\n{problem}")
        return 1
    print(f"✔ no orphaned assets ({asset_files} asset files, all referenced)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
