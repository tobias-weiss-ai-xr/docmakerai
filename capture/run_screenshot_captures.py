#!/usr/bin/env python3
"""DocMaker AI — Screenshot-Only Capture Pipeline

Fast, reliable screenshot captures for SOGo 6 documentation.
Each workflow navigates to a feature, interacts, and takes a single
annotated screenshot at the result moment.

Usage:
    export SOGO_URL=https://demov6.sogo.nu
    python capture/run_screenshot_captures.py
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import os
import re
import shlex
import shutil
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

from playwright.async_api import BrowserContext, Locator, Page, async_playwright

try:
    from capture.annotate import annotate_frame
    from capture.detect_changes import find_duplicates
except ImportError:
    from annotate import annotate_frame
    from detect_changes import find_duplicates


ROOT = Path(__file__).resolve().parent
SCREENSHOT_DIR = ROOT / "screenshots"
ASSETS_DIR = Path(
    os.environ.get("CAPTURE_ASSETS_DIR", str(ROOT.parent / "site" / "docs" / "assets"))
)

SOGO_URL = os.environ.get("SOGO_URL", "https://demov6.sogo.nu")
USERNAME = os.environ.get("SOGO_USERNAME", "sogo-tests1@example.org")
PASSWORD = os.environ.get("SOGO_PASSWORD", "sogo")

# The /env intercept rewrites the API base URL for the LOCAL dev server (whose
# /env points at the Docker-internal hostname). Production instances serve a
# correct same-origin /env — set SOGO_ENV_INTERCEPT=0 to keep it untouched.
ENV_INTERCEPT = os.environ.get("SOGO_ENV_INTERCEPT", "1") == "1"
# Some sogo6-ui production builds ship a CSP ("script-src 'self'", no hashes or
# nonces) that blocks Next.js' own inline bootstrap scripts, so the app never
# renders — in any browser, not just headless. Playwright's ``bypass_csp`` is
# the standard way to test such a build; set SOGO_BYPASS_CSP=0 to exercise an
# instance's real policy.
BYPASS_CSP = os.environ.get("SOGO_BYPASS_CSP", "1") == "1"
# Extra Chromium command-line arguments (shlex-split). For stacks whose only
# coherent origin lives behind a host-based reverse proxy bound to the host's
# loopback, the browser must resolve that hostname to loopback, e.g. the sogo6
# test stack: SOGO_URL=https://vhrz2392.hrz.uni-marburg.de:9443 and
# SOGO_CHROMIUM_ARGS="'--host-resolver-rules=MAP vhrz2392.hrz.uni-marburg.de 127.0.0.1'"
CHROMIUM_ARGS = shlex.split(os.environ.get("SOGO_CHROMIUM_ARGS", ""))


def clean_dirs() -> None:
    # Only wipe the screenshot scratch dir; never the assets target — it may
    # hold manually curated/numbered shots the workflows don't regenerate,
    # and shutil.copy2 below overwrites same-name files anyway.
    if SCREENSHOT_DIR.exists():
        shutil.rmtree(SCREENSHOT_DIR)
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)


# ── Video timeline markers (per process: one workflow per subprocess) ──
# Each page in a recording context gets its OWN webm whose timeline starts
# at page creation; trim windows are computed from these monotonic offsets
# in the worker after the context closes.
VIDEO_T0: float | None = None  # context created (unused for trimming)
VIDEO_PAGE_T0: float | None = None  # workflow page created (= its webm t0)
VIDEO_START: float | None = None  # first module navigation done (action start)
VIDEO_END: float | None = None  # final screenshot taken (action end)
VIDEO_PAGE_PATH: str | None = None  # webm of the workflow page


def record_video_enabled() -> bool:
    return os.environ.get("SOGO_RECORD_VIDEO", "1") == "1"


async def _env_intercept(route):
    """Intercept /env to fix the API base URL.

    The SOGo 6 UI tries to reach the API at ``http://sogo6-server:5000``
    (Docker internal hostname), which is unreachable from the host browser.
    We compute the API URL from the SOGO_URL host.

    We **fulfill directly** instead of calling ``route.fetch()`` because
    the Next.js dev server's ``/env`` endpoint sometimes returns an empty
    response (socket hang up), which causes the whole navigation to fail.
    """
    import json
    from urllib.parse import urlparse

    parsed = urlparse(SOGO_URL)
    api_host = parsed.hostname or "localhost"
    api_base = f"http://{api_host}:5001/api/user/v1"
    body = {
        "REACT_APP_API_BASE_URL": api_base,
        "SOGO_URL": SOGO_URL,
        "LOGIN_PREFILL_EMAIL": USERNAME,
    }
    await route.fulfill(
        status=200,
        content_type="application/json",
        body=json.dumps(body),
    )


async def resilient_goto(
    page, url: str, max_retries: int = 5, wait_selector: str | None = None
) -> bool:
    """Navigate with retry + exponential backoff for Next.js dev server flakiness.

    ``next dev`` (Turbopack) sometimes returns empty responses when
    mid-compilation. Retrying with backoff resolves this reliably.
    """
    for attempt in range(max_retries):
        try:
            await page.goto(url, wait_until="commit", timeout=20000)
            await page.wait_for_timeout(1500)
            if wait_selector:
                try:
                    await page.wait_for_selector(wait_selector, timeout=8000)
                except Exception:
                    wait_until = attempt < max_retries - 1
                    if wait_until:
                        print(f"    ⚠️  selector '{wait_selector}' not found, retrying...")
                        await page.wait_for_timeout(2000 * (attempt + 1))
                        continue
                    return False
            return True
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"    ⚠️  goto failed (attempt {attempt + 1}): {e}")
                await page.wait_for_timeout(2000 * (attempt + 1))
            else:
                print(f"    ❌ goto failed after {max_retries} attempts: {e}")
                return False
    return False


async def login(page, context: BrowserContext | None = None) -> None:
    """Log in to SOGo 6.

    The login flow depends on whether LOGIN_PREFILL_EMAIL is set:
    - If set: the login page immediately redirects to the password page
    - If not set: the user must fill in the email first

    We handle both cases by probing for the email input first.
    """
    print("\n  Login...")
    if ENV_INTERCEPT:
        await page.route("**/env", _env_intercept)

    await resilient_goto(page, SOGO_URL + "/en/auth/login")

    # Check if we're already on the password page (LOGIN_PREFILL_EMAIL)
    pwd = page.locator("input[type='password']")
    email = page.locator("input[type='email']")

    if await email.is_visible(timeout=3000):
        # Email step required
        print("    Email step...")
        await email.fill(USERNAME)
        await page.wait_for_timeout(300)
        await page.click("button[type='submit']")
        await page.wait_for_timeout(2000)

    if await pwd.is_visible(timeout=8000):
        # Password step
        print("    Password step...")
        await pwd.fill(PASSWORD)
        await page.wait_for_timeout(300)
        await page.click("button[type='submit']")
    else:
        print("    ⚠️  Password field not found, trying direct navigation...")
        await resilient_goto(
            page,
            SOGO_URL + "/en/auth/login/pwd?email=" + USERNAME,
            wait_selector="input[type='password']",
        )
        pwd2 = page.locator("input[type='password']")
        if await pwd2.is_visible(timeout=5000):
            await pwd2.fill(PASSWORD)
            await page.click("button[type='submit']")

    # Wait for SPA redirect after successful login.
    print("    Waiting for redirect to inbox...")
    for _ in range(20):
        await page.wait_for_timeout(1000)
        if "/u/" in page.url:
            print(f"    ✅ Redirected: {page.url}")
            return
    # Fallback: navigate directly
    print(f"    ⚠️  No redirect after 20s (URL: {page.url}), navigating directly...")
    await resilient_goto(
        page, SOGO_URL + "/en/u/0/INBOX", wait_selector="main, [data-testid], .mail-list"
    )
    print(f"    Inbox: {page.url}")


async def goto(page, url_suffix: str, wait_ms: int = 1500) -> None:
    url = f"{SOGO_URL}/en/{url_suffix}" if url_suffix else SOGO_URL
    await resilient_goto(page, url, wait_selector="#app-container, .app-container, main")
    await _clear_overlays(page)
    await page.wait_for_timeout(wait_ms)


async def navigate_to_module(page, module: str, wait_ms: int = 3000) -> None:
    """Navigate to an SOGo 6 module via sidebar tab click (SPA navigation)."""
    global VIDEO_START
    await resilient_goto(
        page, SOGO_URL + "/en/u/0/INBOX", wait_selector="button[role='tab'], main, [data-testid]"
    )
    await _clear_overlays(page)
    await page.wait_for_timeout(2000)
    VIDEO_START = time.monotonic()

    tab_labels = {
        "calendar": "Calendars",
        "mail": "Mail",
        "contacts": "Address Books",
        "tasks": "Tasks",
    }
    label = tab_labels.get(module.lower())
    if label:
        tab = page.locator(f'button[role="tab"][aria-label="{label}"]')
        if await tab.is_visible(timeout=5000):
            await tab.click()
            await page.wait_for_timeout(wait_ms)
        else:
            await goto(page, module, wait_ms)
    else:
        await goto(page, module, wait_ms)


async def _clear_overlays(page) -> None:
    """Neutralize floating widgets that intercept pointer events.

    SOGo 6 mounts a fixed bottom-right bubble container (minimized compose /
    CKEditor balloons) whose children still receive pointer events and block
    clicks anywhere near it. Remove the nodes AND inject persistent CSS so
    re-renders stay inert.
    """
    with contextlib.suppress(Exception):
        await page.keyboard.press("Escape")
    with contextlib.suppress(Exception):
        await page.evaluate(
            "document.querySelectorAll('.ck-balloon-panel, .ck-toolbar, "
            "div.pointer-events-none.fixed.bottom-0').forEach(el => el.remove())"
        )
    with contextlib.suppress(Exception):
        await page.add_style_tag(
            content="div.pointer-events-none.fixed.bottom-0, "
            "div.pointer-events-none.fixed.bottom-0 * "
            "{ pointer-events: none !important; }"
        )
    await page.wait_for_timeout(200)


class CaptureError(RuntimeError):
    """Target UI state could not be reached — fail the workflow instead of
    capturing an empty/wrong screenshot (the old `if is_visible: click`
    pattern silently skipped actions and shipped identical empty shots)."""


async def require(locator, what: str, timeout_ms: int = 10000) -> None:
    """Hard-fail wait: continue only when `what` is actually visible."""
    try:
        await locator.first.wait_for(state="visible", timeout=timeout_ms)
    except Exception as e:
        raise CaptureError(f"UI state not reached: {what}") from e


async def click_required(page, selector: str | Locator, what: str, timeout_ms: int = 10000) -> None:
    # Accept an existing Locator too — passing str(locator) is a repr, never a selector.
    loc = selector if isinstance(selector, Locator) else page.locator(selector).first
    await require(loc, what, timeout_ms)
    await safe_click(loc)


async def fill_required(
    page, selector: str, value: str, what: str, timeout_ms: int = 10000
) -> None:
    loc = page.locator(selector).first
    await require(loc, what, timeout_ms)
    await loc.fill(value)


async def wait_outcome(page, text: str, what: str, timeout_ms: int = 10000) -> None:
    """Verify-then-shoot: the concrete result (e.g. the event title in the
    grid) must be visible before a screenshot is allowed."""
    await require(page.get_by_text(text), what, timeout_ms)


async def safe_click(locator, timeout_ms: int = 5000) -> None:
    """Click with a DOM-click fallback when overlays still intercept."""
    try:
        await locator.click(timeout=timeout_ms)
    except Exception:
        with contextlib.suppress(Exception):
            await locator.evaluate("el => el.click()")


async def navigate_to_settings(
    page, menu_item: str, sub_tab: str | None = None, wait_ms: int = 3000
) -> None:
    """Open user settings via avatar dropdown in the header.

    Opens the avatar dropdown and clicks the given menu item
    (e.g. 'Email', 'Security', 'General', 'Logout').
    Optionally clicks a sub-tab in the settings sidebar (e.g. 'Vacation', 'Filters').
    """
    await _clear_overlays(page)
    dd = page.locator('[data-testid="header-dropdown-trigger"]').first
    if await dd.is_visible(timeout=5000):
        await dd.click()
        await page.wait_for_timeout(1000)
    item = page.locator(f'[role="menuitem"]:has-text("{menu_item}")').first
    if await item.is_visible(timeout=4000):
        try:
            await item.click(timeout=5000)
        except Exception:
            # Floating overlays can still intercept pointer events — DOM-click.
            await item.evaluate("el => el.click()")
        await page.wait_for_timeout(2000)
    if sub_tab:
        tab = page.locator(f'button:has-text("{sub_tab}")').first
        if await tab.is_visible(timeout=4000):
            try:
                await tab.click(timeout=5000)
            except Exception:
                await tab.evaluate("el => el.click()")
            await page.wait_for_timeout(wait_ms)
        else:
            await page.wait_for_timeout(wait_ms)


class ScreenshotRecorder:
    """Takes a single annotated screenshot at the result moment."""

    def __init__(self, name: str, screenshot_dir: Path):
        self.name = name
        self.screenshot_dir = screenshot_dir

    async def start(self, context: BrowserContext) -> Page:
        global VIDEO_PAGE_PATH, VIDEO_PAGE_T0
        VIDEO_PAGE_T0 = time.monotonic()
        page = await context.new_page()
        if page.video:
            VIDEO_PAGE_PATH = await page.video.path()
        return page

    async def context(self, page, text: str) -> None:
        print(f"   [CONTEXT] {text}")

    async def challenge(self, page, text: str) -> None:
        print(f"   [CHALLENGE] {text}")

    async def solution(self, page, text: str) -> None:
        print(f"   [SOLUTION] {text}")

    async def result(self, page, text: str) -> None:
        print(f"   [RESULT] {text}")

    async def capture(
        self, page, label: str, scope=None, margin: int = 48, locale: str = "en"
    ) -> Path | None:
        """Screenshot at the result moment, annotated with the given label.

        With ``scope`` (a Locator, or a list of Locators whose bounding
        boxes are unioned), captures that widget (dialog, panel, section)
        with a margin instead of the full viewport — the gist fills the
        frame.
        """
        raw_path = self.screenshot_dir / f"{self.name}_raw.png"
        annotated_path = self.screenshot_dir / f"{self.name}.png"
        try:
            box = None
            if scope is not None:
                scopes = scope if isinstance(scope, list) else [scope]
                boxes = [b for b in await asyncio.gather(*(s.bounding_box() for s in scopes)) if b]
                if boxes:
                    box = {
                        "x": min(b["x"] for b in boxes),
                        "y": min(b["y"] for b in boxes),
                        "width": max(b["x"] + b["width"] for b in boxes)
                        - min(b["x"] for b in boxes),
                        "height": max(b["y"] + b["height"] for b in boxes)
                        - min(b["y"] for b in boxes),
                    }
            global VIDEO_END
            if box:
                vp = page.viewport_size or {"width": 1280, "height": 800}
                x = max(0, box["x"] - margin)
                y = max(0, box["y"] - margin)
                clip = {
                    "x": x,
                    "y": y,
                    "width": min(vp["width"] - x, box["width"] + 2 * margin),
                    "height": min(vp["height"] - y, box["height"] + 2 * margin),
                }
                await page.screenshot(path=str(raw_path), clip=clip)
            else:
                await page.screenshot(path=str(raw_path), full_page=False)
            VIDEO_END = time.monotonic()
        except Exception as e:
            print(f"  Screenshot failed: {e}")
            return None
        if not raw_path.exists() or raw_path.stat().st_size < 1000:
            raw_path.unlink(missing_ok=True)
            return None
        annotate_frame(
            str(raw_path),
            label,
            4,
            [],
            locale=locale,
            output_path=str(annotated_path),
        )
        raw_path.unlink(missing_ok=True)
        if not annotated_path.exists():
            return None
        meta_path = self.screenshot_dir / f"{self.name}_metadata.json"
        with open(meta_path, "w") as f:
            json.dump(
                {
                    "workflow": self.name,
                    "label": label,
                    "png_file": annotated_path.name,
                    "png_size_kb": annotated_path.stat().st_size // 1024,
                    "box": box,
                },
                f,
                indent=2,
            )
        return annotated_path


async def dismiss_hints(page) -> None:
    """Best-effort dismissal of first-run hint/consent overlays (e.g. the
    'Got it' bubble). Intentionally NOT a hard requirement: the overlay is
    ephemeral UI, not part of any workflow's target state."""
    with contextlib.suppress(Exception):
        btn = page.locator('button:has-text("Got it")').first
        if await btn.is_visible(timeout=2000):
            await btn.click()
            await page.wait_for_timeout(500)


# ── Workflow Runners (Task-First Narrative) ──


async def record_calendar_create_event(context: BrowserContext) -> Path | None:
    """Create a calendar event: open dialog, fill real details, save, verify."""
    rec = ScreenshotRecorder("calendar-create-event", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)

    await click_required(page, 'button:has-text("Create Event")', "'Create Event' button")
    dlg = page.locator("[role='dialog']").first
    await require(dlg, "event dialog")

    # Fill real data — an empty dialog tells the reader nothing.
    await fill_required(
        page,
        "[role='dialog'] input[placeholder='Enter event title']",
        "Team Meeting",
        "event title field",
    )
    await fill_required(
        page,
        "[role='dialog'] input[placeholder='Add location']",
        "Meeting Room 2",
        "location field",
    )
    await page.wait_for_timeout(500)

    # The filled dialog IS the instructional gist — capture it scoped.
    shot = await rec.capture(page, "Creating a new event: title, time and location", scope=dlg)

    # Verify-then-keep: the event must actually save and appear.
    await click_required(
        page,
        "[role='dialog'] button:has-text('Create Event')",
        "dialog 'Create Event' submit button",
    )
    await wait_outcome(page, "Team Meeting", "saved event in the calendar grid")
    return shot


async def record_calendar_recurring(context: BrowserContext) -> Path | None:
    """Recurring event: enable Repeat, pick weekly, save, verify."""
    rec = ScreenshotRecorder("calendar-recurring", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)

    await click_required(page, 'button:has-text("Create Event")', "'Create Event' button")
    dlg = page.locator("[role='dialog']").first
    await require(dlg, "event dialog")

    await fill_required(
        page,
        "[role='dialog'] input[placeholder='Enter event title']",
        "Weekly Standup",
        "event title field",
    )

    # Enable repetition; shoot with the frequency dropdown OPEN — clearly
    # distinct from the plain filled dialog, and shows the actual options.
    switch = dlg.locator("div:has(> label:has-text('Repeat')) button[role='switch']")
    await require(switch, "'Repeat' toggle switch")
    await switch.click()
    await page.wait_for_timeout(800)
    freq = dlg.locator("[role='combobox']:has-text('Week')").first
    await require(freq, "recurrence frequency selector")
    await freq.click()
    options = page.locator("[role='listbox']").first
    await require(options, "recurrence frequency options listbox")
    await page.locator("[role='option']").first.wait_for(state="visible", timeout=8000)
    await page.wait_for_timeout(400)

    # Scene = the recurrence controls with the frequency options open — a
    # plain dialog shot phash-clashes with calendar-create-event (dist=8).
    repeat_section = switch.locator("xpath=ancestor::div[2]")
    shot = await rec.capture(
        page,
        "Configuring a weekly recurring event: frequency options",
        scope=[repeat_section, freq, options],
    )

    await page.locator("[role='option']", has_text="Week(s)").first.click()
    await page.wait_for_timeout(600)

    await click_required(
        page,
        "[role='dialog'] button:has-text('Create Event')",
        "dialog 'Create Event' submit button",
    )
    await wait_outcome(page, "Weekly Standup", "saved recurring event in the calendar grid")
    return shot


async def record_mail_compose(context: BrowserContext) -> Path | None:
    """Compose new message: compose panel filled with To, Subject, Body.

    SOGo 6 opens compose as a floating panel, NOT a [role=dialog] (probe
    2026-09-14). Selectors therefore stay page-level."""
    rec = ScreenshotRecorder("mail-compose", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await dismiss_hints(page)

    await click_required(page, 'button:has-text("New message")', "compose button")
    await fill_required(page, 'input[placeholder="To"]', "team@example.org", "To field")
    # The To field is a tag input — the value only registers as a chip on Enter.
    await page.keyboard.press("Enter")
    await fill_required(
        page, 'input[placeholder="Subject"]', "Team Meeting Agenda", "Subject field"
    )
    body = page.locator('[contenteditable="true"]').first
    await require(body, "Email body field")
    await body.fill("Hi team,\n\nHere is the agenda for tomorrow's meeting...\n")
    await page.wait_for_timeout(500)

    # Filled compose panel IS the instructional gist — actual sending not needed.
    # Scene = the floating compose panel (3rd div ancestor of Send:
    # button-group -> footer bar -> panel; probe 2026-09-14).
    panel = page.get_by_role("button", name="Send").locator("xpath=ancestor::div[3]")
    return await rec.capture(page, "Compose panel: To, Subject, and body filled", scope=panel)


async def record_contacts_add(context: BrowserContext) -> Path | None:
    """New contact form: create button clicked and fields filled."""
    rec = ScreenshotRecorder("contacts-add", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "contacts")
    await dismiss_hints(page)

    await click_required(page, 'button:has-text("New contact")', "New contact button")
    dlg = page.locator("[role='dialog']").first
    await require(dlg, "New contact dialog")
    await page.wait_for_timeout(500)

    await fill_required(page, 'input[name="firstName"]', "John", "First Name field")
    await fill_required(page, 'input[name="lastName"]', "Doe", "Last Name field")
    em = dlg.locator('input[name="emails.0.value"]')
    await require(em, "Email field")
    await em.fill("john.doe@company.com")
    await page.wait_for_timeout(500)

    # Scene = the identity section (name + email rows) — a full dialog shot
    # phash-clashes with the calendar event dialogs (dist=8).
    identity = page.locator('input[name="firstName"]').locator("xpath=ancestor::div[3]")
    return await rec.capture(
        page, "New contact: First Name, Last Name, Email filled", scope=identity
    )


async def record_vacation(context: BrowserContext) -> Path | None:
    """Vacation settings: Email -> Vacation page with fields visible."""
    rec = ScreenshotRecorder("vacation", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await navigate_to_settings(page, "Email", "Vacation")

    await wait_outcome(page, "Vacation", "Vacation settings tab")
    section = page.locator("form, section").filter(has_text="Vacation").first
    await require(section, "Vacation settings section")
    await page.wait_for_timeout(400)

    return await rec.capture(page, "Vacation auto-reply settings", scope=section)


async def record_mail_signatures(context: BrowserContext) -> Path | None:
    """Mail signatures settings: Email settings page with signature section."""
    rec = ScreenshotRecorder("mail-signatures", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await navigate_to_settings(page, "Email")

    await require(page.get_by_text("Signature"), "Signature settings section")
    sig_section = page.locator("form, section").filter(has_text="Signature").first
    await require(sig_section, "Signature settings form")
    await page.wait_for_timeout(400)

    return await rec.capture(page, "Email settings: Signature configuration", scope=sig_section)


async def record_mail_filters(context: BrowserContext) -> Path | None:
    """Mail filters settings: Email -> Filters page."""
    rec = ScreenshotRecorder("mail-filters", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await navigate_to_settings(page, "Email", "Filters")

    await wait_outcome(page, "filter", "Filters list with 'Add filter' button")
    await page.wait_for_timeout(400)

    filters_form = page.locator("form").filter(has_text="filter").first
    await require(filters_form, "Filters form")
    return await rec.capture(page, "Mail Filters settings", scope=filters_form)


async def record_calendar_subscribe(context: BrowserContext) -> Path | None:
    """Calendar subscribe: Add -> Subscribe to Calendar form."""
    rec = ScreenshotRecorder("calendar-subscribe", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)

    btn = page.locator('button:has-text("Subscribe"), button[title*="Subscribe"]').first
    await click_required(page, btn, "Subscribe to Calendar button")

    modal = page.locator("[role='dialog'], [role='alertdialog']").filter(has_text="Subscribe").first
    await require(modal, "Calendar Subscribe dialog")
    await page.wait_for_timeout(400)

    return await rec.capture(page, "Subscribe to Calendar dialog", scope=modal)


# NOTE: record_calendar_share was removed — the SOGo 6 demo UI has no Share
# entry point (no context menu on events, none on sidebar calendars; probed
# 2026-09-14). The sogo-calendar-share docs page is SOGo 5 content.


async def record_freebusy(context: BrowserContext) -> Path | None:
    """Invite attendees: the event dialog with an attendee added.

    The SOGo 6 event form has no separate free/busy grid — the truthful
    figure for the availability workflow is the attendee section of the
    dialog (the doc caption says so).
    """
    rec = ScreenshotRecorder("freebusy", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)

    await click_required(page, 'button:has-text("Create Event")', "'Create Event' button")
    dlg = page.locator("[role='dialog']").first
    await require(dlg, "event dialog")

    await fill_required(
        page,
        "[role='dialog'] input[placeholder='Enter event title']",
        "Project Sync",
        "event title field",
    )
    search = dlg.locator("input[placeholder='Search by name or email...']")
    await require(search, "attendee search field")
    await search.scroll_into_view_if_needed()
    await search.fill("sogo-tests2@example.org")
    # The suggestion option renders an (untranslated) i18n key, not the
    # address — wait for any option, then click it.
    await require(page.locator("[role='option']").first, "attendee suggestion")
    await page.locator("[role='option']").first.click()
    await wait_outcome(page, "sogo-tests2@example.org", "added attendee in the dialog")

    # Scope to the attendee section (search + added chip + busy status):
    # the gist of inviting attendees, not another full-dialog shot.
    section = search.locator("xpath=ancestor::div[contains(@class,'space-y-2')][1]")
    return await rec.capture(
        page, "Inviting attendees: added participant with busy status", scope=section
    )


async def record_logout(context: BrowserContext) -> Path | None:
    """Logout: post logout, back to login screen."""
    rec = ScreenshotRecorder("logout", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await dismiss_hints(page)

    # Open header menu and click Logout
    dd = page.locator('[data-testid="header-dropdown-trigger"]').first
    await click_required(page, dd, "Header dropdown")
    logout = page.locator('[role="menuitem"]:has-text("Logout")').first
    await click_required(page, logout, "Logout menu item")

    # Wait for redirect to login page. SOGo 6 uses a 2-step login: after
    # logout only the email step is shown (no password field — probe 2026-09-14).
    await page.wait_for_selector('input[type="email"]', timeout=8000)
    await require(page.locator('input[placeholder*="mail"]'), "Email field on login page")
    await page.wait_for_timeout(500)

    return await rec.capture(page, "Post-logout: SOGo login screen")


async def record_preferences(context: BrowserContext) -> Path | None:
    """Preferences: General settings page."""
    rec = ScreenshotRecorder("preferences", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await navigate_to_settings(page, "General")

    await require(page.get_by_text("Timezone"), "Timezone setting")
    gen_form = page.locator("form").filter(has_text="Timezone").first
    await require(gen_form, "General settings form")
    await page.wait_for_timeout(400)

    return await rec.capture(page, "General Preferences settings", scope=gen_form)


async def record_calendar_views(context: BrowserContext) -> Path | None:
    """Calendar views: view toggle open showing Day/Week/Month/Schedule."""
    rec = ScreenshotRecorder("calendar-views", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)

    view_btn = page.locator('button:has-text("Week")').first
    await click_required(page, view_btn, "View toggle button")

    # The view switcher is a listbox, not a menu (probe 2026-09-14).
    menu = page.locator("[role='listbox']").first
    if not await menu.is_visible(timeout=3000):
        # A first click can be swallowed while the toolbar hydrates — retry.
        await safe_click(view_btn)
    await require(menu, "Calendar view listbox")
    await require(page.locator('[role="option"]:has-text("Day")'), "Day option")
    await require(page.locator('[role="option"]:has-text("Month")'), "Month option")
    await require(page.locator('[role="option"]:has-text("Schedule")'), "Schedule option")
    await page.wait_for_timeout(300)

    return await rec.capture(page, "Calendar view selector: Day, Week, Month, Schedule", scope=menu)


async def record_contacts_edit_delete(context: BrowserContext) -> Path | None:
    """Contact editor: editing phone number field in edit dialog."""
    rec = ScreenshotRecorder("contacts-edit-delete", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "contacts")
    await dismiss_hints(page)

    # Create a contact, click it to open view, then go to edit URL
    await click_required(page, 'button:has-text("New contact")', "New contact")
    dlg = page.locator("[role='dialog']").first
    await require(dlg, "contact dialog")
    await fill_required(page, 'input[name="firstName"]', "Tests", "First Name")
    await fill_required(page, 'input[name="lastName"]', "Two", "Last Name")
    em = page.locator('input[name="emails.0.value"]')
    await require(em, "Email field")
    await em.fill("tests.two@company.com")

    # Add phone number
    phone_btn = dlg.locator('button:has-text("Add phone")').first
    await require(phone_btn, "Add phone button")
    await phone_btn.click()
    await page.wait_for_timeout(500)
    phone_in = dlg.locator('input[type="tel"], input[name*="phone"]').first
    await require(phone_in, "phone input field")
    await phone_in.fill("+1 555-1234")
    await page.wait_for_timeout(400)

    # Scene = the phone section of the contact dialog (the caption's subject;
    # also visually distinct from the calendar event dialogs).
    phone_section = phone_in.locator("xpath=ancestor::div[3]")
    return await rec.capture(
        page,
        "Contact dialog: editing phone number in new contact",
        scope=[phone_section, dlg.locator('button:has-text("Add phone")')],
    )


async def record_calendar_edit_delete(context: BrowserContext) -> Path | None:
    """Calendar event popover: click event to see Edit/Delete buttons."""
    rec = ScreenshotRecorder("calendar-edit-delete", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)

    # Click an existing event — the demo's create-event API intermittently
    # returns 'Creation failed' (probed 2026-09-14), and the popover with
    # Edit/Delete is the instructional gist regardless of who created it.
    event = page.locator(".rbc-event-content").first
    await require(event, "event in calendar grid")
    await safe_click(event)
    await page.wait_for_timeout(800)

    # Wait for details/popover with Edit/Delete
    edit_btn = page.locator('button:has-text("Edit"), [role="button"][aria-label*="Edit"]').first
    await require(edit_btn, "Edit button")
    await page.wait_for_timeout(400)

    popover = page.locator("[role='dialog']").first
    return await rec.capture(page, "Event details: Edit and Delete options", scope=popover)


async def record_global_search(context: BrowserContext) -> Path | None:
    """Global search: term entered, message list filtered to matches.

    The demo UI changed ~2026-10-05: Enter filters the list inline — the
    old filter popover ([role=dialog], probed 2026-09-14) is gone. The
    term is derived from the first inbox message so demo resets can't
    rot it ("Team" found nothing after the 2026-10-05 reset)."""
    rec = ScreenshotRecorder("global-search", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await dismiss_hints(page)

    def msg_count(main_text: str) -> int | None:
        m = re.search(r"(\d+) messages", main_text)
        return int(m.group(1)) if m else None

    first_row = page.locator('main div[role="button"]').first
    await require(first_row, "Message in inbox")
    total = msg_count(await page.locator("main").first.inner_text()) or 0
    row_text = await first_row.inner_text()
    # Prefer distinctive subject words (longest line first) — common words
    # like senders' names match everything and prove nothing.
    lines = sorted(row_text.split("\n"), key=len, reverse=True)
    candidates: list[str] = []
    for line in lines:
        candidates += [
            w for w in re.split(r"\W+", line) if len(w) >= 4 and w.isalpha() and w not in candidates
        ]
    if not candidates:
        raise CaptureError("no usable search term in first inbox row")

    search_in = page.locator('input[placeholder*="earch"]').first
    term = ""
    found = 0
    for term in candidates[:4]:
        await click_required(page, search_in, "Search input")
        await search_in.fill(term)
        await page.keyboard.press("Enter")
        await page.wait_for_timeout(1800)
        main_text = await page.locator("main").first.inner_text()
        found = msg_count(main_text) or 0
        # 0 = no evidence of filtering; >= total = term too broad
        if 0 < found < total:
            print(f"   [SEARCH] term {term!r}: {found}/{total} messages")
            break
    else:
        raise CaptureError(f"no search term narrowed the list (tried {candidates[:4]})")

    # Scene = search bar (3rd div ancestor of the input: wrapper -> flex-1
    # -> header search cluster) united with the filtered-list header.
    search_cluster = search_in.locator("xpath=ancestor::div[3]")
    result_header = page.locator("main").first.get_by_text(re.compile(rf"^{found} messages$"))
    await require(result_header, f"Filtered result count ({found} messages)")
    return await rec.capture(
        page,
        f"Global search: term {term!r} entered, list filtered to {found} messages",
        scope=[search_cluster, result_header],
    )


async def record_mail_read(context: BrowserContext) -> Path | None:
    """Mail read: message opened in reading pane with From/Subject/body.

    Opens an existing demo message — self-sent mail is not delivered by the
    demo server (probed 2026-09-14), so no compose-and-send machinery."""
    rec = ScreenshotRecorder("mail-read", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await dismiss_hints(page)

    msg = page.locator('main div[role="button"]').first
    await require(msg, "Message in inbox")
    # Read row text BEFORE clicking — the click hides the inbox list.
    lines = sorted((await msg.inner_text()).split("\n"), key=len, reverse=True)
    await msg.click()
    await page.wait_for_timeout(1200)

    # Reading pane is the nested <main>; verify From header and the subject
    # (the longest row line that actually renders in the pane).
    pane = page.locator("main").last
    await require(pane.get_by_text("From"), "From header in reading pane")
    subject = ""
    for line in lines:
        candidate = line.strip()
        if len(candidate) > 8 and await pane.get_by_text(candidate).count():
            subject = candidate
            break
    await require(pane.get_by_text(subject), "Subject in reading pane")
    await page.wait_for_timeout(400)

    return await rec.capture(page, "Message opened in reading pane", scope=pane)


async def record_mail_folder_management(context: BrowserContext) -> Path | None:
    """Mail folder management: sidebar folder list with Sent selected."""
    rec = ScreenshotRecorder("mail-folder-management", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await dismiss_hints(page)

    # Click Sent folder
    sent = page.locator('button:has-text("Sent")').first
    await require(sent, "Sent folder button")
    await sent.click()
    await page.wait_for_timeout(1000)

    # Ensure selected state
    await require(page.get_by_text("Sent"), "Sent folder content context")
    await page.wait_for_timeout(400)

    folder_list = sent.locator("xpath=ancestor::ul[1]")
    await require(folder_list, "folder list")
    return await rec.capture(page, "Mail folder sidebar with Sent folder open", scope=folder_list)


# NOTE: record_mail_reply_forward_delete was removed — the SOGo 6 demo reading
# pane has no Reply/Forward/Delete buttons (only 'Move to folder' and a
# 'More actions' menu with Archive/Download/Print/…; probed 2026-09-14). The
# sogo-mail-reply-forward-delete docs page is SOGo 5 content.


async def _sidebar_item_menu(page, what: str) -> tuple[Locator, Locator]:
    """Open the ⋯ menu next to the FIRST list item in the module sidebar.

    sogo6-ui bfa000b0a has no module-wide toolbar menu: Import, Export,
    Links and Sharing live in a per-item menu next to each address book or
    calendar in the sidebar (probed 2026-12-15 on the vhrz2392 stack).
    Returns the open menu and the sidebar row it belongs to (so the figure
    shows WHICH address book / calendar the menu acts on)."""
    btn = page.locator('[class*="sidebar"] [aria-haspopup="menu"]').first
    await require(btn, what)
    await btn.click()
    await page.wait_for_timeout(500)
    menu = page.locator('[role="menu"]').last
    await require(menu, f"{what} — menu opened")
    return menu, btn.locator("xpath=..")


async def record_mail_reply_forward_delete(context: BrowserContext) -> Path | None:
    """Message opened: toolbar with delete / reply / reply all / forward.

    The icons carry stable data-testid hooks (mail-action-btn-*), no text —
    the figure is what names them for readers."""
    rec = ScreenshotRecorder("mail-reply-forward-delete", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await dismiss_hints(page)

    msg = page.locator('main div[role="button"]').first
    await require(msg, "Message in inbox")
    await msg.click()
    await page.wait_for_timeout(1200)
    # The list toolbar carries its own, hover-only mail-action-btn-delete —
    # a hidden first match would stall require(); :visible selects the
    # reading pane's button.
    actions = {}
    for key in ("delete", "reply", "reply-all", "forward"):
        loc = page.locator(f'[data-testid="mail-action-btn-{key}"]:visible')
        await require(loc, f"toolbar button: {key}")
        actions[key] = loc
    await actions["reply"].hover()
    await page.wait_for_timeout(400)
    return await rec.capture(
        page,
        "Open message: delete, reply, reply all and forward in the toolbar",
        scope=[actions["delete"], actions["reply"], actions["forward"]],
    )


async def record_contacts_import_export(context: BrowserContext) -> Path | None:
    """Address book ⋯ menu open: Import and Export entries."""
    rec = ScreenshotRecorder("contacts-import-export", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "contacts")
    await dismiss_hints(page)
    menu, row = await _sidebar_item_menu(page, "Address book menu (⋯ next to the address book)")
    await require(menu.get_by_role("menuitem", name="Import", exact=True), "menu item Import")
    await require(menu.get_by_role("menuitem", name="Export", exact=True), "menu item Export")
    return await rec.capture(page, "Address book menu: Import and Export", scope=[menu, row])


async def record_calendar_ical(context: BrowserContext) -> Path | None:
    """Calendar ⋯ menu open: Import Calendar / Export Calendar (and the link entry)."""
    rec = ScreenshotRecorder("calendar-ical", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)
    menu, row = await _sidebar_item_menu(page, "Calendar menu (⋯ next to the calendar)")
    await require(
        menu.get_by_role("menuitem", name="Import Calendar", exact=True),
        "menu item Import Calendar",
    )
    await require(
        menu.get_by_role("menuitem", name="Export Calendar", exact=True),
        "menu item Export Calendar",
    )
    return await rec.capture(
        page, "Calendar menu: Import Calendar and Export Calendar", scope=[menu, row]
    )


async def record_calendar_share(context: BrowserContext) -> Path | None:
    """Sharing Settings dialog with the permission list open.

    Probed levels (bfa000b0a): No Access, View Date/Time, View All Details,
    Respond, Modify Own Events, Modify All."""
    rec = ScreenshotRecorder("calendar-share", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "calendar")
    await dismiss_hints(page)
    menu, _row = await _sidebar_item_menu(page, "Calendar menu (⋯ next to the calendar)")
    item = menu.get_by_role("menuitem", name="Sharing Settings", exact=True)
    await require(item, "menu item Sharing Settings")
    await item.click()
    dlg = page.locator("[role='dialog']").last
    await require(dlg.get_by_text("Calendar Sharing"), "Calendar Sharing dialog")
    perm = dlg.locator('[role="combobox"]').first
    await require(perm, "permission selector")
    await perm.click()
    await page.wait_for_timeout(600)
    opts = page.locator('[role="option"]')
    await require(opts.nth(3), "permission levels")
    return await rec.capture(
        page,
        "Calendar Sharing: add a user, then choose the permission",
        scope=[dlg, opts.first, opts.last],
    )


async def record_login_page(context: BrowserContext) -> Path | None:
    """The login page itself (anonymous context): email step, address typed.

    Replaces the SOGo-5 mockup that was wired into the v6 login docs."""
    rec = ScreenshotRecorder("login-page", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    await resilient_goto(
        page,
        SOGO_URL + "/en/auth/login",
        wait_selector="input[type='email'], input[type='password']",
    )
    VIDEO_START = time.monotonic()
    await _clear_overlays(page)
    email = page.locator("input[type='email']")
    await require(email, "Email field on the login page")
    await email.click()
    await email.fill(USERNAME)
    await page.wait_for_timeout(500)
    return await rec.capture(page, "Login: enter your email address, then continue")


async def record_password_change(context: BrowserContext) -> Path | None:
    """Password change: Security settings page with password fields filled."""
    rec = ScreenshotRecorder("password-change", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "mail")
    await navigate_to_settings(page, "Security")

    await wait_outcome(page, "Password", "Password settings section")
    # Fill the fields so the form is visually complete
    current = page.locator('input[name="password"], input[type="password"]').nth(0)
    await require(current, "Current password field")
    # Use dummy values — screenshot, not action
    await current.fill("old-password")
    new_pw = page.locator('input[name="newPassword"], input[type="password"]').nth(1)
    await require(new_pw, "New password field")
    await new_pw.fill("new-password")
    confirm = page.locator('input[name="confirmPassword"], input[type="password"]').nth(2)
    if await confirm.is_visible(timeout=3000):
        await confirm.fill("new-password")
    await page.wait_for_timeout(400)

    pw_form = current.locator("xpath=ancestor::form[1]")
    await require(pw_form, "Password form")
    return await rec.capture(page, "Security page: Password change form filled", scope=pw_form)


# NOTE: record_calendar_ical and record_contacts_import_export were removed —
# the SOGo 6 demo UI exposes no iCal/Export option in Calendar settings and no
# Import/Export for address books (probed 2026-09-14). The corresponding doc
# pages are SOGo 5 content with SOGo 5 screenshots.


# ── Parallel Runner ──


def chromium_args() -> list[str]:
    """Chromium launch arguments for the login check and every workflow."""
    bare = [a for a in CHROMIUM_ARGS if not a.startswith("--")]
    if bare:
        raise SystemExit(
            "SOGO_CHROMIUM_ARGS: every argument must start with '--' (quote rules that "
            "contain spaces, e.g. \"'--host-resolver-rules=MAP host 127.0.0.1'\"); got "
            f"{bare}"
        )
    return [*CHROMIUM_ARGS, "--disable-dev-shm-usage", "--no-first-run"]


def context_options(video_dir=None) -> dict:
    """Browser-context options shared by the login check and every workflow."""
    kwargs = dict(
        viewport={"width": 1280, "height": 800},
        locale="en-US",
        ignore_https_errors=True,
        bypass_csp=BYPASS_CSP,
    )
    if video_dir is not None:
        Path(video_dir).mkdir(parents=True, exist_ok=True)
        kwargs.update(
            record_video_dir=str(video_dir),
            record_video_size={"width": 1280, "height": 800},
        )
    return kwargs


# Workflows that must run WITHOUT a session (the login page itself); the
# worker picks setup_anonymous_context for these (matched by workflow stem).
ANON_WORKFLOWS = {"login-page"}

_CURSOR_OVERLAY_JS = """
        (() => {
          if (window.__docmakerCursor) return;
          window.__docmakerCursor = true;
          const c = document.createElement('div');
          c.id = '__docmaker_cursor';
          c.style.cssText = 'position:fixed;left:0;top:0;width:20px;height:20px;pointer-events:none;z-index:2147483647;';
          c.innerHTML = '<svg width="20" height="20" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg"><path d="M2 2 L2 16 L6 12 L8 18 L10 17 L8 11 L14 11 Z" fill="#000" stroke="#fff" stroke-width="1.5"/></svg>';
          (document.documentElement || document.body).appendChild(c);
          window.addEventListener('mousemove', (e) => {
            c.style.left = (e.clientX) + 'px';
            c.style.top = (e.clientY) + 'px';
          }, true);
        })();
        """


async def new_context(browser, video_dir=None) -> BrowserContext:
    """Context shared by the login check, anonymous and authenticated workflows:
    viewport/locale/CSP options, env intercept and the visible cursor overlay."""
    ctx = await browser.new_context(**context_options(video_dir))
    if ENV_INTERCEPT:
        await ctx.route("**/env", _env_intercept)
    # Inject a visible cursor overlay so headless recordings show the
    # mouse pointer (Playwright's headless Chromium draws none by default).
    await ctx.add_init_script(_CURSOR_OVERLAY_JS)
    return ctx


async def setup_anonymous_context(browser, video_dir=None) -> BrowserContext:
    """No session: for the login page itself (ANON_WORKFLOWS)."""
    global VIDEO_T0
    ctx = await new_context(browser, video_dir)
    VIDEO_T0 = time.monotonic()
    return ctx


async def setup_authenticated_context(browser, video_dir=None) -> BrowserContext:
    global VIDEO_T0
    ctx = await new_context(browser, video_dir)
    VIDEO_T0 = time.monotonic()
    # Log in on an initial page to establish session cookies in the context
    login_page = await ctx.new_page()
    await login(login_page, ctx)
    # Capture the sessionStorage auth token
    sogo_auth = await login_page.evaluate('() => sessionStorage.getItem("sogo_auth")')
    # Set up init script to inject auth token into every new page
    if sogo_auth:
        await ctx.add_init_script(auth_init_script(sogo_auth))
    await login_page.close()
    return ctx


def auth_init_script(sogo_auth: str) -> str:
    """Init script replaying the login page's sessionStorage token into new pages.

    sogo6 >= bfa000b0a keeps its JWT in ``sessionStorage`` (per tab) instead of
    a cookie, so a fresh page would boot logged out. Only the host the token
    was issued for — the hostname of ``SOGO_URL``, plus the historical dev
    hosts — receives it: other origins visited from the same context must not
    see the key (it breaks their SPA hydration).
    """
    host = urlparse(SOGO_URL).hostname or "localhost"
    return f"""
        try {{
            // SOGo-only: other origins (portal, RT, OpenCloud) must not
            // see this key — it breaks their SPA hydration.
            if (location.hostname.endsWith('.sogo.nu') || location.hostname === 'localhost' || location.hostname === '127.0.0.1' || location.hostname === {json.dumps(host)}) {{
                sessionStorage.setItem('sogo_auth', {json.dumps(sogo_auth)});
            }}
        }} catch(e) {{}}
    """


# ── Main ──


WORKFLOWS = [
    ("calendar-create-event", "record_calendar_create_event"),
    ("calendar-recurring", "record_calendar_recurring"),
    ("mail-compose", "record_mail_compose"),
    ("contacts-add", "record_contacts_add"),
    ("vacation", "record_vacation"),
    ("mail-signatures", "record_mail_signatures"),
    ("mail-filters", "record_mail_filters"),
    ("calendar-subscribe", "record_calendar_subscribe"),
    ("freebusy", "record_freebusy"),
    ("logout", "record_logout"),
    ("preferences", "record_preferences"),
    ("calendar-views", "record_calendar_views"),
    ("contacts-edit-delete", "record_contacts_edit_delete"),
    ("calendar-edit-delete", "record_calendar_edit_delete"),
    ("global-search", "record_global_search"),
    ("mail-read", "record_mail_read"),
    ("mail-folder-management", "record_mail_folder_management"),
    ("mail-reply-forward-delete", "record_mail_reply_forward_delete"),
    ("contacts-import-export", "record_contacts_import_export"),
    ("calendar-ical", "record_calendar_ical"),
    ("calendar-share", "record_calendar_share"),
    ("login-page", "record_login_page"),
    ("password-change", "record_password_change"),
    ("tasks-add", "record_tasks_add"),
    ("sso-login", "record_sso_login"),
    ("sso-account", "record_sso_account"),
    ("sso-signing-in", "record_sso_signing_in"),
    ("sso-devices", "record_sso_devices"),
    ("rt-login", "record_rt_login"),
    ("rt-dashboard", "record_rt_dashboard"),
    ("rt-create", "record_rt_create"),
    ("portal-public", "record_portal_public"),
    ("portal-apps", "record_portal_apps"),
    ("cloud-files", "record_cloud_files"),
    ("cloud-new", "record_cloud_new"),
    ("cloud-shares", "record_cloud_shares"),
    ("ai-chat", "record_ai_chat"),
    ("operaton-tasklist", "record_operaton_tasklist"),
    ("n8n-workflows", "record_n8n_workflows"),
    ("dify-home", "record_dify_home"),
    ("cloud-create-folder", "record_cloud_create_folder"),
    ("operaton-startprocess", "record_operaton_startprocess"),
    ("cloud-share", "record_cloud_share"),
    ("n8n-editor", "record_n8n_editor"),
    ("openproject-projects", "record_openproject_projects"),
    ("openproject-project", "record_openproject_project"),
    ("chat-firstlogin-de", "record_chat_firstlogin_de"),
    ("xwiki-main", "record_xwiki_main"),
    ("bbb-rooms", "record_bbb_rooms"),
    ("toss-projects", "record_toss_projects"),
    ("indico-home", "record_indico_home"),
    ("grist-home", "record_grist_home"),
    ("f13-home", "record_f13_home"),
    ("calrs-booking", "record_calrs_booking"),
    ("calrs-dashboard", "record_calrs_dashboard"),
]


async def main():
    clean_dirs()

    # --only wf1,wf2: run a subset (proof runs, targeted re-captures).
    # The full clean_dirs() above already ran — restore the scratch of the
    # workflows NOT selected, so a targeted re-capture can't destroy their
    # clips/PNGs from an earlier full run (assets copies are safe, but the
    # scratch webm/mp4 pipeline artifacts would be lost).
    only = None
    if len(sys.argv) > 2 and sys.argv[1] == "--only":
        only = {w.strip() for w in sys.argv[2].split(",") if w.strip()}
        for name, _fn in WORKFLOWS:
            if name in only:
                continue
            src_png, src_vid = ASSETS_DIR / f"{name}.png", ASSETS_DIR / f"{name}.mp4"
            if src_png.exists():
                shutil.copy2(src_png, SCREENSHOT_DIR / f"{name}.png")
            if src_vid.exists():
                shutil.copy2(src_vid, SCREENSHOT_DIR / f"{name}.mp4")
    selected = [wf for wf in WORKFLOWS if only is None or wf[0] in only]

    async with async_playwright() as p:
        verify_browser = await p.chromium.launch(headless=True, args=chromium_args())
        try:
            verify_ctx = await verify_browser.new_context(**context_options())
            verify_page = await verify_ctx.new_page()
            await login(verify_page, context=verify_ctx)
            await verify_ctx.close()
        finally:
            await verify_browser.close()
        print("  Login verified.\n")

    start_time = time.time()
    results = []
    worker_script = Path(__file__).parent / "run_single_screenshot.py"

    for name, fn_name in selected:
        print(f"\n── {name} ──")
        wf_start = time.time()
        proc = await asyncio.create_subprocess_exec(
            sys.executable,
            "-u",
            str(worker_script),
            str(Path(__file__)),
            fn_name,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT,
        )
        stdout_b = b""
        try:
            stdout_b, _ = await asyncio.wait_for(proc.communicate(), timeout=120)
        except TimeoutError:
            # Isolate the hung workflow; never let it kill the whole run.
            with contextlib.suppress(Exception):
                proc.kill()
            with contextlib.suppress(Exception):
                await proc.wait()
        elapsed = time.time() - wf_start
        output = stdout_b.decode("utf-8", errors="replace")
        print(output, end="")
        if not stdout_b:
            print(f"  ✗  {name}: worker timed out after 120s")
            results.append((name, False, elapsed))
            continue

        png_path = SCREENSHOT_DIR / f"{name}.png"
        if png_path.exists():
            shutil.copy2(str(png_path), str(ASSETS_DIR / png_path.name))
            mp4_path = SCREENSHOT_DIR / f"{name}.mp4"
            if mp4_path.exists():
                shutil.copy2(str(mp4_path), str(ASSETS_DIR / mp4_path.name))
                print(f"     clip {mp4_path.name} — {mp4_path.stat().st_size // 1024}KB")
            meta_path = SCREENSHOT_DIR / f"{name}_metadata.json"
            if meta_path.exists():
                meta = json.loads(meta_path.read_text())
                size_kb = meta.get("png_size_kb", png_path.stat().st_size // 1024)
                print(f"  ✓  {png_path.name} — {size_kb}KB ({elapsed:.1f}s)")
                results.append((name, True, elapsed))
            else:
                print(f"  ✓  {png_path.name} ({elapsed:.1f}s)")
                results.append((name, True, elapsed))
        else:
            print(f"  ✗  Failed ({elapsed:.1f}s)")
            results.append((name, False, elapsed))

    print("\n── Results ──")
    for name, ok, duration in results:
        mark = "✓" if ok else "✗"
        print(f"  {mark}  {name} ({duration:.1f}s)")
    total_ok = sum(1 for _, ok, _ in results if ok)
    print(f"\n  {total_ok}/{len(results)} succeeded")
    print(f"\n  Total time: {time.time() - start_time:.1f}s")

    # Duplicate gate: two workflows producing the same image means at least
    # one captured the wrong state. Fail the run instead of shipping the lie.
    shots = sorted(SCREENSHOT_DIR.glob("*.png"))
    dupes = find_duplicates(shots)
    if dupes:
        print("\n  ✗ Near-duplicate screenshots — same state captured under different names:")
        for d, a, b in dupes:
            print(f"    dist={d}: {a.name} <-> {b.name}")
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(main())


async def record_tasks_add(context: BrowserContext) -> Path | None:
    """Task creation: New task dialog with the title filled.

    Verified on demov6: module has All tasks / Today / Upcoming / Overdue /
    Completed views; dialog fields Title, Calendar, Due date, Start date,
    Status, Priority, Description; defaults 'To do' / 'No priority'; the
    confirm button is 'Save' (unlike the event dialog's 'Create Event').
    """
    rec = ScreenshotRecorder("tasks-add", SCREENSHOT_DIR)
    page = await rec.start(context)
    await navigate_to_module(page, "tasks")
    await dismiss_hints(page)

    await click_required(page, 'button:has-text("New task")', "'New task' button")
    dlg = page.locator("[role='dialog']").first
    await require(dlg, "New task dialog")
    await page.wait_for_timeout(500)

    await fill_required(
        page,
        "[role='dialog'] input[name='title']",
        "Book meeting room",
        "task title field",
    )
    await page.wait_for_timeout(400)

    # Scene = the filled title + the Status/Priority rows below it; a plain
    # full-dialog shot phash-clashes with other module dialogs.
    scope = page.locator("[role='dialog'] input[name='title']").locator("xpath=ancestor::div[2]")
    return await rec.capture(
        page, "New task dialog: title filled, Status and Priority defaults", scope=scope
    )


# --- openEduSuite SSO (Keycloak realm account console) --------------------
# The suite's user-facing identity UI is Keycloak's realm account console:
#   https://id.openedusuite.org/realms/openedusuite/account/
# Credentials come from the environment (never hardcode them):
#   SUITE_USERNAME, SUITE_PASSWORD
SUITE_IDP = os.environ.get("SUITE_IDP", "https://id.openedusuite.org/realms/openedusuite/account/")
SUITE_USERNAME = os.environ.get("SUITE_USERNAME", "")
SUITE_PASSWORD = os.environ.get("SUITE_PASSWORD", "")


def _suite_require_credentials() -> None:
    if not SUITE_USERNAME or not SUITE_PASSWORD:
        raise SystemExit(
            "suite workflows need SUITE_USERNAME and SUITE_PASSWORD in the environment"
        )


async def suite_login(page: Page) -> None:
    """Log in through the openEduSuite SSO (Keycloak realm login form)."""
    _suite_require_credentials()
    await page.goto(SUITE_IDP, wait_until="domcontentloaded")
    await page.wait_for_selector("input[name='username']", timeout=30000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_load_state("networkidle")
    await page.wait_for_timeout(2000)


async def record_sso_login(context: BrowserContext) -> Path | None:
    """The openEduSuite login screen (empty — no credentials in frame)."""
    rec = ScreenshotRecorder("sso-login", SCREENSHOT_DIR)
    global VIDEO_START
    page = await rec.start(context)
    VIDEO_START = time.monotonic()
    await page.goto(SUITE_IDP, wait_until="domcontentloaded")
    await page.wait_for_selector("input[name='username']", timeout=30000)
    await page.wait_for_timeout(600)
    scope = page.locator("form").first
    return await rec.capture(
        page, "openEduSuite login screen: Username or email, password, Sign In", scope=scope
    )


async def record_sso_account(context: BrowserContext) -> Path | None:
    """Account console: Personal info (Username, Email, First/Last name)."""
    rec = ScreenshotRecorder("sso-account", SCREENSHOT_DIR)
    global VIDEO_START
    page = await rec.start(context)
    await suite_login(page)
    VIDEO_START = time.monotonic()
    await page.goto(SUITE_IDP, wait_until="networkidle")
    await page.wait_for_timeout(2000)
    scope = page.locator("main").first
    return await rec.capture(page, "Account console: Personal info fields", scope=scope)


async def record_sso_signing_in(context: BrowserContext) -> Path | None:
    """Account console: Signing in (Basic authentication, Two-factor)."""
    rec = ScreenshotRecorder("sso-signing-in", SCREENSHOT_DIR)
    global VIDEO_START
    page = await rec.start(context)
    await suite_login(page)
    VIDEO_START = time.monotonic()
    await page.goto(
        SUITE_IDP.rstrip("/") + "/account-security/signing-in", wait_until="networkidle"
    )
    await page.wait_for_timeout(2000)
    scope = page.locator("main").first
    return await rec.capture(
        page, "Account console: Signing in — Basic and Two-factor authentication", scope=scope
    )


async def record_sso_devices(context: BrowserContext) -> Path | None:
    """Account console: Device activity (sign out per device / all)."""
    rec = ScreenshotRecorder("sso-devices", SCREENSHOT_DIR)
    global VIDEO_START
    page = await rec.start(context)
    await suite_login(page)
    VIDEO_START = time.monotonic()
    await page.goto(
        SUITE_IDP.rstrip("/") + "/account-security/device-activity", wait_until="networkidle"
    )
    await page.wait_for_timeout(2000)
    scope = page.locator("main").first
    return await rec.capture(
        page, "Account console: Device activity with Sign out buttons", scope=scope
    )


# --- Helpdesk: Request Tracker (RT 6) at rt.openedusuite.org ---------------
# Fronted by an oauth2-proxy gate ("Sign in with OpenID Connect" button)
# that federates into the openedusuite Keycloak realm — same credentials
# as suite_login(). RT is a classic server-rendered app: direct URLs are
# more robust than the dropdown navigation.
RT_URL = os.environ.get("RT_URL", "https://rt.openedusuite.org")

# Workflows whose target app breaks under Playwright video recording
# (the portal SPA fails to hydrate with the recorder attached) — stills only.
# portal SPAs break under video hydration load; Element's wall is
# still-only (no clip) and its SPA loads faster without recording.
NO_VIDEO_WORKFLOWS = {"portal-public", "portal-apps", "chat-firstlogin"}


async def rt_login(page: Page) -> None:
    """Full SSO chain: oauth2-proxy gate -> Keycloak realm login -> RT."""
    _suite_require_credentials()
    await page.goto(RT_URL + "/", wait_until="domcontentloaded")
    await page.wait_for_selector("button:has-text('Sign in')", timeout=30000)
    await page.locator(
        "button:has-text('Sign in with OpenID Connect'), button:has-text('Sign in')"
    ).first.click()
    await page.wait_for_selector("input[name='username']", timeout=30000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_load_state("networkidle")
    await page.wait_for_selector("#main-navigation, nav", timeout=30000)
    await page.wait_for_timeout(2500)


async def record_rt_login(context: BrowserContext) -> Path | None:
    """The oauth2-proxy gate: helpdesk opens through openEduSuite SSO."""
    rec = ScreenshotRecorder("rt-login", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(RT_URL + "/", wait_until="domcontentloaded")
    await page.wait_for_selector("button:has-text('Sign in')", timeout=30000)
    await page.wait_for_timeout(600)
    scope = page.locator(".box, form, main, body").first
    return await rec.capture(page, "Helpdesk sign-in via openEduSuite single sign-on", scope=scope)


async def record_rt_dashboard(context: BrowserContext) -> Path | None:
    """RT home after login: quick create + my open tickets."""
    rec = ScreenshotRecorder("rt-dashboard", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    await rt_login(page)
    VIDEO_START = time.monotonic()
    await page.goto(RT_URL + "/index.html", wait_until="networkidle")
    await page.wait_for_timeout(2000)
    scope = page.locator("#body, main").first
    return await rec.capture(page, "RT dashboard: quick create and my open tickets", scope=scope)


async def record_rt_create(context: BrowserContext) -> Path | None:
    """Create Ticket form filled (queue, requestor, subject, message).

    Deliberately NOT submitted: RT 6's htmx widget flow did not create a
    ticket under scripted submit (Requestors is a TomSelect, the editor is
    CKEditor, widgets autosave via XHR) — the docs therefore claim nothing
    beyond the verified Create button. Capture the honest filled form.
    """
    rec = ScreenshotRecorder("rt-create", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    await rt_login(page)
    VIDEO_START = time.monotonic()
    await page.goto(RT_URL + "/Ticket/Create.html", wait_until="networkidle")
    await page.wait_for_timeout(2500)
    await page.locator("select[name='Queue']").first.select_option(label="General")
    # Requestors is a TomSelect widget: use its control, commit with Enter
    await page.locator(".ts-control").first.click()
    await page.keyboard.type("testuser")
    await page.keyboard.press("Enter")
    await page.keyboard.press("Tab")
    await page.wait_for_timeout(1500)
    subj = page.locator("input[name='Subject']").first
    await subj.click()
    await subj.type("Dokumentationstest: Hilfeseite Erstellung")
    await page.locator("h1").first.click()
    await page.wait_for_timeout(2000)
    body = page.locator(".ck-editor__editable").first
    await body.click()
    await body.type("Testticket für die Dokumentation — kann geschlossen werden.")
    await page.locator("h1").first.click()
    await page.wait_for_timeout(1500)
    scope = page.locator("#body, main").first
    return await rec.capture(
        page, "Create Ticket form: queue, requestor, subject, message", scope=scope
    )


# --- Portal (home.openedusuite.org) and Files (cloud.openedusuite.org) ------
PORTAL_URL = os.environ.get("PORTAL_URL", "https://home.openedusuite.org")
CLOUD_URL = os.environ.get("CLOUD_URL", "https://cloud.openedusuite.org")


async def portal_login(page: Page) -> None:
    """Portal SSO: Anmelden -> oauth2 -> Keycloak realm login."""
    _suite_require_credentials()
    await page.goto(PORTAL_URL + "/", wait_until="domcontentloaded")
    # the portal labels the link "Anmelden" (de) or "Login" (en) depending
    # on locale detection — match either
    await page.wait_for_selector("a:has-text('Anmelden'), a:has-text('Login')", timeout=30000)
    await page.click("a:has-text('Anmelden'), a:has-text('Login')")
    await page.wait_for_selector("input[name='username']", timeout=30000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_load_state("domcontentloaded")
    # locale-proof: match the sign-out href, not its label
    await page.wait_for_selector("a[href*='oauth2/sign_out']", timeout=30000)
    await page.wait_for_timeout(4000)


async def cloud_login(page: Page) -> None:
    """OpenCloud SSO login; dismiss the old-browser banner when it shows."""
    _suite_require_credentials()
    await page.goto(CLOUD_URL + "/", wait_until="domcontentloaded")
    await page.wait_for_selector("input[name='username']", timeout=30000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_load_state("domcontentloaded")
    await page.wait_for_selector("main", timeout=30000)
    await page.wait_for_timeout(8000)
    banner = page.locator("button:has-text('I want to continue anyway') >> visible=true").first
    try:
        await banner.click(timeout=15000)
        await page.wait_for_timeout(1500)
    except Exception:
        pass  # banner absent or already gone — the app is usable either way


async def record_portal_public(context: BrowserContext) -> Path | None:
    """Portal before login: university news, weather, events."""
    rec = ScreenshotRecorder("portal-public", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(PORTAL_URL + "/", wait_until="domcontentloaded")
    await page.wait_for_selector("h1, h2", timeout=30000)
    await page.wait_for_timeout(2500)
    scope = page.locator("main, #app, body").first
    return await rec.capture(
        page, "Portal (signed out): news, weather and events of the university", scope=scope
    )


async def record_portal_apps(context: BrowserContext) -> Path | None:
    """Portal after SSO login: the app tiles of the digital workplace."""
    rec = ScreenshotRecorder("portal-apps", SCREENSHOT_DIR)
    page = await rec.start(context)
    await portal_login(page)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(PORTAL_URL + "/", wait_until="domcontentloaded")
    await page.wait_for_timeout(4000)
    scope = page.locator("main, #app, body").first
    return await rec.capture(
        page, "Portal (signed in): app tiles for mail, tickets, files and more", scope=scope
    )


async def record_cloud_files(context: BrowserContext) -> Path | None:
    """OpenCloud Personal space: All files."""
    rec = ScreenshotRecorder("cloud-files", SCREENSHOT_DIR)
    page = await rec.start(context)
    await cloud_login(page)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(
        CLOUD_URL + "/files/spaces/personal/" + SUITE_USERNAME, wait_until="domcontentloaded"
    )
    await page.wait_for_timeout(6000)
    scope = page.locator("main").first
    return await rec.capture(page, "OpenCloud Personal space: All files", scope=scope)


async def record_cloud_new(context: BrowserContext) -> Path | None:
    """OpenCloud New menu: folder, uploads, note, markdown, shortcut."""
    rec = ScreenshotRecorder("cloud-new", SCREENSHOT_DIR)
    page = await rec.start(context)
    await cloud_login(page)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(
        CLOUD_URL + "/files/spaces/personal/" + SUITE_USERNAME, wait_until="domcontentloaded"
    )
    await page.wait_for_timeout(6000)
    await page.click("button:has-text('New')")
    await page.wait_for_timeout(1500)
    scope = page.locator("[role='menu'], .oc-dropdown-modal, main").first
    return await rec.capture(
        page,
        "New menu: Folder, Files Upload, Folder Upload, Note, Markdown file, Shortcut",
        scope=scope,
    )


async def record_cloud_shares(context: BrowserContext) -> Path | None:
    """OpenCloud Shares: Files shared with me (empty state)."""
    rec = ScreenshotRecorder("cloud-shares", SCREENSHOT_DIR)
    page = await rec.start(context)
    await cloud_login(page)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(CLOUD_URL + "/files/shares/with-me", wait_until="domcontentloaded")
    await page.wait_for_timeout(7000)
    scope = page.locator("main").first
    return await rec.capture(page, "Shares: files shared with me", scope=scope)


# --- AI chat (Open WebUI), Operaton, n8n ------------------------------------
AI_URL = os.environ.get("AI_URL", "https://ai.openedusuite.org")
OPERATON_URL = os.environ.get("OPERATON_URL", "https://operaton.openedusuite.org")
N8N_URL = os.environ.get("N8N_URL", "https://n8n.openedusuite.org")


async def keycloak_sso(
    page: Page, url: str, landing: str, state: str = "visible", timeout: int = 45000
) -> None:
    """Open url, pass an oauth2-proxy gate if present, log into the
    openedusuite realm, and wait for the landing selector.

    state: "visible" (default) or "attached" — heavy SPA modals (Element's
    verification wall) render DOM text that Playwright never reports as
    visible; "attached" + a settle wait is the reliable recipe there.
    """
    _suite_require_credentials()
    await page.goto(url, wait_until="domcontentloaded")
    gate = page.locator("button:has-text('Sign in with OpenID Connect') >> visible=true")
    with contextlib.suppress(Exception):
        # no gate — direct Keycloak redirect or already signed in
        await gate.first.click(timeout=8000)
    await page.wait_for_selector("input[name='username']", timeout=30000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_selector(landing, timeout=timeout, state=state)
    if state == "attached":
        await page.wait_for_timeout(8000)  # let the SPA paint
    await page.wait_for_timeout(6000)


async def record_ai_chat(context: BrowserContext) -> Path | None:
    """Open WebUI: a real answered chat exchange (model verified live)."""
    rec = ScreenshotRecorder("ai-chat", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await keycloak_sso(page, AI_URL + "/", "[contenteditable='true'], textarea")
    await page.wait_for_timeout(3000)
    box = page.locator("[contenteditable='true'], textarea").first
    await box.click()
    await box.type("Erkläre in fünf Aufzählungspunkten, was ein Helpdesk tut.")
    await page.keyboard.press("Enter")
    # wait for the answer to render (model latency) and settle
    await page.wait_for_timeout(22000)
    # follow-up that only makes sense with context — proves the chat
    # keeps the conversation
    await box.click()
    await box.type("Nenne zu Punkt 2 ein konkretes Beispiel aus einer Universität.")
    await page.keyboard.press("Enter")
    await page.wait_for_timeout(22000)
    scope = page.locator("main, #chat, body").first
    return await rec.capture(page, "AI chat: question asked, answer received", scope=scope)


async def record_operaton_tasklist(context: BrowserContext) -> Path | None:
    """Operaton Tasklist: all tasks, create task, start process."""
    rec = ScreenshotRecorder("operaton-tasklist", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(
        page, OPERATON_URL + "/", "a:has-text('Documentation'), button:has-text('Create task')"
    )
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(OPERATON_URL + "/operaton/app/tasklist/default/", wait_until="domcontentloaded")
    await page.wait_for_timeout(7000)
    # Operaton's layout is absolutely positioned: body stays ~117px tall, so
    # a scoped shot misses everything — capture the full viewport instead.
    return await rec.capture(page, "Operaton Tasklist: tasks, create task, start process")


async def record_n8n_workflows(context: BrowserContext) -> Path | None:
    """n8n workflows overview: list with create and demo workflows."""
    rec = ScreenshotRecorder("n8n-workflows", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(page, N8N_URL + "/", "button:has-text('Create workflow'), a, h1")
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(N8N_URL + "/home/workflows", wait_until="domcontentloaded")
    await page.wait_for_timeout(7000)
    scope = page.locator("main, [class*='content'], body").first
    return await rec.capture(
        page, "n8n workflows: overview with create workflow and demo workflows", scope=scope
    )


# --- Dify (AI app builder) ---------------------------------------------------
DIFY_URL = os.environ.get("DIFY_URL", "https://dify.openedusuite.org")


async def record_dify_home(context: BrowserContext) -> Path | None:
    """Dify home: welcome, templates, and the app-builder navigation."""
    rec = ScreenshotRecorder("dify-home", SCREENSHOT_DIR)
    page = await rec.start(context)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    # dify sits behind an oauth2 start URL; the gate auto-forwards to Keycloak
    await keycloak_sso(page, DIFY_URL + "/oauth2/start", "a:has-text('Marketplace')")
    await page.wait_for_timeout(3000)
    scope = page.locator("main, body").first
    return await rec.capture(
        page, "Dify home: welcome, templates, and app-builder navigation", scope=scope
    )


async def record_cloud_create_folder(context: BrowserContext) -> Path | None:
    """OpenCloud: create a folder end-to-end (New -> Folder -> name -> Create).

    Interactive demo — replaces the former static cloud-new clip: the video
    shows the actual flow, the result screenshot shows the created folder.
    """
    rec = ScreenshotRecorder("cloud-create-folder", SCREENSHOT_DIR)
    page = await rec.start(context)
    await cloud_login(page)
    global VIDEO_START
    VIDEO_START = time.monotonic()
    await page.goto(
        CLOUD_URL + "/files/spaces/personal/" + SUITE_USERNAME, wait_until="domcontentloaded"
    )
    await page.wait_for_timeout(6000)
    await page.click("button:has-text('New')")
    await page.wait_for_timeout(1500)
    await page.locator("[role='menu'] :text('Folder')").first.click()
    await page.wait_for_timeout(2000)
    # the modal re-mounts on open (form key -v-2): the LAST modal owns the
    # live form; it also holds the E2E-encrypt checkbox — text input only
    name_input = page.locator(
        ".oc-modal input:not([type='checkbox']), [role='dialog'] input:not([type='checkbox'])"
    ).last
    for _attempt in range(3):
        await name_input.fill("Dokumentationstest")
        await name_input.press("End")
        await page.wait_for_timeout(800)
        btn = page.locator("button:has-text('Create') >> visible=true").last
        try:
            if await btn.is_enabled():
                break
        except Exception:
            pass
    # submitting via Enter works even when the button state lags behind
    await name_input.press("Enter")
    await page.wait_for_timeout(5000)
    scope = page.locator("main").first
    return await rec.capture(page, "New folder: named, created, visible in All files", scope=scope)


async def record_operaton_startprocess(context: BrowserContext) -> Path | None:
    """Start-process panel with the deployed processes (list only — starting
    one has real side effects on the system, so none is ever started)."""
    rec = ScreenshotRecorder("operaton-startprocess", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(
        page, OPERATON_URL + "/", "a:has-text('Documentation'), button:has-text('Create task')"
    )
    await page.goto(OPERATON_URL + "/operaton/app/tasklist/default/", wait_until="domcontentloaded")
    await page.wait_for_timeout(7000)
    # 'Start process' is not a <button> — plain text click on the entry
    await page.click("text=Start process")
    await page.wait_for_timeout(4000)
    return await rec.capture(page, "Start process: deployed processes to choose from")


async def record_cloud_share(context: BrowserContext) -> Path | None:
    """Share panel: right-click a folder, open Share, share-with-people and
    public-link areas. Still only — the panel itself is static."""
    rec = ScreenshotRecorder("cloud-share", SCREENSHOT_DIR)
    page = await rec.start(context)
    await cloud_login(page)
    await page.goto(
        CLOUD_URL + "/files/spaces/personal/" + SUITE_USERNAME, wait_until="domcontentloaded"
    )
    await page.wait_for_timeout(6000)
    row = page.locator("span").filter(has_text="Dokumentationstest").first
    await row.click(button="right")
    await page.wait_for_timeout(2000)
    await page.locator(":text-is('Share')").first.click()
    await page.wait_for_timeout(3000)
    scope = page.locator("main").first
    return await rec.capture(
        page, "Share panel: share with people, permanent link, public links", scope=scope
    )


async def record_n8n_editor(context: BrowserContext) -> Path | None:
    """Open a demo workflow in the editor: nodes and connections on canvas."""
    rec = ScreenshotRecorder("n8n-editor", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(page, N8N_URL + "/", "button:has-text('Create workflow'), a, h1")
    await page.goto(N8N_URL + "/home/workflows", wait_until="domcontentloaded")
    await page.wait_for_timeout(7000)
    await page.locator("text=Demo: Webhook Echo").first.click()
    await page.wait_for_timeout(6000)
    return await rec.capture(page, "Workflow editor: nodes and connections on the canvas")


# --- OpenProject / Element chat / XWiki --------------------------------------
OPENPROJECT_URL = os.environ.get("OPENPROJECT_URL", "https://openproject.openedusuite.org")
CHAT_URL = os.environ.get("CHAT_URL", "https://chat.openedusuite.org")
XWIKI_URL = os.environ.get("XWIKI_URL", "https://xwiki.openedusuite.org")


async def record_openproject_projects(context: BrowserContext) -> Path | None:
    """OpenProject: All projects table with status chips and favorites."""
    rec = ScreenshotRecorder("openproject-projects", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(page, OPENPROJECT_URL + "/", "a:has-text('All projects')")
    await page.goto(OPENPROJECT_URL + "/projects", wait_until="domcontentloaded")
    await page.wait_for_timeout(6000)
    return await rec.capture(page, "All projects: status, favorites, and the project list")


async def record_openproject_project(context: BrowserContext) -> Path | None:
    """OpenProject: the demo project overview — status, timeline, milestones."""
    rec = ScreenshotRecorder("openproject-project", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(page, OPENPROJECT_URL + "/", "a:has-text('All projects')")
    await page.goto(OPENPROJECT_URL + "/projects/demo-project", wait_until="domcontentloaded")
    await page.wait_for_timeout(6000)
    return await rec.capture(page, "Project overview: status, timeline with milestones, news")


async def record_chat_firstlogin(context: BrowserContext) -> Path | None:
    """Element chat: the first-login identity verification wall (English UI).

    Every fresh device/session hits this wall (cross-signing); it is the
    stable, reproducible surface — the room list behind it is not.
    Element follows the browser locale: the worker context is en-US, so
    the wall reads "Confirm your identity". German users get the German
    wall — captured by record_chat_firstlogin_de.
    """
    rec = ScreenshotRecorder("chat-firstlogin", SCREENSHOT_DIR)
    # the SOGo-preflight context stalls Element's SPA; a fresh en-US
    # context lands on the wall fast (server default locale is de)
    en_ctx = await context.browser.new_context(
        viewport={"width": 1280, "height": 800}, locale="en-US", ignore_https_errors=True
    )
    page = await rec.start(en_ctx)
    try:
        await keycloak_sso(
            page, CHAT_URL + "/", "text=Confirm your identity", state="attached", timeout=120000
        )
        await page.wait_for_timeout(3000)
        return await rec.capture(page, "First login: verify your identity")
    finally:
        await en_ctx.close()


async def record_chat_firstlogin_de(context: BrowserContext) -> Path | None:
    """Element wall in German: fresh de-DE context (server default is de)."""
    rec = ScreenshotRecorder("chat-firstlogin-de", SCREENSHOT_DIR)
    de_ctx = await context.browser.new_context(
        viewport={"width": 1280, "height": 800}, locale="de-DE", ignore_https_errors=True
    )
    page = await rec.start(de_ctx)
    try:
        await keycloak_sso(page, CHAT_URL + "/", "text=Bestätige deine Identität", state="attached")
        await page.wait_for_timeout(3000)
        return await rec.capture(page, "Erstanmeldung: Identität bestätigen")
    finally:
        await de_ctx.close()


async def record_xwiki_main(context: BrowserContext) -> Path | None:
    """XWiki: logged-in main page (public view + Log-in -> Keycloak SSO)."""
    rec = ScreenshotRecorder("xwiki-main", SCREENSHOT_DIR)
    page = await rec.start(context)
    await page.goto(XWIKI_URL + "/bin/view/Main/", wait_until="domcontentloaded")
    await page.wait_for_timeout(4000)
    await page.locator("a:has-text('Log-in')").first.click()
    await page.wait_for_selector("input[name='username']", timeout=40000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_selector("a:has-text('Log-in')", state="detached", timeout=40000)
    await page.wait_for_selector("a:has-text('Edit')", timeout=40000)
    await page.wait_for_timeout(5000)
    return await rec.capture(page, "XWiki main page, signed in: edit and create actions")


# --- BigBlueButton / Typst ---------------------------------------------------
BBB_URL = os.environ.get("BBB_URL", "https://bbb.openedusuite.org")
TOSS_URL = os.environ.get("TOSS_URL", "https://toss.openedusuite.org")


async def record_bbb_rooms(context: BrowserContext) -> Path | None:
    """BigBlueButton/Greenlight: your rooms after SSO. Read-only —
    sessions are never started from captures."""
    rec = ScreenshotRecorder("bbb-rooms", SCREENSHOT_DIR)
    page = await rec.start(context)
    await page.goto(BBB_URL + "/", wait_until="domcontentloaded")
    # Greenlight follows the browser locale: German 'Anmelden' or
    # English 'Sign in'; both exist twice (hidden form button + nav)
    login = (
        page.locator("button:has-text('Anmelden')")
        .or_(page.locator("button:has-text('Sign in')"))
        .filter(visible=True)
    )
    await login.first.wait_for(timeout=45000)
    await login.first.click()
    await page.wait_for_selector("input[name='username']", timeout=45000)
    await page.fill("input[name='username']", SUITE_USERNAME)
    await page.fill("input[name='password']", SUITE_PASSWORD)
    await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_selector("text=New Room", timeout=45000)
    await page.wait_for_timeout(3000)
    return await rec.capture(page, "Your rooms: new room, start, recordings")


async def record_toss_projects(context: BrowserContext) -> Path | None:
    """Typst Collaboration (toss): projects with the Create Project form."""
    rec = ScreenshotRecorder("toss-projects", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(page, TOSS_URL + "/", "text=Create Project")
    await page.wait_for_timeout(3000)
    return await rec.capture(page, "Typst projects: create a new project")


# --- Indico ------------------------------------------------------------------
INDICO_URL = os.environ.get("INDICO_URL", "https://indico.openedusuite.org")


async def record_indico_home(context: BrowserContext) -> Path | None:
    """Indico events platform: home with categories, signed in via the
    app's own 'openEduSuite SSO' button (behind the oauth2 gate).
    Read-only — events are never created from captures."""
    rec = ScreenshotRecorder("indico-home", SCREENSHOT_DIR)
    page = await rec.start(context)
    await page.goto(INDICO_URL + "/", wait_until="domcontentloaded")
    await page.wait_for_timeout(6000)
    gate = page.locator("button:has-text('Sign in with OpenID Connect') >> visible=true")
    if await gate.count():
        await gate.first.click()
        await page.wait_for_timeout(3000)
    if await page.locator("input[name='username'] >> visible=true").count():
        await page.fill("input[name='username']", SUITE_USERNAME)
        await page.fill("input[name='password']", SUITE_PASSWORD)
        await page.click("input[type='submit'], button[type='submit']")
        await page.wait_for_timeout(9000)
    # Indico follows the browser locale ('Einloggen' | 'Log in');
    # its own login dialog offers the realm as 'openEduSuite SSO'
    login = (
        page.locator("a:has-text('Einloggen')")
        .or_(page.locator("button:has-text('Einloggen')"))
        .or_(page.locator("a:has-text('Login')"))
        .or_(page.locator("button:has-text('Login')"))
        .or_(page.locator("a:has-text('Log in')"))
        .or_(page.locator("button:has-text('Log in')"))
        .filter(visible=True)
    )
    await login.first.wait_for(timeout=30000)
    await login.first.click()
    await page.wait_for_selector("text=openEduSuite SSO", timeout=20000)
    await page.locator("text=openEduSuite SSO").first.click()
    # 'Mein Profil'/'My profile' lives in a collapsed user menu in some
    # locales — the account name is the reliable logged-in marker
    await page.wait_for_selector("text=T. User", timeout=45000, state="attached")
    await page.wait_for_timeout(3000)
    return await rec.capture(page, "Indico home: categories and create event")


# --- Grist / F13 --------------------------------------------------------------
GRIST_URL = os.environ.get("GRIST_URL", "https://grist.openedusuite.org")
F13_URL = os.environ.get("F13_URL", "https://f13.openedusuite.org")


async def record_grist_home(context: BrowserContext) -> Path | None:
    """Grist sovereign data capture: home with workspaces and the
    add menu. Read-only — no documents are created.

    Fresh context (Element recipe): the SOGo-preflight context stalls
    Grist's SPA; a clean one renders instantly."""
    rec = ScreenshotRecorder("grist-home", SCREENSHOT_DIR)
    fresh = await context.browser.new_context(
        viewport={"width": 1280, "height": 800},
        ignore_https_errors=True,
        locale="de-DE",
    )
    try:
        page = await rec.start(fresh)
        await keycloak_sso(page, GRIST_URL + "/", "text=Neu hinzufügen", timeout=60000)
        await page.wait_for_timeout(3000)
        return await rec.capture(page, "Grist home: workspaces, documents, add new")
    finally:
        await fresh.close()


async def record_f13_home(context: BrowserContext) -> Path | None:
    """F13 text assistance: consent gate accepted once (account-level,
    same choice every user makes), then the welcome screen."""
    rec = ScreenshotRecorder("f13-home", SCREENSHOT_DIR)
    page = await rec.start(context)
    await keycloak_sso(page, F13_URL + "/", "text=Willkommen bei F13", timeout=60000)
    await page.wait_for_timeout(2000)
    consent = page.locator("button", has_text="Einverstanden")
    if await consent.count():
        await consent.first.click()
        await page.wait_for_timeout(4000)
    return await rec.capture(page, "F13 welcome: text assistance apps")


# --- calrs (calendar service) -------------------------------------------------
CALRS_URL = os.environ.get("CALRS_URL", "https://calendar.openedusuite.org")


async def record_calrs_login(context: BrowserContext) -> Path | None:
    """calrs calendar service: the sign-in page with both login paths.
    Anonymous — the SSO path currently ends in an account-linking
    error and email credentials are managed by administrators."""
    rec = ScreenshotRecorder("calrs-login", SCREENSHOT_DIR)
    page = await rec.start(context)
    await page.goto(CALRS_URL + "/auth/login", wait_until="domcontentloaded")
    await page.wait_for_selector("text=Sign in with SSO", timeout=30000)
    await page.wait_for_timeout(3000)
    return await rec.capture(page, "calrs sign-in: SSO or email")


# --- calrs booking pages ------------------------------------------------------
CALRS_BOOK_URL = os.environ.get("CALRS_BOOK_URL", "https://calendar.openedusuite.org/u/testuser/vc")


async def record_calrs_booking(context: BrowserContext) -> Path | None:
    """calrs public booking page (Buchungstyp 'Video Consultation' on
    testuser's account): slot picker, no login needed."""
    rec = ScreenshotRecorder("calrs-booking", SCREENSHOT_DIR)
    page = await rec.start(context)
    await page.goto(CALRS_BOOK_URL, wait_until="domcontentloaded")
    await page.wait_for_selector("text=Video Consultation", timeout=30000)
    await page.wait_for_timeout(4000)
    return await rec.capture(page, "calrs public booking page: pick a slot")


async def record_calrs_dashboard(context: BrowserContext) -> Path | None:
    """calrs dashboard after SSO (subject re-pin healed the account link):
    Overview / Event Types / Bookings / Teams."""
    rec = ScreenshotRecorder("calrs-dashboard", SCREENSHOT_DIR)
    page = await rec.start(context)
    await page.goto("https://calendar.openedusuite.org/", wait_until="domcontentloaded")
    await page.wait_for_timeout(6000)
    await page.locator("text=Sign in with SSO >> visible=true").first.click()
    await page.wait_for_timeout(4000)
    if await page.locator("input[name='username'] >> visible=true").count():
        await page.fill("input[name='username']", SUITE_USERNAME)
        await page.fill("input[name='password']", SUITE_PASSWORD)
        await page.click("input[type='submit'], button[type='submit']")
    await page.wait_for_selector("text=Event Types", timeout=45000)
    await page.wait_for_timeout(3000)
    return await rec.capture(page, "calrs dashboard: overview after SSO login")
