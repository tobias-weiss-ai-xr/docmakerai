"""
DocMaker AI — Pillow Overlay Engine

Annotates raw screenshots with step-header overlays and UI highlight markers.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

HEADER_HEIGHT = 50
HEADER_BG = (30, 30, 30, 200)
HEADER_TEXT = (255, 255, 255)
HIGHLIGHT_CIRCLE = (220, 40, 40)
HIGHLIGHT_FILL = (220, 40, 40, 40)
ARROW_COLOR = (220, 40, 40)
BOX_COLOR = (220, 40, 40)
BOX_FILL = (220, 40, 40, 30)
LABEL_BG = (220, 40, 40)
LABEL_TEXT = (255, 255, 255)

CIRCLED_NUMBERS = [
    "\u2460",
    "\u2461",
    "\u2462",
    "\u2463",
    "\u2464",
    "\u2465",
    "\u2466",
    "\u2467",
    "\u2468",
    "\u2469",
]


def _load_font(size: int = 22) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    except OSError:
        return ImageFont.load_default()


def _build_header_text(step_label: str, step_number: int, locale: str) -> str:
    return ""  # No header text drawn


def _draw_header(img: Image.Image, text: str) -> Image.Image:
    return img  # No header drawn


def _draw_circle_highlight(img: Image.Image, highlight: dict) -> Image.Image:
    x = highlight.get("x", 0)
    y = highlight.get("y", 0)
    w = highlight.get("width", 0)
    h = highlight.get("height", 0)

    pad = max(4, w // 8, h // 8)
    bbox = (x - pad, y - pad, x + w + pad, y + h + pad)

    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    overlay_draw.ellipse(bbox, fill=HIGHLIGHT_FILL, outline=HIGHLIGHT_CIRCLE, width=4)
    return Image.alpha_composite(img, overlay)


def _draw_arrow_highlight(img: Image.Image, highlight: dict) -> Image.Image:
    x = highlight.get("x", 0)
    y = highlight.get("y", 0)
    w = highlight.get("width", 0)
    h = highlight.get("height", 0)

    cx = x + w // 2
    target_y = y + h // 2

    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)

    start_y = HEADER_HEIGHT + 4
    overlay_draw.line([(cx, start_y), (cx, target_y)], fill=ARROW_COLOR, width=3)

    arrow_len = 14
    angle = math.radians(25)
    p1 = (cx - arrow_len * math.sin(angle), target_y - arrow_len * math.cos(angle))
    p2 = (cx + arrow_len * math.sin(angle), target_y - arrow_len * math.cos(angle))
    overlay_draw.polygon([(cx, target_y), p1, p2], fill=ARROW_COLOR)

    return Image.alpha_composite(img, overlay)


def _draw_box_highlight(img: Image.Image, highlight: dict) -> Image.Image:
    x = highlight.get("x", 0)
    y = highlight.get("y", 0)
    w = highlight.get("width", 0)
    h = highlight.get("height", 0)

    pad = max(2, w // 16, h // 16)
    bbox = (x - pad, y - pad, x + w + pad, y + h + pad)

    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    overlay_draw.rectangle(bbox, fill=BOX_FILL, outline=BOX_COLOR, width=4)
    return Image.alpha_composite(img, overlay)


def _draw_label_highlight(img: Image.Image, highlight: dict, label: str = "") -> Image.Image:
    x = highlight.get("x", 0)
    y = highlight.get("y", 0)
    w = highlight.get("width", 0)
    h = highlight.get("height", 0)
    text = highlight.get("text", highlight.get("label", highlight.get("caption", label)))
    if not text:
        text = highlight.get("value", "")

    # Anchor the label above the target box (or at x,y if no box).
    if w and h:
        anchor_x = x
        anchor_y = max(0, y - 28)
    else:
        anchor_x = x
        anchor_y = y

    font = _load_font(16)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)

    try:
        tb = overlay_draw.textbbox((0, 0), str(text), font=font)
        tw = tb[2] - tb[0]
        th = tb[3] - tb[1]
    except Exception:
        tw, th = (len(str(text)) * 9, 16)

    pad_x, pad_y = 6, 4
    bg = (
        anchor_x,
        anchor_y,
        anchor_x + tw + 2 * pad_x,
        anchor_y + th + 2 * pad_y,
    )
    overlay_draw.rectangle(bg, fill=LABEL_BG)
    overlay_draw.text((anchor_x + pad_x, anchor_y + pad_y), str(text), fill=LABEL_TEXT, font=font)
    return Image.alpha_composite(img, overlay)


# Aliases for compatibility with various naming conventions
_draw_box = _draw_rectangle = _draw_rectangle_highlight = _draw_rect = _draw_box_highlight
_draw_label = _draw_text = _draw_text_highlight = _draw_callout = _draw_label_highlight
_draw_arrow = _draw_arrow_highlight


def annotate_frame(
    frame_path: str | Path,
    step_label: str,
    step_number: int,
    highlights: list[dict[str, Any]],
    locale: str = "de",
    output_path: str | Path | None = None,
) -> Image.Image | None:
    """Draw UI highlights on a screenshot.

    Args:
        frame_path: Path to the raw PNG screenshot.
        step_label: Text label for the step (not drawn, used for metadata).
        step_number: 1-based step number (not drawn, used for metadata).
        highlights: List of highlight dicts (keys: type, x, y, width, height).
        locale: Language code ("en" or "de").
        output_path: If provided, save annotated PNG to this path.

    Returns:
        PIL Image with overlays drawn, or None on failure.
    """
    try:
        img = Image.open(frame_path).convert("RGBA")
    except Exception:
        return None

    # No header drawn (per user request)

    for hl in highlights or []:
        hl_type = hl.get("type", "")
        if hl_type == "circle":
            img = _draw_circle_highlight(img, hl)
        elif hl_type == "arrow":
            img = _draw_arrow_highlight(img, hl)
        elif hl_type in (
            "box",
            "rectangle",
            "rect",
            "bounding_box",
            "outline",
            "red-box",
            "red_box",
        ):
            img = _draw_box_highlight(img, hl)
        elif hl_type in ("label", "text", "caption", "callout", "annotation", "note"):
            img = _draw_label_highlight(img, hl)

    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        img.convert("RGB").save(output_path, "PNG")

    return img.convert("RGB")


def _save_animation(
    pil_frames: list[Image.Image],
    durations: list[int],
    output_path: Path,
    fmt: str = "WEBP",
) -> bool:
    """Save annotated frames as animated GIF or WebP.

    WebP produces much smaller files with 24-bit color (vs GIF's 256 colors)
    and is natively supported in all modern browsers via <img> tag.
    """
    try:
        if fmt == "WEBP":
            pil_frames[0].save(
                output_path,
                save_all=True,
                append_images=pil_frames[1:],
                duration=durations,
                loop=0,
                format="WEBP",
                lossless=False,
                quality=85,
                method=6,  # slowest/best compression
            )
        else:
            # GIF fallback
            gif_frames = []
            for f in pil_frames:
                gif_frames.append(f.convert("P", palette=Image.Palette.ADAPTIVE))
            gif_frames[0].save(
                output_path,
                save_all=True,
                append_images=gif_frames[1:],
                duration=durations,
                loop=0,
                format="GIF",
                optimize=True,
            )
        return True
    except Exception:
        return False


def build_segment_animation(
    frames_dir: str | Path,
    metadata_path: str | Path,
    output_path: str | Path,
    locale: str = "de",
    annotated_dir: str | Path = "",
    fmt: str = "WEBP",
) -> bool:
    """Annotate frames and assemble into an animated WebP or GIF.

    Args:
        frames_dir: Directory containing raw PNG frames.
        metadata_path: Path to frames.json (list of dicts with keys:
                       file, step, duration, highlights).
        output_path: Where to save the animated output.
        locale: Language code ("en" or "de").
        annotated_dir: Directory to save annotated intermediate PNGs.
        fmt: Output format — "WEBP" (default) or "GIF".

    Returns:
        True if the animation was saved, False otherwise.
    """
    try:
        with open(metadata_path) as f:
            frames_meta = json.load(f)
    except Exception:
        return False

    frames_dir = Path(frames_dir)
    annotated_dir = Path(annotated_dir)
    annotated_dir.mkdir(parents=True, exist_ok=True)

    pil_frames = []
    durations = []

    for i, entry in enumerate(frames_meta):
        filename = entry.get("file", "")
        step_label = entry.get("step", "")
        step_number = i + 1
        duration = entry.get("duration", 800)
        highlights = entry.get("highlights", [])

        src = frames_dir / filename
        if not src.exists():
            continue

        annotated_path = annotated_dir / filename
        img = annotate_frame(
            str(src), step_label, step_number, highlights, locale, str(annotated_path)
        )
        if img is None:
            continue

        try:
            pil_frames.append(img.convert("RGB"))
            durations.append(duration)
        except Exception:
            continue

    if len(pil_frames) < 2:
        return False

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    return _save_animation(pil_frames, durations, output_path, fmt)
