---
title: "Subscribe to an iCal Feed"
description: "Import external calendars (holidays, team calendars) into SOGo 5"
sidebar_label: "Subscribe to an iCal Feed"
---

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Subscribe to an iCal Feed" description="Import external calendars (holidays, team calendars) into SOGo 5. Step-by-step tutorial covers subscribing to iCal feeds and CalDAV endpoints." keywords="SOGo 5, iCal, subscribe, calendar feed, CalDAV, external calendar" />

# Subscribe to an iCal Feed

Import external calendars into your SOGo 5 calendar — public holidays,
team calendars, or any `.ics` feed available online.

## Prerequisites

- A SOGo 5 account with valid credentials
- You are logged into SOGo 5
- A URL to an iCal feed (`.ics` file or CalDAV endpoint)

## Step-by-Step Instructions

### Step 1: Find an iCal Feed URL

You need the web address (URL) of an iCal feed. Common examples:

| Source | Example URL |
|:-------|:------------|
| Public holidays | `https://calendar.google.com/calendar/ical/.../basic.ics` |
| Team calendar | `https://teamup.com/.../events.ics` |
| Shared SOGo 5 calendar | `https://sogo.example.com/SOGo/dav/username/calendar/shared/` |

### Step 2: Open Calendar Settings

1. Click **Calendar** in the top navigation bar
2. Locate the calendar list
3. Click the **three-dot menu** (⋯) next to the calendar section header
4. Select **Subscribe to URL**

![Subscribing to an iCal feed](./assets/calendar-subscribe.png)

### Step 3: Enter the Feed URL

In the subscription dialog:

1. **URL:** Paste the iCal feed URL
2. **Name:** Enter a display name (e.g., "German Holidays")
3. **Color:** Choose a calendar color for visibility

![Subscribe to iCal feed dialog](./assets/calendar-subscribe.png)

### Step 4: Configure Sync Options

| Option | Description |
|:-------|:------------|
| **Refresh interval** | How often to check for updates (every hour, daily, etc.) |
| **Remove reminders** | Strip alarm information from external events |
| **Remove attachments** | Don't download external file attachments |

Recommended defaults: Refresh **daily**, remove reminders (external
calendars often have irrelevant alarms).

### Step 5: Save the Subscription

Click **Subscribe** or **OK**. The calendar appears in your calendar
list with a subscription icon 📡.

## Managing Subscriptions

### View Subscribed Events

Subscribed calendars work like your own — events appear in the
calendar view. You can toggle visibility by checking/unchecking
the calendar in the list.

### Refresh Manually

Open the **three-dot menu** (⋯) next to the subscribed calendar → **Refresh** to fetch the
latest data immediately.

### Edit Subscription Properties

Open the **three-dot menu** (⋯) next to the calendar → **Properties**:
- Change the display name or color
- Update the feed URL
- Adjust refresh interval

### Unsubscribe

Open the **three-dot menu** (⋯) next to the calendar → **Unsubscribe** or **Delete**.
The calendar is removed from your view. The source is unaffected.

## Troubleshooting

### "Invalid calendar URL"

- Verify the URL is accessible (try opening it in a browser)
- The URL must return valid iCalendar (`.ics`) data
- Some public feeds require authentication

### Calendar not updating

- Check the refresh interval setting
- Manually refresh: open the **three-dot menu** (⋯) → **Refresh**
- The feed provider may have changed the URL

### Events have wrong times

- SOGo 5 converts all dates to your configured timezone
- Check your timezone in **Settings** → **General** → **Timezone**
- Some iCal feeds don't include timezone info — these default to UTC

## Conclusion

iCal subscriptions let you overlay external calendars onto your
SOGo 5 view — perfect for public holidays, team schedules, and
third-party calendar feeds.

## Accessibility

### Keyboard Navigation

SOGo 5 supports full keyboard navigation for subscribing to calendars.

| Action | Keyboard Shortcut | Notes |
|--------|--------------------------------------|------------------------------|
| Open Calendar module | `Tab` to Calendars, then `Enter` | From any module |
| Open Web Calendar | `Tab` to **Web Calendar**, `Enter` | Sits directly on the calendar surface |
| Enter the feed URL | `Tab` to the URL field, paste | Full address of the `.ics` feed |
| Confirm subscription | `Enter` | The calendar appears in the list |

### Screen Reader Workflow

**Subscribing to External Calendar**

**Step 1: Navigate to Calendar Module**
1. `Tab` to the Calendars module button, then `Enter`
2. You should hear: "Calendar, module heading"

**Step 2: Open Web Calendar**
1. `Tab` to the **Web Calendar** control
2. Press `Enter`

**Step 3: Subscribe to the Feed**
1. `Tab` to the URL field
2. Paste the calendar URL
3. Press `Enter` to confirm

![Subscribing via Web Calendar](./assets/calendar-subscribe.png)

4. You should hear the calendar was added

**Step 4: Verify**
1. `Tab` through the calendar list
2. The subscribed calendar appears there


### High Contrast Mode

SOGo 5's dark mode and high contrast mode work with all sections described above. Toggle via: three-dot menu (⋯) → General → Theme → Dark/High Contrast.

- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.
