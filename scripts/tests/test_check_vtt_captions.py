"""Regression tests for scripts/check_vtt_captions.py.

The caption gate keeps the WebVTT tracks embedded by <VideoFallback> honest:
structural validity, a cue count above one, non-overlapping timings, readable
line lengths, locale-correct file names and German-only wording in ``-de.vtt``.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]
_SPEC = importlib.util.spec_from_file_location(
    "check_vtt_captions", _ROOT / "scripts" / "check_vtt_captions.py"
)
assert _SPEC and _SPEC.loader
vttcheck = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(vttcheck)


GOOD_EN = """WEBVTT

00:00:00.000 --> 00:00:02.000
Open the calendar module.

00:00:02.000 --> 00:00:04.000
Select a calendar and open the three-dot menu.
"""

GOOD_DE = """WEBVTT

00:00:00.000 --> 00:00:02.000
Öffnen Sie das Kalendermodul.

00:00:02.000 --> 00:00:04.000
Wählen Sie einen Kalender und öffnen Sie das Drei-Punkt-Menü.
"""


def _write_vtt(path: Path, text: str) -> Path:
    path.write_text(text, encoding="utf-8")
    return path


def test_valid_english_and_german_tracks_pass(tmp_path):
    clip = tmp_path / "clip.mp4"
    clip.write_bytes(b"")  # duration unknown -> the timing check is skipped
    en = _write_vtt(tmp_path / "clip.vtt", GOOD_EN)
    de = _write_vtt(tmp_path / "clip-de.vtt", GOOD_DE)
    assert vttcheck.validate_vtt(en, None, german=False) == []
    assert vttcheck.validate_vtt(de, None, german=True) == []


def test_rejects_missing_header(tmp_path):
    bad = _write_vtt(tmp_path / "x.vtt", "00:00:00.000 --> 00:00:01.000\nhi\n")
    problems = vttcheck.validate_vtt(bad, None, german=False)
    assert any("WEBVTT" in p for p in problems)


def test_rejects_overlapping_and_short_tracks(tmp_path):
    overlapping = _write_vtt(
        tmp_path / "x.vtt",
        "WEBVTT\n\n00:00:00.000 --> 00:00:03.000\nfirst\n\n"
        "00:00:02.000 --> 00:00:04.000\nsecond\n",
    )
    problems = vttcheck.validate_vtt(overlapping, None, german=False)
    assert any("overlap" in p for p in problems)

    single = _write_vtt(tmp_path / "y.vtt", "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nonly\n")
    assert any("at least 2 cues" in p for p in vttcheck.validate_vtt(single, None, german=False))


def test_rejects_overlong_line(tmp_path):
    long_line = "a" * 95
    bad = _write_vtt(
        tmp_path / "x.vtt",
        f"WEBVTT\n\n00:00:00.000 --> 00:00:02.000\n{long_line}\n\n"
        "00:00:02.000 --> 00:00:04.000\nshort\n",
    )
    problems = vttcheck.validate_vtt(bad, None, german=False)
    assert any("chars (max 90)" in p for p in problems)


def test_german_track_must_be_german(tmp_path):
    bad = _write_vtt(tmp_path / "x-de.vtt", GOOD_EN)
    problems = vttcheck.validate_vtt(bad, None, german=True)
    assert any("no German wording" in p for p in problems)


def test_cue_ending_after_clip_duration_is_rejected(tmp_path, monkeypatch):
    clip = tmp_path / "clip.mp4"
    clip.write_bytes(b"")
    monkeypatch.setattr(vttcheck, "mp4_duration_s", lambda p: 2.0)
    late = _write_vtt(
        tmp_path / "x.vtt",
        "WEBVTT\n\n00:00:00.000 --> 00:00:02.000\nfirst\n\n"
        "00:00:02.000 --> 00:00:09.000\nsecond\n",
    )
    problems = vttcheck.validate_vtt(late, clip, german=False)
    assert any("last cue ends" in p for p in problems)


def test_page_requires_captions_attribute(tmp_path, monkeypatch):
    monkeypatch.setattr(vttcheck, "CLIPS_DIR", tmp_path)
    (tmp_path / "clip.mp4").write_bytes(b"")
    page = tmp_path / "sogo-mail-read.md"
    page.write_text('<VideoFallback\n  srcMp4="/docmakerai/clips/clip.mp4"\n/>\n', encoding="utf-8")

    problems = vttcheck.check_page(page)
    assert problems and "has no captions= attribute" in problems[0]
    assert 'captions="/docmakerai/clips/clip.vtt"' in problems[0]


@pytest.mark.parametrize(
    "locale_path, expected",
    [
        ("site/versioned_docs/version-6/sogo-mail-read.md", "en"),
        ("site/i18n/de/docusaurus-plugin-content-docs/version-6/sogo-mail-read.md", "de"),
        ("site/suite-docs/usage/ai-chat.md", "en"),
        ("site/i18n/de/docusaurus-plugin-content-docs-suite/current/usage/ai-chat.md", "de"),
    ],
)
def test_page_locale_detection(locale_path, expected):
    assert vttcheck.page_locale(Path(locale_path)) == expected


def test_german_page_needs_de_suffix_lang_and_label(tmp_path, monkeypatch):
    clips = tmp_path / "clips"
    clips.mkdir()
    monkeypatch.setattr(vttcheck, "CLIPS_DIR", clips)
    (clips / "clip.mp4").write_bytes(b"")
    _write_vtt(clips / "clip.vtt", GOOD_EN)
    _write_vtt(clips / "clip-de.vtt", GOOD_DE)

    de_page = tmp_path / "site" / "i18n" / "de" / "docusaurus-plugin-content-docs" / "v6" / "p.md"
    de_page.parent.mkdir(parents=True)
    de_page.write_text(
        '<VideoFallback\n  srcMp4="/docmakerai/clips/clip.mp4"\n'
        '  captions="/docmakerai/clips/clip.vtt"\n/>\n',
        encoding="utf-8",
    )
    problems = "\n".join(vttcheck.check_page(de_page))
    assert "must be '/docmakerai/clips/clip-de.vtt'" in problems
    assert 'captionsLang="de"' in problems
    assert 'captionsLabel="Deutsche Untertitel"' in problems


def test_wired_english_and_german_pages_pass(tmp_path, monkeypatch):
    clips = tmp_path / "clips"
    clips.mkdir()
    monkeypatch.setattr(vttcheck, "CLIPS_DIR", clips)
    monkeypatch.setattr(vttcheck, "mp4_duration_s", lambda p: 5.0)
    (clips / "clip.mp4").write_bytes(b"")
    _write_vtt(clips / "clip.vtt", GOOD_EN)
    _write_vtt(clips / "clip-de.vtt", GOOD_DE)

    en_page = tmp_path / "site" / "versioned_docs" / "version-6" / "p.md"
    en_page.parent.mkdir(parents=True)
    en_page.write_text(
        '<VideoFallback\n  srcMp4="/docmakerai/clips/clip.mp4"\n'
        '  captions="/docmakerai/clips/clip.vtt"\n  captionsLang="en"\n/>\n',
        encoding="utf-8",
    )
    de_page = tmp_path / "site" / "i18n" / "de" / "docs" / "p.md"
    de_page.parent.mkdir(parents=True)
    de_page.write_text(
        '<VideoFallback\n  srcMp4="/docmakerai/clips/clip.mp4"\n'
        '  captions="/docmakerai/clips/clip-de.vtt"\n  captionsLang="de"\n'
        '  captionsLabel="Deutsche Untertitel"\n/>\n',
        encoding="utf-8",
    )
    assert vttcheck.check_page(en_page) == []
    assert vttcheck.check_page(de_page) == []
