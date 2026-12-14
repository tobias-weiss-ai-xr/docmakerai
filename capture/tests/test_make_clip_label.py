"""Caption escaping in ``run_single_screenshot.make_clip``.

Regression: a label containing an apostrophe (``term 'Product' entered``) made
ffmpeg's filtergraph parser end the ``text='...'`` string early, so the next
``,`` in the caption was read as a filter separator and the clip failed with
"Error parsing a filter description" (global-search re-capture, 2026-12-14).
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from capture.run_single_screenshot import make_clip

pytestmark = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")


def _synthetic_webm(path: Path) -> Path:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            "testsrc=duration=3:size=320x240:rate=10",
            "-c:v",
            "libvpx",
            "-b:v",
            "200k",
            str(path),
        ],
        check=True,
    )
    return path


def _write_sidecar(mp4_path: Path, label: str) -> None:
    sidecar = mp4_path.parent / f"{mp4_path.stem}_metadata.json"
    sidecar.write_text(
        json.dumps({"box": {"x": 10, "y": 40, "width": 200, "height": 60}, "label": label}),
        encoding="utf-8",
    )


@pytest.mark.parametrize(
    "label",
    [
        "Global search: term 'Product' entered, list filtered to 3 messages",
        "Three-dot menu (\u2326) next to the folder; then: Rename",
        "Plain label",
    ],
)
def test_make_clip_renders_any_label_verbatim(tmp_path: Path, label: str) -> None:
    webm = _synthetic_webm(tmp_path / "rec.webm")
    mp4 = tmp_path / "clip.mp4"
    _write_sidecar(mp4, label)

    out = make_clip(webm, mp4, t0=0.0, start=0.5, end=2.0)

    assert out == mp4
    assert mp4.stat().st_size > 1000


def test_escape_ffmpeg_text_keeps_level2_escaping_for_plain_paths() -> None:
    # The helper is still used for the *path* handed to textfile=, which must
    # survive the filtergraph level: backslashes, colons and quotes.
    from capture.run_single_screenshot import _escape_ffmpeg_text

    assert _escape_ffmpeg_text("/tmp/a'b:c.mp4") == "/tmp/a'\\''b\\:c.mp4"
