---
title: "Learning platform (ILIAS)"
sidebar_label: "Learning platform (ILIAS)"
sidebar_position: 38
description: "Courses and learning materials of the suite"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Learning platform (ILIAS)"
  description="Courses and learning materials of the suite"
  keywords={["Learning", "platform", "ILIAS", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>


# Learning platform (ILIAS)

The openEduSuite runs its own learning platform:
[ILIAS](https://lms.openedusuite.org) — the footer reports
*powered by ILIAS (v9.23)*. Courses, learning materials, and
tests of the suite live here. The [portal](/suite/usage/portal) tile
**Learning platform (ILIAS)** and the suite account open the
**Dashboard** directly.

![ILIAS dashboard after the suite sign-in](../assets/lms.png)

## Dashboard

The **Dashboard** (page title *Dashboard: ILIAS*) is your
personal desktop after the suite sign-in. It stacks four blocks:

- **Favourites**: learning objects you pinned. A fresh account
  shows a two-step hint instead: open the **Repository**, pick a
  learning object (for example a learning module or a forum), and
  choose *Add to favourites* in its Actions menu.
- **My Courses and Groups**: your courses and groups — until you
  join one, it only says *You are currently not yet a member of
  a course or group*.
- **Tasks**: your open tasks, or *There are no tasks for you*.
- **Calendar**: the current month, plus a **Subscribe** link.

## Main menu

The main menu runs down the left edge of the screen; the
**User Menu** with your avatar sits in the top right corner.

- **Dashboard** leads back to the dashboard described above.
- **Personal Workspace** opens a panel with *Tags*, *Calendar*,
  *Tasks*, *Portfolio*, *Personal and Shared Resources*, and
  *Private Notes*.
- **Achievements** opens a panel with *Badges*.
- **Communication** opens a panel with *Contacts* and *Comments*.
- **User Menu** holds *Profile and Privacy*, *Settings*, and
  *Logout*.

The page footer ends with the links **Legal Notice** and
**Accessibility**.

Note: the tile **ILIAS** under *UNIVERSITÄT* points to the
university-wide ILIAS of the Philipps-Universität (external) —
the suite instance here is the openEduSuite's own, with your
suite account.

If the service stays closed to you, the
[helpdesk](/suite/usage/helpdesk-create-ticket) reaches its operators.

## Accessibility

| Action | Key |
|--------|-----|
| Move through menus and content | `Tab` |
| Open the focused element | `Enter` |

- ILIAS is a classic web application in reading order: main
  menu, content area — `Tab` walks it.
- The menu panels are marked up as menus (`role=menuitem`), so
  their entries also show up in the element navigation of a
  screen reader.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns you to the
  top of the page.

- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.
