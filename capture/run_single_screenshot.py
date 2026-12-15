"""Run a single screenshot workflow in isolation (separate process).

With video recording enabled (default), also trims the recorded webm to
the workflow's action window (navigate → screenshot) and encodes a small
H.264 clip next to the screenshot. Context close is safe on Playwright
1.62.0; the old 1.58.2 EPIPE crash is why this subprocess isolation
exists and why it stays."""

import asyncio
import contextlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from capture.run_screenshot_captures import SCREENSHOT_DIR, chromium_args


def _escape_ffmpeg_text(text: str) -> str:
    """Escape a value for use *inside* single quotes in an ffmpeg filtergraph.

    Inside ``'...'`` the filtergraph parser treats a backslash as literal, so
    ``\'`` does NOT protect a quote — the string ends at the next ``'`` and
    whatever follows (a ``,`` in the caption) is parsed as the next filter.
    The only way to embed a quote is to close, escape it outside the quotes
    and reopen: ``'\''``.
    """
    return (
        str(text)
        .replace("\\", "\\\\")
        .replace("'", "'\\''")
        .replace(":", "\\:")
        .replace("%", "\\%")
    )


def make_clip(video_path: Path, mp4_path: Path, t0, start, end) -> Path | None:
    """Trim webm to the action window and encode an annotated h264 mp4.

    When a ``<stem>_metadata.json`` sidecar exists next to the output, its
    ``box`` (viewport coordinates) is burned into every frame as a red
    rectangle and its ``label`` as a short red caption — so the relevant
    step stays visible even in a short clip.
    """
    if not video_path.exists() or t0 is None or start is None or end is None:
        return None
    ss = max(0.0, start - t0 - 1.0)
    to = end - t0 + 2.0
    if to - ss < 2.0:
        return None

    # Optional red-box / label overlay from the capture metadata sidecar.
    vf_parts: list[str] = []
    meta_path = mp4_path.parent / f"{mp4_path.stem}_metadata.json"
    try:
        import json

        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except Exception:
        meta = {}
    box = meta.get("box")
    label = meta.get("label")
    if isinstance(box, dict) and all(k in box for k in ("x", "y", "width", "height")):
        x = int(box["x"])
        y = int(box["y"])
        w = int(box["width"])
        h = int(box["height"])
        if w > 0 and h > 0:
            vf_parts.append(f"drawbox=x={x}:y={y}:w={w}:h={h}:color=red:t=4")
            if label:
                ty = max(0, y - 22)
                # The caption goes through a textfile=, never text=: a label is
                # free-form prose (apostrophes, commas, colons) and ffmpeg's
                # drawtext needs TWO escaping levels for text= — one wrong
                # quote and the rest of the caption is parsed as filters.
                label_path = mp4_path.parent / f"{mp4_path.stem}_label.txt"
                label_path.write_text(str(label), encoding="utf-8")
                vf_parts.append(
                    "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
                    "textfile='"
                    + _escape_ffmpeg_text(label_path)
                    + f"':x={x}:y={ty}:fontcolor=red:fontsize=18:"
                    "box=1:boxcolor=white@0.75:boxborderw=4"
                )
    vf = ",".join(vf_parts) if vf_parts else None

    cmd = [
        "ffmpeg",
        "-y",
        "-ss",
        f"{ss:.2f}",
        "-to",
        f"{to:.2f}",
        "-i",
        str(video_path),
    ]
    if vf:
        cmd += ["-vf", vf]
    cmd += [
        "-c:v",
        "libx264",
        "-crf",
        "30",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        "-an",
        str(mp4_path),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    return mp4_path if mp4_path.exists() and mp4_path.stat().st_size > 1000 else None


async def run_one(module_path: str, fn_name: str):
    import importlib.util

    spec = importlib.util.spec_from_file_location("capture_mod", module_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fn = getattr(mod, fn_name)

    from playwright.async_api import async_playwright

    record = os.environ.get("SOGO_RECORD_VIDEO", "1") == "1"
    no_video = getattr(mod, "NO_VIDEO_WORKFLOWS", ())
    if fn_name in no_video:
        record = False
    video_dir = SCREENSHOT_DIR / f"{fn_name}_vid" if record else None

    p = await async_playwright().start()
    browser = await p.chromium.launch(headless=True, args=chromium_args())
    # Use mod's own setup so VIDEO_* markers share one module instance
    # (importing from the package would create a second, marker-less copy).
    # Login-page workflows need a context WITHOUT a session (matched by stem,
    # like the clip/PNG file names).
    stem0 = fn_name[len("record_") :].replace("_", "-")
    setup = (
        mod.setup_anonymous_context
        if stem0 in getattr(mod, "ANON_WORKFLOWS", ())
        else mod.setup_authenticated_context
    )
    ctx = await setup(browser, video_dir)
    try:
        result = await fn(ctx)
        if result:
            print(json.dumps({"ok": True, "path": str(result)}))
        else:
            print(json.dumps({"ok": False, "error": "no result"}))
    except Exception as e:
        # A failed workflow must not leave a screenshot behind: main() treats
        # an existing PNG as success, so a half-captured shot of the wrong
        # state would silently "succeed".
        stem = fn_name[len("record_") :].replace("_", "-")
        for suffix in (".png", "_raw.png", "_metadata.json"):
            with contextlib.suppress(OSError):
                (SCREENSHOT_DIR / f"{stem}{suffix}").unlink()
        print(json.dumps({"ok": False, "error": str(e)}))

    # Finalize the video, then trim to the action window.
    await ctx.close()
    await browser.close()
    if record and mod.VIDEO_PAGE_PATH:
        stem = fn_name[len("record_") :].replace("_", "-")
        clip = make_clip(
            Path(mod.VIDEO_PAGE_PATH),
            SCREENSHOT_DIR / f"{stem}.mp4",
            mod.VIDEO_PAGE_T0,
            mod.VIDEO_START,
            mod.VIDEO_END,
        )
        if clip:
            print(json.dumps({"ok": True, "clip": str(clip)}))
    sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    asyncio.run(run_one(sys.argv[1], sys.argv[2]))
