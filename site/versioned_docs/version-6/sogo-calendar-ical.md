---
title: "Calendar — Import & Export (iCal)"
description: "Import and export calendars using iCal (.ics) format in SOGo 6"
sidebar_label: "Import & Export (iCal)"
---

import PageSEO from '@site/src/components/PageSEO';
import VideoFallback from '@site/src/components/VideoFallback';

<PageSEO title="Calendar — Import & Export (iCal)" description="Step-by-step tutorial to import and export calendars using iCal (.ics) format in SOGo 6" keywords={["ical", "import", "export", "ics", "calendar sharing"]} />

# Calendar — Import & Export (iCal)

Share your calendar with others by exporting it as an iCal file, or import calendars from other applications into SOGo.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6

## Step-by-Step Instructions

### Step 1: Open the Calendar Module

In the sidebar navigation on the left, click **Calendar** to open the calendar view.

### Step 2: Open the Calendar's Three-Dot Menu

Click the **three-dot menu** (⋯) next to the calendar in the calendar list —
each calendar has its own menu with the link, import and export actions.

![The three-dot menu of a calendar with the Get Calendar Link, Import Calendar and Export Calendar actions](./assets/calendar-ical.png)

<VideoFallback
  srcMp4="/docmakerai/clips/calendar-ical.mp4"
  poster="/docmakerai/clips/calendar-ical.png"
  captions="/docmakerai/clips/calendar-ical.vtt"
  alt="Short clip: opening the three-dot menu of a calendar in SOGo 6"
  width="640"
  height="400"
/>

### Step 3: Export Your Calendar

1. Choose **Export Calendar** in the calendar's three-dot menu
2. The calendar is downloaded as an `.ics` (iCal) file

### Step 4: Import a Calendar

1. Choose **Import Calendar** in the three-dot menu of the target calendar
2. Click **Choose .ics file** and select the file you want to import
3. Click **Import Calendar** to start the import

:::info
iCal (`.ics`) is a standard calendar file format supported by most calendar applications including Google Calendar, Microsoft Outlook, and Apple Calendar.
:::

## Import Options

The import dialog has no options to configure: the events from the chosen
`.ics` file are imported into the calendar whose menu you used.

:::warning
Importing a calendar with hundreds of events may take several minutes. Do not close the page while the import is processing.
:::

## Sharing via iCal

To subscribe to your calendar from another application (e.g., on your phone), you need the calendar URL:

1. Open the **three-dot menu** (⋯) of the desired calendar
2. Choose **Get Calendar Link** — the dialog shows the subscription URL (it is not in the export dialog)
3. Share the URL with others; they can use it to subscribe to your calendar in their own application

## Troubleshooting

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| Import Calendar not visible | You opened the wrong menu | Use the three-dot menu (⋯) of a calendar in the calendar list — not the toolbar |
 | Import fails | Invalid `.ics` file format | Verify the file opens in a calendar application first |
| Export file is empty | Calendar has no events | Add events to the calendar before exporting |
## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for importing and exporting calendars.

| Action | Keyboard Shortcut | Notes |
|--------|--------------------------------------|------------------------------|
| Navigate modules | `Tab` / `Shift+Tab` | Cycles through sections |
| Select/activate | `Enter` or `Space` | Activate button or link |
| Cancel/close | `Escape` | Cancel current action |
| Navigate lists | `Arrow keys` | Move through items |

**Screen Reader Navigation Order:**
1. Sidebar navigation → `Tab` to enter
2. Module content → `Arrow keys` to navigate
3. Action buttons → `Space` or `Enter` to activate
4. Forms → `Tab` between fields, arrows for dropdowns

### High Contrast Mode

SOGo supports high contrast and dark mode. Toggle via user preferences or use browser/OS-level accessibility settings:
- **Windows:** `Win+Ctrl+C` toggles high contrast
- **macOS:** System Preferences → Accessibility → Display → Increase contrast
- **Browser Extensions:** Dark Reader, High Contrast (Chrome)


- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.
