---
title: "Getting Started with SOGo 6"
description: "Get started with SOGo 6 — log in, navigate the interface, find preferences, and use the green Save button"
sidebar_label: "Getting Started"
---

import PageSEO from '@site/src/components/PageSEO';
import VideoFallback from '@site/src/components/VideoFallback';

<PageSEO title="Getting Started with SOGo 6" description="Get started with SOGo 6 — log in, navigate the interface, find preferences, and use the green Save button" keywords={["getting started", "login", "interface", "preferences", "save button", "SOGo 6"]} />

# Getting Started with SOGo 6

Welcome! This page helps you get familiar with the SOGo 6 interface so you can start working right away.

## Logging In

Open your browser and enter your SOGo 6 instance URL (the public demo lives at `https://demov6.sogo.nu/`). The login is a **two-step form**:

1. Enter your **email address**, choose the interface language if needed, and click **Next**
2. Enter your **password**, optionally toggle **Remember me**, and click **Log in**

After successful authentication you land in your **Mail** inbox. The public demo shows a "Demo Version" banner — click **Got it** to dismiss it.

## Understanding the Interface

Once logged in, the SOGo interface is divided into four main areas:

- **Top bar** — search, advanced search and your **avatar** (top right: theme, profile, settings, logout).
- **Module bar** — click to switch between **Mail**, **Address Books**, **Calendars**, and **Tasks**.
- **Create button** — **New message** in Mail, with a **three-dot menu** (⋯) next to it that creates an event, a contact, or a task from any module.
- **Main content area** — the active module's folder list, list view, and reading pane, plus a right-hand rail with mini widgets (Calendar, Address Book, Tasks, Notes).

![The SOGo 6 login page with the email field, language selector and Passkey option](./assets/login-page.png)

<VideoFallback
  srcMp4="/docmakerai/clips/login-page.mp4"
  poster="/docmakerai/clips/login-page.png"
  captions="/docmakerai/clips/login-page.vtt"
  alt="Short clip: entering the email address on the SOGo 6 login page"
  width="640"
  height="400"
/>

## Preferences (avatar menu)

Click your **avatar** in the top-right corner and choose **Profile**, **Security**, **General**, **Calendar**, **Address books**, or **Email** to open that settings area. There you can configure language, time zone, date and time formats, notifications, signatures, and more.

The **three-dot menu** (⋯) next to the create button is not for settings — it creates new items from any module: **Create Event**, **New contact**, **New task**.

:::warning[Use the Green Save Button]

Always click the **green Save** button to confirm your changes. Preferences are **not** saved automatically — if you navigate away without clicking Save, your changes will be lost.

:::

## Logging Out

Click your **avatar** in the top-right corner of the top bar and select **Logout** to end your session. You are returned to the login page, which then shows only the email step. See [Logout](./sogo-logout) for details.

## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for login.

| Action | Keyboard Shortcut | Notes |
|--------|----------------------------------|---------------------------|
| Move to the email field | Press `Tab` (repeat as needed) until you hear the email field announced — it is usually the first field of the form |
| Open the language selector | `Tab` to the language button, `Enter` to open, arrow keys to choose |
| Continue to the password step | `Tab` to **Next**, then `Enter` |
| Move to the password field | `Tab` after the email step |
| Toggle "Remember me" | `Tab` to the checkbox, `Space` to toggle |
| Submit login form | `Enter` on the password field or on the **Log in** button |

The form is verified live in two steps: the first screen offers the email field, the language selector, and a **Next** button; the second screen shows the chosen address, the password field with a show-password toggle, the **Remember me** checkbox, and the **Log in** button. `Escape` first reaches the screen reader's focus mode and does not clear the form — your input is kept.
> **NVDA note:** NVDA starts in *browse mode* (reading mode). Form fields
> switch it to *focus mode* automatically; `NVDA+Space` toggles manually. To
> jump between headings, press `h` (browse mode only). All other tips on this
> page apply to any current screen reader.

### Screen Reader Workflow


1. Whether the screen reader reads the page after it loads depends on its settings. A reliable start: press `Ctrl+Home` to jump to the top of the page, then explore it step by step by navigating with `Tab`
2. `Tab` (repeat as needed) to the email field — announced as an edit field for your email address
3. Enter your email address
4. `Tab` to **Next** and press `Enter`
5. `Tab` to the password field — "Password, edit, blank"
6. Enter your password
7. `Tab` to the "Remember me" checkbox — announced as a checkbox, e.g. "…, checkbox, not checked"; depending on the instance its accessible name may differ from the visible label
8. `Space` to toggle if desired
9. `Tab` to the **Log in** button and press `Enter`

### High Contrast Mode

SOGo 6 currently does not have built-in high contrast mode. Browser/OS-level alternatives:
- **Windows:** `Win+Ctrl+C` toggles high contrast
- **macOS:** System Preferences → Accessibility → Display → Increase contrast
- **Browser Extensions:** Dark Reader, High Contrast (Chrome)
