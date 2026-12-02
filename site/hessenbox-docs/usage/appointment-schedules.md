---
title: "Appointment schedules"
sidebar_label: "Appointment schedules"
sidebar_position: 8
description: "Create a public appointment schedule in next.hessenbox and let guests book free slots without an account"
---
import PageSEO from '@site/src/components/PageSEO';
import VideoFallback from '@site/src/components/VideoFallback';

<PageSEO
  title="Appointment schedules"
  description="Create a public appointment schedule in next.hessenbox and let guests book free slots without an account"
  keywords={["Appointment schedules", "next.hessenbox", "calendar", "booking", "Hessian higher education consortium"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "higher education"]}
/>

# Appointment schedules

An appointment schedule is a reusable **public booking page** attached to a
calendar. You define your available times once; guests pick a free slot through
a link — without an account.

<VideoFallback
  srcMp4="/docmakerai/clips/appointment-schedules-teaser.mp4"
  poster="/docmakerai/clips/appointment-schedules-teaser.png"
  captions="/docmakerai/clips/appointment-schedules-teaser.vtt"
  captionsLang="en"
  captionsLabel="English captions"
  alt="Teaser: create an appointment schedule, copy the public link, and book a slot as a guest"
  width="640"
  height="360"
/>

:::info
An appointment schedule is not a single event. The bookings it receives are
written into the booking calendar you choose, so they block those times like any
other event.
:::

## Create an appointment schedule

![Calendar sidebar: the red box and arrow mark the + button next to Appointment schedules](../assets/hessenbox-appointment-plus.png)

1. Open the **Calendar** app and look at the left sidebar.
2. Under **Appointment schedules**, click the **+** (**Create new**) button.
   A dialog titled **Create appointment schedule** opens.
3. Fill in the schedule:

| Field | What it does |
|-------|--------------|
| **Appointment name** | The title guests see on the booking page. **Save** stays disabled until this field has a value. |
| **Location** | Where the appointment takes place. |
| **Description** | A short explanation of the offer, shown under the title. |
| **Duration (minutes)** | Length of one booking slot. |
| **Increments** | Spacing between slots — the default is 15 minutes. |
| **Booking calendar** | The calendar that receives the bookings. It is preset to **Personal**. |
| **Calendars to check for conflicts** | Calendars whose existing events should block a slot. |
| **Visibility** | **Private – only accessible via link**: the booking page is reachable through the shared link, not listed publicly. |

![Create appointment schedule: name, location, description, duration, booking calendar, availability and planning restrictions](../assets/hessenbox-appointment-create-dialog.png)

4. Under **Booking availability**, set the time window for each weekday. For
   example, Monday to Friday from **09:00** to **17:00**. **Add** creates a
   second window on the same day; **Delete slot** removes one. Days without a
   window show **No times set**.
5. Under **Planning restrictions**, adjust the guards:
   - **Buffer before the event** and **Buffer after the event** reserve time
     around a booking (0 minutes until you enable and change them).
   - **Minimum time before next slot** keeps a pause between bookings.
   - **Max slots per day** caps how many bookings a day accepts.
   - **Limit how far in the future appointments can be booked** is checked by
     default and preset to **2 months**.
6. Click **Save**. The dialog **Appointment schedule saved** confirms that the
   schedule was created; **Preview** opens the public booking page and
   **Copy link** copies its address.

The schedule then appears in the sidebar under **Appointment schedules**.

## Share the booking page

The public address follows this pattern:

```text
https://next.hessenbox.de/index.php/apps/calendar/appointment/<schedule-id>
```

Open **Preview**, or use **Copy link** from the saved dialog or from the
schedule's **Actions** menu, and share the address with guests. For more
general sharing options, see [Sharing](./sharing).

![Public booking page: date picker, time zone and free slots](../assets/hessenbox-appointment-book.png)

## Book a slot (guest view)

1. Choose a date in the date picker and, if needed, a time zone.
2. Pick one of the offered slots under **Select slot**.
3. Enter **Your name**, **Your email address** and, optionally, a note under
   **Please share anything that will help prepare for our meeting**.
4. Click **Book appointment**. The booking is written into the booking
   calendar, and the slot disappears from the public page.

![Booking form: name, email address, optional note, Back and Book appointment](../assets/hessenbox-appointment-book-form.png)

Guests do **not** need a next.hessenbox account; the link is the only access
they need. The schedule owner does need an account to create and manage it.

## Manage an existing schedule

In the sidebar, the **Actions** menu of a schedule offers:

- **Preview** — open the public booking page
- **Copy link** — copy the booking address
- **Duplicate** — create a copy of the schedule
- **Edit** — reopen the same form; **Update** saves the changes
- **Delete** — remove the schedule

![Appointment schedule Actions menu: Preview, Copy link, Duplicate, Edit and Delete](../assets/hessenbox-appointment-actions-en.jpg)

## Troubleshooting

- **Save is disabled** — enter an **Appointment name** first.
- **No slots appear** — set a start and end time for that weekday under **Booking availability**. Days without a window show **No times set**.
- **A slot disappears** — a checked conflict calendar already has an event there, or another guest has booked it.
- **No bookings beyond the horizon** — the default limit is **2 months**. Change **Limit how far in the future appointments can be booked** if you need later dates.
- **Too few slots per day** — check **Max slots per day**, the buffers and **Minimum time before next slot**.
- **Bookings are in the wrong calendar** — verify **Booking calendar**; bookings are written there.
- **Guests cannot see the page** — share the exact public link. The schedule owner needs an account, but guests do not.
- **The link is not protected** — an appointment schedule link is public; anyone with the link can book. There is no automatic password or expiry like a file public link.

## Accessibility

- Start from the top with `Ctrl+Home` (German keyboards: `Strg+Pos1`) and then
  explore the page; do not rely on a fixed tab order.
- The form fields are labelled **Appointment name**, **Location**,
  **Description**, **Duration (minutes)**, **Booking calendar**, **Calendars
  to check for conflicts** and **Visibility**. Use `Tab` (possibly several
  times) until you hear the field you want.
- The weekday rows are labelled with the day name and the fields **Pick a start
  time for …** and **Pick a end time for …**. Buttons **Add** and
  **Delete slot** follow each row.
- You should hear the dialog headings **Create appointment schedule**,
  **Booking availability** and **Planning restrictions**, and the button
  **Save**.
- **Screenreader users:** See the [intro accessibility note](../#accessibility) for guidance on reading and focus modes. `h` jumps between headings, so the
  section headings above help you orient quickly.
- `Escape` leaves the screenreader's focus mode and normally does not clear
  the form; use the **Close** button to dismiss the dialog.

Use the operating system or browser high-contrast / dark-mode setting (for example Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader).
