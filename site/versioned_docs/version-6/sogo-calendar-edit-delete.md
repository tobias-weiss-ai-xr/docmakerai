---
title: "Edit & Delete Calendar Events"
description: "Modify or remove existing events in the SOGo 6 calendar"
sidebar_label: "Edit & Delete Events"
---

import VideoFallback from '@site/src/components/VideoFallback';

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Edit & Delete Calendar Events" description="Step-by-step tutorial to modify or remove existing events in the SOGo 6 calendar" keywords={["calendar", "editing", "deleting", "events", "modification"]} />

# Edit & Delete Calendar Events

Learn how to modify event details or remove events from your SOGo 6 calendar.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6
- At least one existing event in your calendar

## Part 1: Edit an Existing Event

### Step 1: Select the Event

Click on any event in the calendar to open its details.

![Editing and deleting a calendar event](./assets/calendar-edit-delete.png)

<VideoFallback
  srcMp4="/docmakerai/clips/calendar-edit-delete.mp4"
  poster="/docmakerai/clips/calendar-edit-delete.png"
  captions="/docmakerai/clips/calendar-edit-delete.vtt"
  captionsLang="en"
  alt="Short clip: opening an event's context menu and deleting it in SOGo 6"
  width="640"
  height="400"
/>

### Step 2: Modify Event Details

The event editor allows you to change:

| Field | Description |
|-------|-------------|
| **Title** | Change the event name |
| **Location** | Update the venue or room |
| **Start / End** | Adjust the date and time |
| **Calendar** | Move the event to a different calendar |
| **Category** | Change the color category |
| **Description** | Add or edit notes about the event |

To edit an event:

1. Click inside any editable field
2. Make your changes
3. Click **Save** to apply them

### Step 3: Edit Recurring Events

If the event is part of a recurring series, you will be asked:

| Option | Effect |
|--------|--------|
| **This event only** | Changes only this individual event |
| **All events in the series** | Changes every instance of the series |

Select the option that matches your intent.

## Part 2: Delete an Event

### Step 1: Open the Event

Click the event you want to delete to view its details.

### Step 2: Delete the Event

1. Click the **Delete** button in the event editor
2. Confirm the deletion when prompted

For recurring events, you will be asked:

| Option | Effect |
|--------|--------|
| **Delete this event only** | Deletes only this individual event |
| **Delete all events in the series** | Deletes every instance of the series |

:::warning
Deletion cannot be undone. Consider this before permanently removing events.
:::

## Troubleshooting

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| Cannot edit an event | Read-only calendar (shared by another user) | Check the calendar's color — grey usually means read-only |
| Delete button not visible | Insufficient permissions on shared calendar | Ask the calendar owner to grant delete permissions |
| Changes lost after saving | Session timeout | Log out and back in, then retry the edit |
## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for editing and deleting calendar events.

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
