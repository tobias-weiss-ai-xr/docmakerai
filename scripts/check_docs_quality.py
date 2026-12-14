#!/usr/bin/env python3
"""Run the docs-quality rules on an explicit list of markdown files.

``scripts/tests/test_docs_quality.py`` always checks every file under its
DOC_DIRS. Automation that touches only a few files needs the *same* rules on
*those* files without waiting for the rest of the tree to be clean — this wraps
the suite's per-file rule functions, so there is a single source of truth and
no duplicated regexes. (Asset-directory rules such as provenance are
whole-tree checks and stay in the suite.)

    scripts/check_docs_quality.py site/docs/sogo-login.md site/docs/SEO.md
    scripts/check_docs_quality.py site/docs            # every *.md below dir

Exit 0 when every rule passes for the given files, 1 otherwise.
"""

import importlib.util
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SUITE = REPO_ROOT / "scripts" / "tests" / "test_docs_quality.py"

# The per-file rules. Parametrized ones take their argument tuples straight
# from their @pytest.mark.parametrize decorator, so new cases are picked up
# automatically.
_RULES = (
    "test_no_broken_asset_links",
    "test_no_fabricated_keyboard_shortcuts",
    "test_no_punctuation_ending_headings",
    "test_no_outdated_ui_references",
    "test_no_reviewer_flagged_german_phrases",
)


def _load_suite():
    spec = importlib.util.spec_from_file_location("test_docs_quality", SUITE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _param_sets(fn):
    marks = [m for m in getattr(fn, "pytestmark", []) if m.name == "parametrize"]
    return [tuple(p) for m in marks for p in m.args[1]] or [()]


def collect(paths):
    """Key every markdown file by its repo-relative display path, like md_files."""
    files = {}
    for raw in paths:
        p = Path(raw).resolve()
        for c in sorted(p.rglob("*.md")) if p.is_dir() else [p]:
            files[str(c.relative_to(REPO_ROOT))] = c
    return files


def main(argv):
    paths = argv[1:]
    if not paths:
        print(__doc__)
        return 2
    files = collect(paths)
    if not files:
        print("no markdown files matched")
        return 2
    mod = _load_suite()
    failures = []
    for name in _RULES:
        fn = getattr(mod, name)
        for params in _param_sets(fn):
            try:
                fn(files, *params)
            except AssertionError as exc:
                failures.append(f"{name}({', '.join(map(repr, params))}): {exc}")
    if failures:
        print(f"✗ {len(files)} file(s) checked — {len(failures)} rule(s) failed:\n")
        for f in failures:
            print(f"  {f}\n")
        return 1
    print(f"✓ {len(files)} file(s) pass all {len(_RULES)} docs-quality rules")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
