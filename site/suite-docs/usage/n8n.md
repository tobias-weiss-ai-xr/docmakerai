---
title: "Automation with n8n"
sidebar_label: "Automation (n8n)"
sidebar_position: 17
description: "Build small automations that connect your apps and services"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Automation with n8n"
  description="Build small automations that connect your apps and services"
  keywords={["Automation", "with", "n8n", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>


# Automation with n8n

[n8n](https://n8n.openedusuite.org) connects the services of the
openEduSuite: when something happens in one place, n8n can react in
another — send a message, write a file, create a ticket, fetch data.
You assemble these automations visually from building blocks.

![n8n workflows: overview with create workflow and demo workflows](../assets/n8n-workflows.png)

## The Overview

After signing in from the [portal](/suite/usage/portal) you see your **Workflows**: the automations of your
account, with ready-made demo workflows to learn from. The sidebar
leads to the important places:

- **Overview** — your workflows, executions, and credentials at a
  glance
- **Create workflow** — start a new automation
- **Credentials** — the accounts and keys your workflows use
- **Executions** — what ran, when, and with what result
- **Data tables** and **Variables** — storage and values for your
  automations

## Looking Inside: the Editor

Open a demo workflow to see how an automation is built: the editor
shows the flow as connected nodes on a canvas — each node is one step,
the lines show where the data flows. Tabs above the canvas lead to
**Executions** (what ran, with what result) and further views of the
workflow.

![Workflow editor: nodes and connections on the canvas](../assets/n8n-editor.png)

## Building a First Automation

1. Choose **Create workflow** — the editor opens with a start point
2. Pick a **trigger**: what starts the automation — for example a
   schedule, a webhook, or an event in a service
3. Add steps: each step does one thing — fetch, transform, send
4. Test the steps as you build, then activate the workflow

Good first automations are small: one trigger, one or two steps. The
demo workflows show complete examples you can copy and adapt. If
something refuses to work, the [helpdesk](/suite/usage/helpdesk-create-ticket)
is the place to ask.

## Accessibility

| Action | Key |
|--------|-----|
| Move through lists and dialogs | `Tab` |
| Open the focused element | `Enter` |

- The overview and dialogs are ordinary web elements: `Tab` moves you
  through them, `Enter` opens the focused element.
- If you lose your orientation, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page.

- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.
