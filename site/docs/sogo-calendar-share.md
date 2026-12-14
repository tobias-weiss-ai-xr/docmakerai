---
title: "Share a Calendar"
description: "Share your SOGo 5 calendar with colleagues and set permissions"
sidebar_label: "Share a Calendar"
---

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Share a Calendar" description="Share your SOGo 5 calendar with colleagues and set permissions. Step-by-step tutorial covers calendar sharing and access control." keywords="SOGo 5, calendar, share, permissions, collaborate" />

# Share a Calendar

This tutorial explains how to share your SOGo 5 calendar with other users
and control what they can see or do.

## Prerequisites

- A SOGo 5 account with valid credentials
- You are logged into SOGo 5
- You have at least one calendar (e.g., the default "Personal" calendar)

## Step-by-Step Instructions

### Step 1: Open Calendar Settings

1. In the sidebar navigation, click **Calendar**
2. In the top toolbar, click the **gear icon** ⚙ (Settings)
3. Select **Calendar** from the settings menu

Alternatively, open the **three-dot menu** (⋯) next to the calendar name
and select **Properties** or **Sharing**.

### Step 2: Choose a Calendar to Share

![Calendar sharing options](./assets/calendar-share.png)

In the calendar list, you will see all your calendars:

- **Personal** — Your default calendar
- Any additional calendars you have created

Select the calendar you want to share.

### Step 3: Add a User

1. In the **Permissions** or **Sharing** tab, click **Add User**
2. Start typing the person's name or email address
3. Select them from the auto-complete list

### Step 4: Set Permission Level

Choose what the user can do:

| Permission | Can View | Can Create/Edit | Can Delete | Can Share |
|:-------------------------------------------------|:---------------------------------------|:-----------------------------------------------------|:------------------------------------------|:----------------------------------------------|
| **Free/Busy** | ✅ Time slots only | ❌ | ❌ | ❌ |
| **View (read-only)** | ✅ All details | ❌ | ❌ | ❌ |
| **View + Respond** | ✅ All details | ❌ | ❌ | ❌ |
| **Modify** | ✅ All details | ✅ Own events | ✅ Own events | ❌ |
| **Modify All** | ✅ All details | ✅ Any event | ✅ Any event | ❌ |
| **Admin** | ✅ All details | ✅ Any event | ✅ Any event | ✅ Can add others |

**Recommended for most cases:** **Modify** allows a colleague to create
and edit events in your calendar.

![Step 4: Set permissions for calendar sharing](./assets/calendar-share.png)

### Step 5: Confirm the Share

Click **OK** or **Save** to apply the permission. The user will now be
able to access your calendar according to the permission level you set.

### Step 6: Verify (Optional)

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
3. Enter your SOGo 5 credentials
4. The calendar will sync automatically

Shared calendars will appear under the same CalDAV endpoint for users
who have been granted access.

## Remove or Change Sharing

To revoke or change access later:

1. Go to **Calendar Settings** → **Permissions**
2. Find the user in the list
3. To change: select a different permission level
4. To remove: click the **X** or **Remove** button next to their name

## Conclusion

You have successfully shared your calendar. Shared calendars are a great
way to coordinate team schedules, plan meetings, and keep everyone
on the same page.

## Accessibility

### Keyboard Navigation

SOGo 5 supports full keyboard navigation for calendar sharing features.

| Action | Keyboard Shortcut | Notes |
|--------|----------------------------------|---------------------------|
| Open Calendar module | `Tab` to Calendars, then `Enter` | From any module |
| Select a calendar | `Tab` then `Up`/`Down` | In the calendar list |
| Open the three-dot menu (⋯) | `Tab` then `Enter` | Next to the selected calendar |
| Choose **Sharing…** | Arrow keys, then `Enter` | Opens the sharing dialog |
| Enter the person | `Tab` to the input field, type | Autocomplete suggests users |
| Set the permission | `Tab` to the permission control | Choose view-only or editing |
| Save the share | `Tab` to Save, then `Enter` | Applies the share |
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
- Arrow keys to "Sharing…", `Enter`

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
| "Sharing…, menu item" | Sharing dialog is opening | Proceed to enter the person |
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
