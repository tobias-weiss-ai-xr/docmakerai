---
title: "Share a Calendar"
description: "Share your SOGo 6 calendar with colleagues and set permissions"
sidebar_label: "Share a Calendar"
---

import PageSEO from '@site/src/components/PageSEO';
import VideoFallback from '@site/src/components/VideoFallback';

<PageSEO title="Share a Calendar" description="Step-by-step tutorial to share your SOGo 6 calendar with colleagues and set permissions" keywords={["calendar sharing", "permissions", "collaboration", "delegation", "access control"]} />

# Share a Calendar

This tutorial explains how to share your SOGo 6 calendar with other users
and control what they can see or do.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6
- You have at least one calendar (your default calendar carries the account abbreviation assigned by the university computing center)

## Step-by-Step Instructions

### Step 1: Open the Sharing Dialog

1. Click **Calendar** in the top navigation bar
2. In the calendar list, click the **three-dot menu** (⋯) next to the calendar you want to share
3. Select **Sharing Settings** — the calendar's own menu, not the toolbar

![The Calendar Sharing dialog with the permission levels](./assets/calendar-share.png)

<VideoFallback
  srcMp4="/docmakerai/clips/calendar-share.mp4"
  poster="/docmakerai/clips/calendar-share.png"
  captions="/docmakerai/clips/calendar-share.vtt"
  alt="Short clip: opening the Sharing Settings dialog of a calendar in SOGo 6"
  width="640"
  height="400"
/>

Note: Your default calendar is not named "Personal" — it carries the account abbreviation assigned individually by the university computing center.

### Step 2: Enter the Person

In the **Calendar Sharing** dialog, enter the person who should receive the share
in the search field under **Add User**:

1. Start typing the person's name or email address
2. Select them from the auto-complete list

### Step 3: Set the Permission

Choose the permission for the person you added from the permission list —
**No Access**, **View Date/Time**, **View All Details** (default), **Respond**,
**Modify Own Events** or **Modify All**. For team collaboration, a permission
that allows viewing as well as creating and editing events (**Modify All**) is
usually sufficient.

### Step 4: Confirm the Share

Click **Share** to add the person. They appear in the **Shared with** list, and
can now access your calendar according to the permission you set. Close the
dialog with **Close**.

### Step 5: Verify (Optional)

To verify the share is working:

1. Open a **private/incognito browser window**
2. Log in as the user you shared with
3. Open the Calendar module
4. Check that your shared calendar appears in their calendar list

## Sharing via CalDAV (Advanced)

If you use a CalDAV client (Thunderbird, macOS Calendar, iOS):

1. Open your CalDAV client
2. Add a new calendar with the URL:
   ```
   https://your-sogo-instance/SOGo/dav/your-username/calendar/personal/
   ```
3. Enter your SOGo 6 credentials
4. The calendar will sync automatically

Shared calendars will appear under the same CalDAV endpoint for users
who have been granted access.

## Remove or Change Sharing

Open the **three-dot menu** (⋯) next to the calendar again and select **Sharing Settings**:

- **Change:** adjust the person's permission
- **Remove:** delete the person's entry from the sharing list
- Save your change afterwards

## Conclusion

You have successfully shared your calendar. Shared calendars are a great
way to coordinate team schedules, plan meetings, and keep everyone
on the same page.

## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for calendar sharing features.

| Action | Keyboard Shortcut | Notes |
|--------|----------------------------------|---------------------------|
| Open Calendar module | `Tab` to Calendars, then `Enter` | From any module |
| Select a calendar | `Tab` then `Up`/`Down` | In the calendar list |
| Open the three-dot menu (⋯) | `Tab` then `Enter` | Next to the selected calendar |
| Choose **Sharing Settings** | Arrow keys, then `Enter` | Opens the sharing dialog |
| Enter the person | `Tab` to the input field, type | Autocomplete suggests users |
| Set the permission | `Tab` to the permission control | Choose view-only or editing |
| Confirm the share | `Tab` to **Share**, then `Enter` | Applies the share |
| Close the dialog | `Escape` | Returns to calendar view |

### Screen Reader Workflow

**Sharing a Calendar: Adding a Colleague with Modify Permission**

**Step 1: Open Calendar Module**
- `Tab` to the Calendars module button, then `Enter`
- You should hear: "Calendar, module heading"

**Step 2: Open the Sharing Dialog**
- Press `Tab` to navigate the calendar list
- Use `Up`/`Down` arrow keys to select the desired calendar
- Press `Tab` to the three-dot menu (⋯) next to it, `Enter` to open
- Arrow keys to "Sharing Settings", `Enter`

![The sharing dialog](./assets/calendar-share.png)

**Step 3: Enter the Person**
- Press `Tab` to the input field
- Start typing the colleague's name or email
- You should hear: "Edit, autocomplete, suggestions available"
- Use `Down` arrow to navigate suggestions, `Enter` to select

**Step 4: Set the Permission**
- Press `Tab` to the permission control
- Choose view-only or editing for the person
- You should hear the selected option

**Step 5: Confirm and Save**
- Press `Tab` to reach the Save button
- Press `Enter` to apply the share
- You should hear: "Saved successfully" or similar confirmation

**Step 6: Verify (Optional)**
- Open a private/incognito browser window
- Log in as the shared user
- Open Calendar module
- The shared calendar appears in their list with your name

**Common Screen Reader Announcements:**

| Announcement | Meaning | Action |
|-------------------------------|----------------------|-----------------|
| "Calendar, module heading" | Calendar list is loaded | Begin navigation to the sharing dialog |
| "Sharing Settings, menu item" | Sharing dialog is opening | Proceed to enter the person |
| "Edit, autocomplete, suggestions available" | User search field is active | Type colleague's name and select from list |
| "Modify, selected" | Permission level is set | Confirm or change the level |
| "Saved successfully" | Share has been applied | Share is active — inform the user |
| "User already has access" | Duplicate share attempt | Change permission level or remove and re-add |
| "Invalid user" | User not found in SOGo | Check spelling or full email address |


- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.

- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.
