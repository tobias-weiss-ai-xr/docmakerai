---
title: "Free/Busy Lookup"
description: "Check colleagues' availability before scheduling meetings"
sidebar_label: "Free/Busy Lookup"
---

import VideoFallback from '@site/src/components/VideoFallback';

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Free/Busy Lookup" description="Step-by-step tutorial to check colleague availability before scheduling meetings in SOGo 6" keywords={["free busy", "availability", "scheduling", "meetings", "colleagues"]} />

# Free/Busy Lookup

Check when your colleagues are available before scheduling a
meeting — directly from the event creation dialog.

## Why Calendar Sharing Must Be Mutual

Free/busy data is not public. Availability is only shown for calendars that
each attendee has actively shared — which is why sharing has to go both ways:

- **You see colleagues only if they shared with you.** A calendar without
  granted access renders as "No data" — their availability stays invisible.
- **Colleagues see you only if you shared with them.** The same check runs
  in reverse when someone else schedules the meeting.
- **One-way sharing breaks the workflow.** If only one side shares, every
  lookup in the other direction fails — the "Are you free at…?" emails come
  back exactly where free/busy was supposed to end them.

Before relying on availability display, make sharing mutual — once:

1. [Share your own calendar](./sogo-calendar-share) — at minimum
   free/busy permission for your team
2. Ask attendees to do the same

That is why "No data" is not an error: it is the permission system
working as intended.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6
- Mutual calendar sharing: the colleague shared their free/busy info with
  you, and you shared yours (see
  [Why Calendar Sharing Must Be Mutual](#why-calendar-sharing-must-be-mutual))

## Step-by-Step Instructions

### Step 1: Start Creating an Event

1. Open the **Calendar** module
2. Click **+** to create a new event, or click an existing event to edit

![Event dialog with attendee options](./assets/calendar-create-event.png)

### Step 2: Add Participants

1. In the event dialog, click the **Participants** section
2. Start typing a colleague's name or email address
3. Select the person from the auto-complete list
4. Repeat for each person you want to check

Once attendees are entered, the event dialog shows each attendee's
availability (busy) status.

![Adding attendees to an event](./assets/freebusy.png)

<VideoFallback
  srcMp4="/docmakerai/clips/freebusy.mp4"
  poster="/docmakerai/clips/freebusy.png"
  captions="/docmakerai/clips/freebusy.vtt"
  captionsLang="en"
  alt="Short clip: adding an attendee and reading their availability in the SOGo 6 event dialog"
  width="640"
  height="400"
/>

### Step 3: Read the Grid

The grid shows time slots for each person. Colors as shown in the
dialog legend (SOGo 6 live UI):

| Color | Meaning |
|:-------|:---------|
| 🟠 **Amber** | Busy (has an event) |
| 🟡 **Yellow** | Tentative / maybe attending |
| 🟢 **Pale green** | Available |
| 🟩 **Green** | Suggested window (SOGo 6's pick for the meeting) |
| ◾ **Gray** | Non-working hours |

A row with no colored blocks at all means "No data": the colleague's
calendar is not shared with you — see
[Why Calendar Sharing Must Be Mutual](#why-calendar-sharing-must-be-mutual).

### Step 4: Find a Common Slot

Look for time blocks that show as Available for everyone — SOGo 6
highlights its suggestion as a solid green "Suggested window".

### Step 5: Confirm the Time

Click on the desired time slot in the grid.
The event's start/end time updates to match.

## What Others See

What a colleague can see depends on two things: the rights they have on
your calendar, and how each event is classified.

**1. The rights they have on your calendar.** When a calendar is shared,
one of these rights is granted per person:

| Right | What it allows |
|:------|:---------------|
| See events without details | Busy/free times only — no titles, no details |
| See events with details | Titles, times and descriptions |
| Answer | Respond to invitations |
| Edit | Create, change and delete events |

The free/busy view described in this guide is the "without details"
view.

**2. How each event is classified.** Every event carries a visibility,
set per event in the event dialog — **Visibility**: *Public*, *Private*
or *Confidential*.

What someone actually sees for a given event depends on both: their
right on the calendar and the event's classification. With "see without
details" they only ever see busy blocks — regardless of classification.

## Troubleshooting

### Colleague not showing up

- Check they have a SOGo 6 account
- They may not have free/busy sharing enabled
- They might be in a different address book — try typing their full email

### All times show "No data"

- This is missing sharing, not a malfunction — see
  [Why Calendar Sharing Must Be Mutual](#why-calendar-sharing-must-be-mutual)
- The colleague hasn't shared their calendar with you
- Ask the person or your administrator to grant you free/busy access

## Conclusion

Free/busy lookup helps you find meeting times without the
back-and-forth of "Are you free at...?" emails. It works for
anyone in your organization who shares calendar availability.
The one-time prerequisite is mutual sharing: availability is only shown
for calendars whose owners have granted access — in both directions.

## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for free/busy lookup features.

| Action | Keyboard Shortcut | Notes |
|--------|----------------------------------|---------------------------|
| Open Calendar module | `Tab` to Calendars, then `Enter` | From any module |
| Create new event | `Tab` to **Create Event**, then `Enter` | Opens event creation dialog |
| Open Participants section | `Tab` to the Participants field | Section within event dialog |
| Open availability view | `Tab` to the availability button, then `Enter` | Opens the availability grid |
| Add Person to grid | `Tab` to Add Person, then `Enter` | Activates autocomplete field |
| Move through controls | `Tab` / `Shift+Tab` | The time grid itself is not keyboard-focusable |
| Select available time slot | `Enter` on an available slot | Locks the meeting time |
| Confirm event | `Tab` to Save, then `Enter` | Creates the event |

### Screen Reader Workflow

**Free/Busy Lookup: Checking Colleague Availability for a Meeting**

**Step 1: Open Calendar Module**
- `Tab` to the Calendars module button, then `Enter`
- You should hear: "Calendar, module heading"

**Step 2: Create a New Event**
- `Tab` to the **Create Event** button and press `Enter`
- You should hear: "New event dialog"
- The event dialog opens with fields for title, date, time, and attendees

**Step 3: Open Participants Section**
- Press `Tab` repeatedly to navigate through event fields (title, date, time)
- Stop when you reach the Participants section
- You should hear: "Participants"

**Step 4: Open Free/Busy View**
- Press `Tab` to reach the Free/Busy or Availability button
- Press `Enter` to open the availability grid
- You should hear: "Free busy grid, your calendar shown"

**Step 5: Add a Colleague**
- Press `Tab` to reach the Add Person field
- Type the colleague's name or email
- You should hear: "Edit, autocomplete, suggestions available"
- Use `Down` arrow to navigate through suggested names
- Press `Enter` to select the correct colleague
- You should hear: "Person added to grid"

**Step 6: Navigate and Read the Grid**
- Use `Tab` to move between colleague rows in the grid
- Use `Left`/`Right` arrow keys to move across time slots
- You should hear each slot: "10:00 AM, available" or "11:00 AM, busy"
- Statuses are announced as text ("Available", "Busy", "Tentative") — you never have to rely on colors
- Repeat for each colleague added

**Step 7: Select a Common Available Slot**
- Navigate to a time slot where all colleagues show as available
- Press `Enter` to select the time
- You should hear: "Time selected: 2:00 PM to 3:00 PM"
- The event's start and end time update automatically

**Step 8: Save the Event**
- Press `Tab` to reach the Save button
- Press `Enter` to confirm and create the event
- You should hear: "Event saved" or similar confirmation
- The event appears in your calendar with the selected time

**Common Screen Reader Announcements:**

| Announcement | Meaning | Action |
|-------------------------------|----------------------|-----------------|
| "New event dialog" | Event creation form is open | Begin filling in event details |
| "Free busy grid, your calendar shown" | Availability view is active | Proceed to add colleagues |
| "Edit, autocomplete, suggestions available" | Person search field is active | Type colleague's name and select from list |
| "Person added to grid" | Colleague's schedule is loaded | Continue adding more or find a slot |
| "10:00 AM, available" | Time slot is free | Select this slot for the meeting |
| "2:00 PM, busy" | Time slot is occupied | Move to a different time slot |
| "No data" (row without entries) | Free/busy not shared | Ask colleague to enable sharing or contact admin |
| "Event saved" | Meeting is created | Event is on your calendar |

### Visual Content Descriptions

**[freebusy.png]:** Static screenshot of adding an attendee with their availability (busy) status in the SOGo 6 event dialog.


### High Contrast Mode

SOGo 6's dark mode and high contrast mode work with all sections described above. Toggle via: three-dot menu (⋯) → General → Theme → Dark/High Contrast.

- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.
