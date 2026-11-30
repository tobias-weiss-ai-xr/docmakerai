---
title: "Forum (Discourse)"
sidebar_label: "Forum (Discourse)"
sidebar_position: 31
description: "The suite's meeting place — sign in with your account to read and write"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Forum (Discourse)"
  description="The suite's meeting place — sign in with your account to read and write"
  keywords={["Forum", "Discourse", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>


# Forum (Discourse)

[Discourse](https://discourse.openedusuite.org) is the
openEduSuite's forum — questions, announcements, and discussions
in threads. It sits behind the suite sign-in: the [portal](/suite/usage/portal) tile opens a
gate page with **Sign in with OpenID Connect**, which signs you
in with your openEduSuite account. Only then do the forum and its
content load.

![Discourse forum with its categories](../assets/discourse.png)

- **Categories** group the threads by topic; the category list
  shows each category with its topic count and latest activity.
  The forum starts with **General** and **Site Feedback** and
  holds topic areas such as **Forschung**, **Campus-Leben**,
  **Lehre & E-Learning**, **IT & Hilfe** and **Neuigkeiten**.
- **Topics** are the threads themselves — latest post first, with
  replies nested below.
- The home page lists **All latest topics** with the sortable
  columns Topic, Posters, Replies, Views and Activity and the
  views **Latest**, **Hot** and **Categories**; the **More** menu
  holds Users, About, Guidelines, Groups and Badges.

## Posting

The suite SSO (the **Sign in with OpenID Connect** button at the
gate) gets you into the forum and lets you read everything. To
write yourself, sign in to the forum too: the **Log In** button
in the header opens a dialog for your email address or username
and password — or a one-time code sent by email, or a passkey —
while **Sign Up** asks for your email address and sends a
confirmation code to it. Once signed in, open a topic and answer
with the **Reply** button below the last post.

If the service stays closed to you, the
[helpdesk](/suite/usage/helpdesk-create-ticket) reaches its operators.

## Accessibility

| Action | Key |
|--------|-----|
| Move through categories, topics, and buttons | `Tab` |
| Open the focused topic or button | `Enter` |

- The forum is a regular website in reading order: category list,
  topic list, then the buttons — `Tab` walks it, `Enter` opens.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns you to the
  top of the page.

- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.
