---
title: "Gap Analysis"
description: "Audit of missing assets, orphaned files, and SOGo 6 UI differences in the published SOGo 6 documentation"
sidebar_label: "Gap Analysis"
---

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Gap Analysis" description="Audit of missing assets, orphaned files, and SOGo 6 UI differences in the published SOGo 6 documentation" keywords="SOGo 6, gap analysis, documentation audit, assets, features" />

# Gap Analysis — SOGo 6 Documentation

> **Last audit:** 2026-12-31
> **Scope:** `site/versioned_docs/version-6/` (English), `site/i18n/de/docusaurus-plugin-content-docs/version-6/` (German), both `assets/` folders, and `site/static/clips/`
> **Method:** automated asset and clip cross-referencing plus a scripted live-session audit of the SOGo 6 demo at `https://demov6.sogo.nu/` (demo/demo)

---

## 1. Asset Reference Audit (✅ CLEAN)

Every screenshot reference in both version-6 trees resolves to a real file, and every shipped asset is referenced by at least one doc.

| Tree | Assets on disk | Referenced from docs | Missing | Orphaned |
|---|---|---|---|---|
| `versioned_docs/version-6/` (EN) | 29 | 29 | 0 | 0 |
| `i18n/de/…/version-6/` (DE) | 18 | 18 | 0 | 0 |

The DE tree ships fewer screenshots by design: its pages embed the shared clips from `site/static/clips/` and keep only the step screenshots that differ from the EN captures.

## 2. Clip Reference Audit (✅ CLEAN)

| Check | Result |
|---|---|
| `VideoFallback` embeds in the two version-6 trees | 40 |
| Clips (`srcMp4`) and posters (`poster`) referenced by version-6 pages | 24 + 24 — all present in `site/static/clips/` |
| Broken clip references | 0 |
| Clips without a captions track | 0 (WebVTT gate: scripts/check_vtt_captions.py) |

The captions ratchet in `scripts/tests/test_docs_quality.py` (`_VIDEOS_WITHOUT_CAPTIONS`) is now empty and the gate is strict: every published clip embed must carry a WebVTT track, enforced by `scripts/check_vtt_captions.py`.

## 3. Live UI Audit (2026-12-31) — findings and fixes

Audited with a scripted browser session (Playwright/Chromium) against the live SOGo 6 demo, logged in as demo/demo. Everything below was read from the running UI, not from memory or older captures.

### 3.1 Verified on the live demo

| Area | Verified behaviour |
|---|---|
| Entry URL | `https://demov6.sogo.nu/` redirects to the localized app at `/en`; the legacy `/SOGo/` path ends in a 404 |
| Login | Two-step form — email address, language selector and **Next**, then password, **Remember me** and **Log in** |
| Avatar menu (top right) | Theme (Dark/Light/Auto), **Profile**, **Security**, settings entries **General**, **Calendar**, **Address books**, **Email**, and **Logout** |
| Three-dot menu (⋯) | Create actions only — **Create Event**, **New contact**, **New task** |
| Module bar | **Mail**, **Address Books**, **Calendars**, **Tasks** as tabs under the header |
| Right widget rail | Mini widgets for Calendar, Address Book, Tasks and Notes |
| Settings pages | **General**, **Calendar**, **Address books**, **Email**, **Profile** (identities and signatures), **Security** (password change, two-factor authentication) — each settings form ends with **Reset** and **Save** |
| Tasks module | Available on the demo, with sample tasks |
| Logout | Ends the session and returns to the login page; afterwards only the email step is shown |

### 3.2 Gaps found and fixed in this round (✅ FIXED)

| Document | Stale claim before the audit | Fix (applied to the EN page and its DE mirror) |
|---|---|---|
| `sogo-login.md` | Example URL `https://demov6.sogo.nu/SOGo/` (dead on the live demo) | Example URL is now `https://demov6.sogo.nu/` |
| `sogo-login.md` | One-step login: username and password on a single form with a **Login** button | Two-step login documented: email address, **Next**, then password and **Log in** |
| `sogo-login.md` | Preferences open via the three-dot menu (⋯) | Preferences open via the avatar menu; the three-dot menu only creates events, contacts and tasks |
| `sogo-login.md` | Module names **Calendar** and **Contacts** | Live labels **Calendars** and **Address Books** |
| `sogo-preferences.md` | Three-dot menu opens the settings page; a **Notifications** tab and a **First Day of Week** setting | Settings open via the avatar menu; the General table lists the live fields (language, time zone, date and time styles, default view, notifications) |
| `sogo-spec-auth-session.md` | Default URL `https://demov6.sogo.nu/SOGo/` in two pipeline tables | Corrected to `https://demov6.sogo.nu/` |

### 3.3 Demo-instance limitations (verified, already documented on the affected pages)

- The avatar menu shows a **Delegate** entry, but it is disabled on the demo — see `sogo-delegation.md`
- The contacts list failed to load in the audited demo session ("Could not load contacts"); the contacts docs show the workflow as captured on the dedicated SOGo 6 test stack
- Resource accounts are not provisioned on the demo — see `sogo-resource-booking.md`
- The shipped login capture shows a Passkey option; this depends on the instance configuration and the demov6 demo currently shows only the email step

---

## 4. Documentation Inventory (Final State)

### 26 Tutorial Pages

| Area | Docs | Features Covered |
|---|---|---|
| Core | `sogo-login.md`, `sogo-logout.md`, `sogo-password-change.md`, `sogo-preferences.md` | Login flow, logout via avatar menu, password change and two-factor authentication, settings |
| Calendar | `sogo-calendar-create-event.md`, `sogo-calendar-recurring.md`, `sogo-calendar-views.md`, `sogo-calendar-edit-delete.md`, `sogo-calendar-ical.md`, `sogo-calendar-share.md`, `sogo-calendar-subscribe.md`, `sogo-calendar-freebusy.md` | Event creation, recurrence, view switching, edit/delete, iCal import/export, sharing, subscribing, free/busy |
| Contacts | `sogo-contacts-add.md`, `sogo-contacts-edit-delete.md`, `sogo-contacts-import-export.md` | Contact form, editing, vCard import/export |
| Mail | `sogo-mail-read.md`, `sogo-mail-compose.md`, `sogo-mail-reply-forward-delete.md`, `sogo-mail-folder-management.md`, `sogo-mail-folders-filters.md`, `sogo-mail-signatures.md`, `sogo-vacation.md` | Reading, composing, reply/forward/delete, folders, filters, signatures, vacation auto-reply |
| Tools | `sogo-global-search.md`, `sogo-delegation.md`, `sogo-tasks.md`, `sogo-resource-booking.md` | Global search, delegation, tasks, resource booking |

Five `sogo-spec-*.md` pages document the capture-pipeline scenarios behind these tutorials.

### Quality Notes

- **Consistent format**: all tutorials follow the same template (front matter, intro, prerequisites, steps with visuals, accessibility section, troubleshooting table)
- **Captures**: 18 workflows were re-captured live from the SOGo 6 test stack; step screenshots and clips are wired in both trees
- **Advanced features**: delegation, tasks and resource booking carry infrastructure notes where the demo cannot show the full flow

---

## 5. Gap Closure History (2026-06 rounds)

The first audit rounds (2026-06-16) closed 15 known gaps: 14 missing step screenshots were re-captured, docs for logout, preferences, calendar editing and view switching, iCal and contacts import/export, global search, mail reading, reply/forward/delete, folder management, filters, signatures, password change, delegation, tasks and resource booking were written, and 10 orphaned GIF/PNG files were removed from the German tree. That work is now part of the published tree; the sections above reflect the 2026-12-31 re-audit.

## 6. Open Items

| Priority | Item | Status |
|---|---|---|
| P1 | WebVTT captions for the 19 listed clips | ✅ Done — every published clip embed carries a WebVTT track, enforced by scripts/check_vtt_captions.py |
| P3 | Multi-step annotated captures for the calendar-create-event workflow | 🟡 Planned |
| P3 | Re-run this live audit after the next SOGo 6 UI update | 🟡 Recurring |

**Summary:** The version-6 trees are asset-clean (0 missing, 0 orphaned, 0 broken clip references). The 2026-12-31 live audit against demov6.sogo.nu surfaced six stale UI claims across three docs (plus DE mirrors); all were fixed in this round. Remaining work is the planned multi-step captures.

## Accessibility

### Keyboard Navigation

Verified on the live demo (2026-12-31): SOGo 6 has no application keyboard shortcuts. The reliable keys are `Tab` (move focus), `Enter` (activate), `Escape` (close dialogs and menus) and the native arrow keys inside dropdowns and lists.

| Goal | How to reach it |
|---|---|
| Switch the module | `Tab` (repeat as needed) until you hear the module button, for example "Calendars, button", then `Enter` |
| Open a menu (create menu or avatar menu) | `Tab` to the button, `Enter` to open it, arrow keys to move between items, `Enter` activates |
| Leave a dialog or menu | `Escape` — the dialog closes and your input is kept |

### Screen Reader Navigation Order

1. Top bar with search and the avatar button at the far right
2. Module bar with Mail, Address Books, Calendars and Tasks
3. Module content — folder list, list view and main pane
4. Dialogs and menus open on top of the current view

A reliable entry point is `Ctrl+Home` (German keyboards: `Strg+Pos1`) to jump to the top of the page, then explore it with `Tab`.

### High Contrast Mode

SOGo 6 currently does not have built-in high contrast mode. Browser/OS-level alternatives:
- **Windows:** `Win+Ctrl+C` toggles high contrast
- **macOS:** System Preferences → Accessibility → Display → Increase contrast
- **Browser Extensions:** Dark Reader, High Contrast (Chrome)

- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.
