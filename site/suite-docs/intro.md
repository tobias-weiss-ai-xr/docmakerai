---
title: "openEduSuite Overview"
sidebar_label: "Overview"
sidebar_position: 0
slug: /
description: "What the openEduSuite is and which apps it brings to higher education"
---
import PageSEO from '@site/src/components/PageSEO';
import OesLogo from '@site/static/img/openedusuite-logo.svg';

<PageSEO
  title="openEduSuite Overview"
  description="What the openEduSuite is and which apps it brings to higher education"
  keywords={["openEduSuite", "Overview"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>


<OesLogo width="96" height="96" role="img" aria-label="openEduSuite logo" />
# openEduSuite

openEduSuite is an open-source digital workplace for higher education: a
federated suite of established open-source applications behind one login,
brought together for teaching, collaboration and administration.

## One Login, Many Apps

The suite is connected through a single sign-on: you sign in once with your
university account, and every app recognizes you. Changing your password
happens in one central place.

## The Apps

The apps below are the ones the reference portal at
[home.openedusuite.org](https://home.openedusuite.org) shows — see
[The Portal](/suite/usage/portal) for the full tile list.

| Area | App | What it's for |
|------|-----|---------------|
| Email & groupware | **SOGo** | Mail, calendar, contacts and tasks |
| Files | **OpenCloud**, **Nextcloud** | Personal and shared files, share links |
| Wiki & knowledge | **XWiki** | Wikis and documentation |
| Projects | **OpenProject** | Project planning and collaboration |
| Chat & forum | **Element**, **Discourse** | Messaging and discussions |
| Diagrams | **draw.io**, **Excalidraw** | Diagrams and whiteboards |
| Learning management | **ILIAS** | Courses and e-learning |
| Video conferencing | **BigBlueButton** | Online lectures and meetings |
| Scientific writing | **Typst**, **Overleaf** | Papers in the browser, live preview and LaTeX |
| Shared notes | **HedgeDoc** | Collaborative Markdown notes |
| Events | **Indico** | Event management and calendars |
| Forms | **Grist** | Forms and table databases |
| Bookings | **calrs** | Public slot booking, no account needed |
| Digitization | **Kitodo** | Digitization workflows for collections |
| Helpdesk | **Request Tracker (RT)** | Support tickets |
| AI & Development | **Open WebUI**, **Dify**, **F13**, **OpenScience**, **Forgejo** | Language models, assistants, text and research workbenches, code repositories |
| Automation | **n8n**, **Operaton**, **EWOKS** | Workflow automation, processes, scientific workflows |

Beyond this instance, further openEduSuite components are staged in the
project, among them BookStack, Planka, Etherpad, Moodle, JupyterHub,
RStudio, LimeSurvey, Paperless-ngx and Mayan EDMS. Not every institution
runs every app — your university's portal shows the apps available to you.

## The Documentation at a Glance

- **Portal**: [The Portal](/suite/usage/portal) — your digital workplace with
  all app tiles in one place
- **Signing in and your account**: [Signing In: One Login for All Apps](/suite/usage/sso-login)
  and [Your Account](/suite/usage/sso-account) — one login for all apps,
  password changes, two-factor authentication
- **Files**: [Files with OpenCloud](/suite/usage/files) — store, share and work
  on files together
- **Files (classic cloud)**: [Files (Nextcloud)](/suite/usage/nextcloud) — the
  classic cloud next to OpenCloud
- **Mail classic**: [Mail classic: SOGo (Staff & Students)](/suite/usage/sogo-classic)
  — the two classic webmail instances
- **Chat**: [Chat (Element)](/suite/usage/chat) — messaging on the open Matrix
  network, with first-login verification explained
- **Forum**: [Forum (Discourse)](/suite/usage/discourse) — questions,
  announcements and threads, readable without an account
- **Wiki**: [Wiki (XWiki)](/suite/usage/xwiki) — the shared knowledge base and
  the staff wiki
- **Projects**: [Projects and Tasks (OpenProject)](/suite/usage/openproject) —
  plans, statuses, work packages, and timelines
- **Conferences**: [Video Conferences (BigBlueButton)](/suite/usage/bbb) — your
  conference rooms for lectures, seminars, and meetings
- **Papers**: [Writing Papers (Typst)](/suite/usage/typst) — typesetting in the
  browser, with live preview
- **Diagrams**: [Diagrams (draw.io)](/suite/usage/drawio) — flowcharts and
  network plans in the browser
- **Whiteboard**: [Whiteboard (Excalidraw)](/suite/usage/excalidraw) — sketch
  ideas on a shared board
- **LaTeX**: [LaTeX (Overleaf)](/suite/usage/overleaf) — papers compiled live
- **Notes**: [Notes (HedgeDoc)](/suite/usage/hedgedoc) — shared Markdown notes
- **Courses**: [Learning platform (ILIAS)](/suite/usage/lms) — the suite's own
  courses and materials
- **Events**: [Events (Indico)](/suite/usage/indico) — the campus event
  calendar, from announcement to archive
- **Forms**: [Forms and Tables (Grist)](/suite/usage/grist) — sovereign data
  capture, from form to table
- **Bookings**: [Bookings (calrs)](/suite/usage/calrs) — public slot booking for
  every member, no account needed
- **Library**: [Library (Kitodo)](/suite/usage/kitodo) — digitized collections
- **Text AI**: [Text Assistance (F13)](/suite/usage/f13) — AI for administrative
  texts, with source checks
- **AI Chat**: [AI Chat (Open WebUI)](/suite/usage/ai-chat) — ask questions and
  work with texts, including reusable knowledge bases for document search
- **AI Assistants**: [Build Your Own AI Assistants (Dify)](/suite/usage/dify) —
  assemble assistants around the university's models
- **Research**: [OpenScience](/suite/usage/openscience) — agents,
  tools and data workflows in the browser
- **AI & Development**: [AI & Development](/suite/ai/overview) — how chat,
  assistants, text assistance, research, knowledge bases, coding agents, models and guardrails fit together
- **Code & Repositories**: [Code & Repositories (Forgejo)](/suite/ai/forgejo) —
  the Git forge behind the development features
- **Agentic Development**: [Agentic Development](/suite/ai/agentic-development) —
  repo-aware agent runs inside Open WebUI for authorized users
- **Models**: [Models and the AI Gateway](/suite/ai/models) — aliases,
  per-app keys and budgets
- **Guardrails**: [AI Protection and Guardrails](/suite/ai/guardrails) —
  protection filter, PII handling and fail-closed behavior
- **Workflows**: [Workflows (EWOKS)](/suite/usage/ewoks) — scientific workflows
  built and followed in the browser
- **Processes**: [Processes and Tasks (Operaton)](/suite/usage/operaton-tasks) —
  your tasks and starting processes
- **Automation**: [Automation with n8n](/suite/usage/n8n) — build small
  automations that connect your apps
- **Helpdesk**: [Helpdesk: Create a Ticket](/suite/usage/helpdesk-create-ticket)
  — the support ticket system (Request Tracker)
- **SOGo** (mail, calendar, contacts, tasks) is fully documented here:
  start with [SOGo 6](/sogo6/) or [SOGo 5](/sogo5/)
- **Administration**: [Suite Administration](/suite/administration) —
  user management, roles, and app configuration
- **Operation**: [Operating the Suite](/suite/operation) — deployment,
  updates, monitoring, and troubleshooting

## Where to Start

1. Open your university's openEduSuite portal
2. Sign in once with your university account
3. Launch apps from the portal
4. For mail, calendar and tasks, read the [SOGo guides](/sogo6/)

## Accessibility

- The app table is a standard table: `Tab` walks cell by cell, the arrow
  keys move inside a row, `Enter` follows a link. Screen readers announce
  app name and purpose cell by cell.
- The links below are plain lists — `Tab` steps through them in reading
  order; each link name tells you where it leads. If you lose your
  orientation, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.
