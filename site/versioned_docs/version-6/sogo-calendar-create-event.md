---
title: "Create a Calendar Event"
description: "Step-by-step guide to creating events in the SOGo 6 calendar"
sidebar_label: "Create a Calendar Event"
---

import VideoFallback from '@site/src/components/VideoFallback';

import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Create Calendar Events"
  description="Learn to create, modify, and manage calendar events in SOGo 6"
  keywords={["calendar", "events", "meetings", "appointments", "scheduling"]}
/>

# Create a Calendar Event

This tutorial walks you through creating a new event in SOGo 6's calendar,
including setting the date and time, adding attendees, and configuring reminders.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6

## Step-by-Step Instructions

### Step 1: Open the Calendar Module

In the sidebar navigation on the left, click **Calendar**
to open the calendar view.

![Calendar module in sidebar](./assets/01-calendar-create-view.png)

The calendar opens in **Week view** by default. You can switch between
Day, Week, Month, and Year views using the buttons in the top toolbar.

### Step 2: Create a New Event

There are three ways to create an event:

| Method | Description |
|--------|--------------------------------------------------------------|
| **Click the + button** | Click the **+** (plus) button in the top toolbar |
| **Double-click** | Double-click on any time slot in the calendar grid |
| **Use the date picker** | Click a date in the mini-calendar on the left, then click **+** |

Choose whichever method you prefer. A new event dialog will appear.

![Creating a new event: filled event dialog](./assets/calendar-create-event.png)

<VideoFallback
  srcMp4="/docmakerai/clips/calendar-create-event.mp4"
  poster="/docmakerai/clips/calendar-create-event.png"
  captions="/docmakerai/clips/calendar-create-event.vtt"
  captionsLang="en"
  alt="Short clip: opening the event dialog and filling in title, date and time in SOGo 6"
  width="640"
  height="400"
/>

### Step 3: Enter Event Details

Fill in the event details:

| Field | Description | Example |
|-------|-------------------------------------------|---------|
| **Event title** | A short name for your event | "Team Standup" |
| **Calendar** | Which calendar to save to — chosen from your calendar list | your personal calendar |
| **All day** | Toggle for all-day events (e.g., birthdays, holidays); the time fields are disabled | — |
| **Start time / End time** | Date and time the event begins and ends | Today, 10:00–11:00 |
| **Timezone (event)** | Time zone for start and end — useful when events span time zones | GMT+01:00 Europe/Berlin |
| **Location** | Where the event takes place | "Conference Room B" |
| **Description** | Notes, agenda or preparation instructions | — |
| **URL** | Optional link (e.g., to the meeting document) | — |

The dialog also has further fields that shape how the event appears to
others:

| Field | Options | Effect |
|--------|---------|--------|
| **Visibility** | Public · Private · Confidential | Per-event classification — see [Free/Busy: What Others See](./sogo-calendar-freebusy#what-others-see) |
| **Show as** | Busy · Free · Out of office · Tentative | How the event appears when someone checks your availability |
| **Status** | Confirmed · Tentative · Cancelled | The event's own status |
| **Labels** | — | Optional labels for the event |
| **Participants** | — | Invitees — see the next step |

### Step 4: Add Participants (Optional)

If you want to invite other people:

1. Click the **Participants** section to expand it
2. Start typing a colleague's name or email address
3. Select the person from the auto-complete suggestions
4. Choose their **participation role**:
   - **Required** — Must attend
   - **Optional** — Welcome but not required
5. Repeat for each additional attendee

SOGo 6 will send an email invitation to each attendee when you save the event.

### Step 5: Set a Reminder (Optional)

To receive a reminder before the event:

1. Click **Add reminder**
2. Set how far in advance you want to be reminded

You can add more than one reminder per event.

### Step 6: Add a Description (Optional)

Use the **Description** field to add notes, an agenda, or preparation
instructions for the event. This field supports plain text.

### Step 7: Set Recurrence (Optional)

For events that repeat, click the **Repeat** section and choose a pattern:

| Pattern | Example |
|---------|------------------------------------------|
| **Day(s)** | Standup meeting every day |
| **Week(s)** | Team meeting every Tuesday |
| **Month(s)** | Department meeting first Monday of each month |
| **Year(s)** | Birthday or anniversary |

You can also set an **end date** for the recurrence (e.g., repeat until
the end of the semester).

### Step 8: Save the Event

Click **Create Event** to create the event (or **Cancel** to discard it).

The event will appear on your calendar. If you added attendees, they will
receive an email invitation that they can accept or decline.

## Conclusion

You have successfully created a calendar event. You can now:
- [Share your calendar with others](./sogo-calendar-share)
- Edit the event by clicking on it
- Drag and drop to reschedule
- Resize the event by dragging its edges to change duration

## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for calendar events.

| Action | Keyboard Shortcut | Notes |
|--------|----------------------------------|---------------------------|
| Navigate to Calendar | `Tab` to Calendars, then `Enter` |
| New event | `Tab` to **Create Event**, then `Enter` | Opens event dialog |
| Switch views | `Tab` to the view buttons in the toolbar, then `Enter` | Day, Week, Month, Year |
| Navigate calendar | `Arrow keys` | Move through days/times |
| Select time slot | `Enter` | Opens event dialog |
| Next/prev day | `Tab` to the navigation buttons, then `Enter` | Navigate the calendar |
| Open dialog | `Enter` | Edit event |
| Save event | `Tab` to **Save**, then `Enter` | Save and close |

### Screen Reader Workflow

This section describes creating a calendar event using keyboard and screen reader.

**Step 1: Navigate to Calendar Module**
1. `Tab` to reach the sidebar
2. Arrows to "Calendar" - `Enter` to activate
3. You should hear: "Calendar, week view"
4. Arrows to navigate to desired day

**Step 2: Create Event (Three Methods)**

**Method 1: Plus button**
- `Tab` to the **Create Event** button
- You should hear: "New Event, button"
- `Enter` to activate - opens event dialog

**Method 2: Double-click time slot** *(mouse only)*
- Locate the desired time slot (e.g., Monday 10:00)
- Double-click it
- Keyboard users: use the **Create Event** button instead (`Tab`, then `Enter`)

**Method 3: Date picker plus button**
- `Tab` to mini-calendar on left side
- Arrows to select date - `Enter` to choose
- Tab to plus button - `Enter` to create event

**Step 3: Complete Event Form**

Form fields appear in this order (screen reader focus sequence):

1. **Title field** - required
   - Type event name, e.g. "Team Standup"
   - `Tab` to next field

2. **Location field** - optional  
   - Type location, e.g. "Conference Room B"
   - `Tab` to next field

3. **Start time** - format: date selector → time selector
   - Arrows to select date from dropdown
   - `Enter` to confirm, then select time
   - `Tab` to next field

4. **End time** - same format as start

5. **Calendar dropdown** - select your calendar (its name is your account abbreviation)

6. **Category dropdown** - select color-coded category

7. **Participants section** - optional
   - For adding people: `Tab` to Participants, `Enter` to expand
   - Type first letters of name, `Arrow` to choose
   - `Enter` to select

8. **Alarm/Reminder section** - optional
   - `Tab` to Alarm, `Enter` to expand
   - Choose timing with `Arrow` keys, `Enter` to select

**Step 4: Save Event**
- `Tab` to Save button
- You should hear: "Save, button"
- `Enter` to activate

**Step 5: Verify Event Saved**
- You should hear: "Event saved"
- Event appears on calendar at selected time
- You can `Tab` to event title to open and read details

**Common Screen Reader Announcements:**

| Announcement | Meaning | Action |
|-------------------------------|----------------------|-----------------|
| "Event dialog, Title field" | Dialog opened, focus on title | Enter event details |
| "Title is invalid" | Empty or too short title | Enter a proper title |
| "End time must be after start" | Time conflict with itself | Adjust end time later |
| "Attendee not found" | Invalid email address entered | Fix the email or search contacts |
| "Event saved" | Success! | Event created on calendar |
| "Calendar updated" | Existing event modified | Changes saved successfully |

**Keyboard Shortcuts in Event Dialog:**
- `Escape` → Cancel/discard
- `Tab` → Next field
- `Shift+Tab` → Previous field

### Visual Content Descriptions

**calendar-create-event.png:** Static screenshot of the filled event dialog (title, time, location) in SOGo 6.


**Screen Reader Alternative:** If you cannot view this image, please use the **Screen Reader Workflow** section above. It provides the same information in text format suitable for screen readers.


### High Contrast Mode

SOGo 6 supports theme customization (light/dark mode) via user preferences. Workarounds for low-vision users:

**Browser/OS-Level High Contrast:**
1. **Windows:** `Win+Ctrl+C` toggles high contrast → Settings → Ease of Access → High Contrast
2. **macOS:** `System Preferences → Accessibility → Display → Increase contrast`
3. **Browser Extensions:** Dark Reader, High Contrast (Chrome)

**SOGo Color Palette (for plugin authors or CSS overrides):**
```
Calendar events: Blue (#0066cc), Green (#28a745), Yellow (#ffc107), Red (#dc3545)
Week view cells: White (#ffffff) with gray borders
Current time indicator: Red (#dc3545)
Selected/focused: Light blue background (#e6f2ff)
Text: Black (#000000) on light, White (#ffffff) on dark buttons
```

- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.
