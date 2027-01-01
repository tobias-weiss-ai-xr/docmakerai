#!/usr/bin/env bash
# check-all.sh — unified pre-push gate script (--fast / --full / --e2e)
#
# Runs every quality check the project's CI pipeline would run, all from one
# command. Intended to be executed before pushing (locally, in a pre-push
# hook, or as a CI job) so that a push never lands broken code.
#
# Usage:
#   scripts/check-all.sh [mode]
#
# Modes:
#   --fast   Quick gate: shell + Python syntax, ruff lint, unit tests.
#            This is the default when no mode is given.
#   --full   Fast plus: ruff format check, TypeScript typecheck and the
#            dual-locale Docusaurus build.
#   --e2e    Full plus: Playwright end-to-end test suite.
#   -h|--help
#            Show this help and exit.
#
# Exit status: 0 when every selected check passes, 1 otherwise. A step that
# cannot run (tool not installed) prints a warning and is skipped so the gate
# stays usable on machines with only part of the toolchain installed.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

MODE="fast"

usage() {
  sed -n '2,$p' "${BASH_SOURCE[0]}" |
    awk '{ if ($0 ~ /^#/) { line = $0; sub(/^# ?/, "", line); if (line != "") print line } else exit }'
}

case "${1:-}" in
  "" | --fast) MODE="fast" ;;
  --full) MODE="full" ;;
  --e2e) MODE="e2e" ;;
  -h | --help)
    usage
    exit 0
    ;;
  *)
    echo "error: unknown mode '$1'" >&2
    echo
    usage
    exit 2
    ;;
esac

have() {
  command -v "$1" >/dev/null 2>&1
}

run_step() {
  local desc="$1"
  shift
  echo
  echo "==> $desc"
  "$@"
}

echo "DocMaker AI pre-push gate (mode: $MODE)"
echo "Repository root: $ROOT"

run_fast() {
  echo
  echo "### Fast gate: syntax + lint + unit tests"

  run_step "Shell syntax (bash -n)" \
    bash -n scripts/check-all.sh scripts/verify-dual-locale-build.sh \
    scripts/runner-health.sh scripts/seed-doc-votes.sh .githooks/pre-commit

  run_step "Python syntax (py_compile)" \
    python3 -m py_compile scripts/check_coverage_trend.py \
    scripts/translate_accessibility.py scripts/annotate_screenshots.py \
    scripts/convert_to_mp4.py scripts/fix_table_bugs.py \
    scripts/check_orphan_assets.py \
    scripts/generate_docs_from_specs.py accessibility/validate.py

  if have ruff; then
    run_step "Ruff lint (capture/, scripts/, accessibility/)" \
      ruff check capture/ scripts/ accessibility/
  else
    echo "!! ruff not found — skipping lint (pip install ruff)"
  fi

  if have pytest; then
    run_step "Python unit tests (scripts/tests, accessibility/tests)" \
      python3 -m pytest scripts/tests accessibility/tests -q
  else
    echo "!! pytest not found — skipping unit tests (pip install pytest)"
  fi

  # Hessenbox accessibility validation
  # Skip if accessibility/validate.py or target directories do not exist
  if have python3 && [ -f accessibility/validate.py ] && \
     [ -d "site/hessenbox-docs" ] && \
     [ -d "site/i18n/de/docusaurus-plugin-content-docs-hessenbox/current" ]; then
    run_step "Hessenbox accessibility validation (EN)" \
      python3 accessibility/validate.py site/hessenbox-docs
    run_step "Hessenbox accessibility validation (DE)" \
      python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs-hessenbox/current
  else
    echo "!! accessibility/validate.py or hessenbox docs targets not found — skipping (ensure accessibility validator exists and directories are built)"
  fi

  # Suite accessibility validation — the hessenbox-only gate let suite
  # accessibility regressions through (missing high-contrast notes, missing
  # Accessibility sections); cover the suite app the same way.
  if have python3 && [ -f accessibility/validate.py ] && \
     [ -d "site/suite-docs" ] && \
     [ -d "site/i18n/de/docusaurus-plugin-content-docs-suite/current" ]; then
    run_step "Suite accessibility validation (EN)" \
      python3 accessibility/validate.py site/suite-docs
    run_step "Suite accessibility validation (DE)" \
      python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs-suite/current
  else
    echo "!! accessibility/validate.py or suite docs targets not found — skipping"
  fi

  # OpenSME + Thunderbird-Archive + versioned SOGo accessibility validation —
  # the suite-only gate let opensme/tbarch/versioned accessibility regressions
  # through; cover those corpora the same way.
  if have python3 && [ -f accessibility/validate.py ] && \
     [ -d "site/docs" ] && \
     [ -d "site/opensme-docs" ] && \
     [ -d "site/tbarch-docs" ] && \
     [ -d "site/versioned_docs/version-5" ] && \
     [ -d "site/versioned_docs/version-6" ]; then
    run_step "OpenSME accessibility validation (EN)" \
      python3 accessibility/validate.py site/opensme-docs
    run_step "OpenSME accessibility validation (DE)" \
      python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs-opensme/current
    run_step "Tbarch accessibility validation (EN)" \
      python3 accessibility/validate.py site/tbarch-docs
    run_step "Tbarch accessibility validation (DE)" \
      python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs-tbarch/current
    run_step "SOGo v5 accessibility validation (EN+DE)" \
      sh -c 'python3 accessibility/validate.py site/versioned_docs/version-5 && python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs/version-5'
    run_step "SOGo v6 accessibility validation (EN+DE)" \
      sh -c 'python3 accessibility/validate.py site/versioned_docs/version-6 && python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs/version-6'
    run_step "SOGo next-version accessibility validation (EN+DE)" \
      sh -c 'python3 accessibility/validate.py site/docs && python3 accessibility/validate.py site/i18n/de/docusaurus-plugin-content-docs/current'
  else
    echo "!! accessibility/validate.py or opensme/tbarch/versioned docs targets not found — skipping"
  fi

  # EN/DE heading parity (OpenSME, Tbarch) — catch heading-count or missing-DE
  # drift between the English trees and their German mirrors.
  if have python3 && [ -f scripts/check_heading_parity.py ] && \
     [ -d "site/opensme-docs" ] && \
     [ -d "site/tbarch-docs" ]; then
    run_step "OpenSME EN/DE heading parity" \
      python3 scripts/check_heading_parity.py site/opensme-docs site/i18n/de/docusaurus-plugin-content-docs-opensme/current
    run_step "Tbarch EN/DE heading parity" \
      python3 scripts/check_heading_parity.py site/tbarch-docs site/i18n/de/docusaurus-plugin-content-docs-tbarch/current
  else
    echo "!! scripts/check_heading_parity.py or opensme/tbarch docs targets not found — skipping"
  fi

  # Hessenbox internal link checker — catch broken relative paths before publishing
  if [ -f scripts/check_hessenbox_links.py ]; then
    run_step "Hessenbox internal link validation" \
      python3 scripts/check_hessenbox_links.py
  else
    echo "!! scripts/check_hessenbox_links.py not found — skipping (ensure script exists)"
  fi

  # Hessenbox parity check tool
  if [ -f scripts/check_hessenbox_parity.py ]; then
    run_step "Hessenbox EN/DE parity validation" \
      python3 scripts/check_hessenbox_parity.py
    run_step "Suite EN/DE heading parity" \
      python3 scripts/check_heading_parity.py site/suite-docs site/i18n/de/docusaurus-plugin-content-docs-suite/current
  else
    echo "!! scripts/check_hessenbox_parity.py not found — skipping (ensure parity checker script exists)"
  fi

  # Orphaned-asset gate — the current docs tree shipped 41 unreferenced
  # captures (34 mp4 + 7 png) that inflated every build; fail when a file in a
  # tree's assets/ dir is referenced by no markdown of that tree or src/.
  if [ -f scripts/check_orphan_assets.py ]; then
    run_step "Orphaned asset scan (site/docs, site/versioned_docs, site/static)" \
      python3 scripts/check_orphan_assets.py site/docs site/versioned_docs site/static
  else
    echo "!! scripts/check_orphan_assets.py not found — skipping (ensure script exists)"
  fi

  # WebVTT caption gate — every published <VideoFallback> embed needs a valid caption track.
  if [ -f scripts/check_vtt_captions.py ]; then
    run_step "WebVTT caption tracks (published trees)"         python3 scripts/check_vtt_captions.py --all
  fi
}

run_full() {
  run_fast

  echo
  echo "### Full gate: format + typecheck + site build"

  if have ruff; then
    run_step "Ruff format check (capture/, scripts/, accessibility/)" \
      ruff format --check capture/ scripts/ accessibility/
  fi

  if have npm; then
    if [ ! -d site/node_modules ]; then
      run_step "npm install (site dependencies)" npm install --prefix site
    fi
    run_step "TypeScript typecheck" npm --prefix site run typecheck
    # One dual-locale build, exactly like the production deploy
    # (.github/workflows/deploy.yml). Building `--locale en` and then
    # `--locale de` does NOT produce a dual-locale artifact: with a single
    # --locale option Docusaurus disables baseUrl localization, so the de
    # build writes to the root baseUrl and clobbers the en pages — leaving a
    # German-only build whose sitemap advertises the German URLs as
    # hreflang="en"/x-default.
    run_step "Docusaurus build (dual-locale en + de)" \
      npm --prefix site run build
    run_step "Verify dual-locale build artifact" \
      bash scripts/verify-dual-locale-build.sh
  else
    echo "!! npm not found — skipping typecheck and site build"
  fi
}

run_e2e() {
  run_full

  echo
  echo "### E2E gate: Playwright end-to-end tests"

  if have npm; then
    run_step "Playwright e2e suite" npm --prefix site run test:e2e
  else
    echo "!! npm not found — skipping e2e tests"
  fi
}

case "$MODE" in
  fast) run_fast ;;
  full) run_full ;;
  e2e) run_e2e ;;
esac

echo
echo "✔ check-all ($MODE) passed — ready to push."
