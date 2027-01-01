#!/usr/bin/env python3
"""Validate WebVTT caption wiring for clip embeds.

Every <VideoFallback srcMp4="..."> on a published page must carry a caption
track.  This checker verifies, for the given pages (or every published tree
with --all):

  * ``captions="/docmakerai/clips/<clip>.vtt"`` is set and resolves to an
    existing file under ``site/static/clips/``;
  * the file suffix matches the page locale: German pages
    (``site/i18n/de/...``) use ``<clip>-de.vtt`` and ``captionsLang="de"`` plus
    ``captionsLabel="Deutsche Untertitel"``; all other pages use ``<clip>.vtt``
    and ``captionsLang="en"``;
  * the referenced ``.vtt`` is structurally valid WebVTT: ``WEBVTT`` header,
    at least two cues, ascending non-overlapping ``HH:MM:SS.mmm --> HH:MM:SS.mmm``
    timings, non-empty cue text, at most two text lines per cue with lines of
    at most 90 characters, and a last cue that ends no later than the clip
    duration plus one second;
  * a German caption file does not simply repeat the English one.

Usage::

    python3 scripts/check_vtt_captions.py site/versioned_docs/version-6/sogo-mail-read.md
    python3 scripts/check_vtt_captions.py --all
    python3 scripts/check_vtt_captions.py --duration site/static/clips/logout.mp4

Exit code 0 means clean; otherwise the violations are listed and the exit code
is 1.
"""

from __future__ import annotations

import argparse
import re
import struct
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CLIPS_DIR = REPO / "site" / "static" / "clips"

# Trees that are actually published and therefore must be fully captioned.
PUBLISHED_TREES = [
    REPO / "site" / "versioned_docs",
    REPO / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs",
    REPO / "site" / "suite-docs",
    REPO / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs-suite",
    REPO / "site" / "hessenbox-docs",
    REPO / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs-hessenbox",
]

_VIDEO_TAG = re.compile(r"<VideoFallback\b(.*?)/>", re.S)


def _attr(name: str) -> re.Pattern[str]:
    return re.compile(rf'\b{name}\s*=\s*"([^"]*)"')


_TS = re.compile(r"^(?:(\d{2,}):)?(\d{2}):(\d{2})\.(\d{3})$")
_MAX_LINE = 90
_MAX_LINES = 2
_GERMAN = re.compile(
    r"\b(der|die|das|und|Sie|mit|wird|nicht|ist|den|dem|ein|eine|für|auf|zum|zur|sich|dann|klicken)\b"
)


def mp4_duration_s(path: Path) -> float | None:
    """Duration of an MP4/QuickTime file from its ``mvhd`` box (no ffprobe)."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    idx = data.find(b"mvhd")
    if idx < 0 or idx + 8 > len(data):
        return None
    version = data[idx + 4]
    body = idx + 8  # first byte of the mvhd body
    if version == 1:
        if body + 28 > len(data):
            return None
        timescale = struct.unpack(">I", data[body + 16 : body + 20])[0]
        duration = struct.unpack(">Q", data[body + 20 : body + 28])[0]
    elif version == 0:
        if body + 16 > len(data):
            return None
        timescale = struct.unpack(">I", data[body + 8 : body + 12])[0]
        duration = struct.unpack(">I", data[body + 12 : body + 16])[0]
    else:
        return None
    if not timescale:
        return None
    return duration / timescale


def parse_ts(text: str) -> float | None:
    m = _TS.match(text.strip())
    if not m:
        return None
    hours = int(m.group(1) or 0)
    minutes, seconds, millis = int(m.group(2)), int(m.group(3)), int(m.group(4))
    if minutes > 59 or seconds > 59:
        return None
    return hours * 3600 + minutes * 60 + seconds + millis / 1000.0


def validate_vtt(path: Path, clip: Path | None, german: bool) -> list[str]:
    """Return a list of violation strings for one .vtt file."""
    problems: list[str] = []
    try:
        raw = path.read_text(encoding="utf-8-sig")
    except OSError as exc:  # pragma: no cover - filesystem race
        return [f"{path.name}: unreadable ({exc})"]
    if not raw.strip():
        return [f"{path.name}: file is empty"]
    normalized = raw.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalized.split("\n")
    if lines[0].strip() != "WEBVTT":
        problems.append(f"{path.name}: first line must be 'WEBVTT', found {lines[0]!r}")

    cues: list[tuple[float, float, list[str]]] = []
    block: list[str] = []

    def flush(block_lines: list[str]) -> None:
        if not block_lines:
            return
        if block_lines[0].strip().startswith(("NOTE", "STYLE", "REGION")):
            return
        timing_idx = next((i for i, ln in enumerate(block_lines) if "-->" in ln), None)
        if timing_idx is None:
            return
        timing = block_lines[timing_idx]
        parts = timing.split("-->")
        if len(parts) != 2:
            problems.append(f"{path.name}: malformed timing line {timing!r}")
            return
        start = parse_ts(parts[0].split()[0] if parts[0].split() else "")
        # trailing cue settings (align:start ...) are allowed
        end_token = parts[1].split()[0] if parts[1].split() else ""
        end = parse_ts(end_token)
        if start is None or end is None:
            problems.append(f"{path.name}: malformed timing line {timing!r}")
            return
        text = [ln for ln in block_lines[timing_idx + 1 :] if ln.strip()]
        cues.append((start, end, text))

    for line in lines[1:]:
        if line.strip() == "":
            flush(block)
            block = []
        else:
            block.append(line.rstrip())
    flush(block)

    if len(cues) < 2:
        problems.append(f"{path.name}: needs at least 2 cues, found {len(cues)}")

    prev_end = -1.0
    for start, end, text in cues:
        if end <= start:
            problems.append(f"{path.name}: cue ends before it starts ({start:.3f} -> {end:.3f})")
        if start < prev_end:
            problems.append(
                f"{path.name}: cues overlap or are out of order at "
                f"{start:.3f}s (previous ended {prev_end:.3f}s)"
            )
        prev_end = max(prev_end, end)
        if not text:
            problems.append(f"{path.name}: cue at {start:.3f}s has no text")
            continue
        if len(text) > _MAX_LINES:
            problems.append(
                f"{path.name}: cue at {start:.3f}s has {len(text)} text lines (max {_MAX_LINES})"
            )
        for tline in text:
            if len(tline) > _MAX_LINE:
                problems.append(
                    f"{path.name}: cue text line at {start:.3f}s is {len(tline)} chars "
                    f"(max {_MAX_LINE})"
                )

    if cues and clip is not None:
        duration = mp4_duration_s(clip)
        if duration is None:
            problems.append(f"{clip.name}: cannot determine clip duration")
        else:
            last_end = max(end for _, end, _ in cues)
            if last_end > duration + 1.0:
                problems.append(
                    f"{path.name}: last cue ends at {last_end:.3f}s but {clip.name} is "
                    f"only {duration:.3f}s"
                )

    if german and cues:
        joined = " ".join(t for _, _, text in cues for t in text)
        if not _GERMAN.search(joined):
            problems.append(f"{path.name}: German caption file has no German wording")

    return problems


def page_locale(page: Path) -> str:
    rel = page.as_posix()
    return "de" if "/i18n/de/" in rel or rel.startswith("site/i18n/de/") else "en"


def check_page(page: Path) -> list[str]:
    problems: list[str] = []
    if not page.exists():
        return [f"{page}: missing page"]
    text = page.read_text(encoding="utf-8")
    locale = page_locale(page)
    tags = list(_VIDEO_TAG.finditer(text))
    for tag in tags:
        body = tag.group(1)
        src = _attr("srcMp4").search(body)
        if not src:
            problems.append(f"{page}: <VideoFallback> without srcMp4")
            continue
        clip_name = Path(src.group(1)).name
        clip = CLIPS_DIR / clip_name
        # a clip that is itself a German variant (<name>-de.mp4) keeps its own
        # stem; every other clip gets the locale suffix on the caption file.
        base_stem = Path(clip_name).stem
        if base_stem.endswith("-de"):
            base_stem = base_stem[: -len("-de")]
        expected_name = f"{base_stem}{'-de' if locale == 'de' else ''}.vtt"
        captions = _attr("captions").search(body)
        if not captions:
            problems.append(
                f"{page}: {clip_name} has no captions= attribute (expected "
                f'captions="/docmakerai/clips/{expected_name}")'
            )
            continue
        cap_url = captions.group(1)
        cap_path = CLIPS_DIR / Path(cap_url).name
        if Path(cap_url).name != expected_name or not cap_url.startswith("/docmakerai/clips/"):
            problems.append(
                f"{page}: captions URL {cap_url!r} must be '/docmakerai/clips/{expected_name}'"
            )
        lang = _attr("captionsLang").search(body)
        if locale == "de":
            if not lang or lang.group(1) != "de":
                problems.append(f'{page}: {clip_name} needs captionsLang="de"')
        elif lang and lang.group(1) != "en":
            problems.append(
                f'{page}: {clip_name} has captionsLang="{lang.group(1)}" on an English page'
            )
        if locale == "de":
            label = _attr("captionsLabel").search(body)
            if not label or label.group(1) != "Deutsche Untertitel":
                problems.append(f'{page}: {clip_name} needs captionsLabel="Deutsche Untertitel"')
        if not cap_path.exists():
            problems.append(
                f"{page}: caption file {cap_path.name} is missing in site/static/clips/"
            )
            continue
        if not clip.exists():
            problems.append(f"{page}: clip {clip_name} is missing in site/static/clips/")
            continue
        problems.extend(validate_vtt(cap_path, clip, german=locale == "de"))
        # German caption file must not simply repeat the English one.
        if locale == "de":
            en_path = CLIPS_DIR / f"{base_stem}.vtt"
            if (
                en_path.exists()
                and en_path.read_text(encoding="utf-8").strip()
                == cap_path.read_text(encoding="utf-8").strip()
            ):
                problems.append(f"{cap_path.name}: identical to the English caption file")
    return problems


def published_pages() -> list[Path]:
    pages: list[Path] = []
    for tree in PUBLISHED_TREES:
        if not tree.exists():
            continue
        for page in sorted(tree.rglob("*.md")):
            if "node_modules" in page.parts:
                continue
            if "<VideoFallback" in page.read_text(encoding="utf-8"):
                pages.append(page)
    return pages


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("pages", nargs="*", help="Markdown pages to check")
    parser.add_argument("--all", action="store_true", help="check every published tree")
    parser.add_argument(
        "--duration", metavar="MP4", help="print the clip duration in seconds and exit"
    )
    args = parser.parse_args(argv)

    if args.duration:
        clip = Path(args.duration)
        if not clip.is_absolute():
            clip = (REPO / clip) if (REPO / clip).exists() else clip
        duration = mp4_duration_s(clip)
        if duration is None:
            print(f"cannot determine duration of {clip}", file=sys.stderr)
            return 1
        print(f"{duration:.3f}")
        return 0

    pages: list[Path] = []
    for item in args.pages:
        page = Path(item)
        if not page.is_absolute():
            page = REPO / page
        pages.append(page)
    if args.all:
        pages = published_pages()
    if not pages:
        parser.print_usage(sys.stderr)
        print("no pages given (use --all or pass page paths)", file=sys.stderr)
        return 2

    violations: list[str] = []
    for page in pages:
        violations.extend(check_page(page))

    if violations:
        print(f"✗ {len(violations)} caption violation(s):")
        for v in violations:
            print("  - " + v)
        return 1
    print(f"✓ {len(pages)} file(s): every clip embed has a valid caption track")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except BrokenPipeError:  # e.g. `--all | head`
        try:
            sys.stdout.close()
        finally:
            raise SystemExit(0)
