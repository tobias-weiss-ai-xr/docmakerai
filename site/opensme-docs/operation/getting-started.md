---
title: "Getting Started with openSME-compose"
sidebar_label: "Getting Started"
sidebar_position: 1
description: "Install openSME-compose on your own server in a few steps"
---

# Getting Started

This page is a short entry point. The authoritative instructions live in the
[openSME-compose repository](https://github.com/tobias-weiss-ai-xr/opensme-compose).

## Prerequisites

- A Linux host with Docker and Docker Compose installed.
- A public domain name (or a local test domain) with DNS pointing at the host.
- At least 8 GB RAM and 40 GB free disk for a small deployment.

## Quick start

1. Clone the repository:

   ```bash
   git clone https://github.com/tobias-weiss-ai-xr/opensme-compose.git
   cd opensme-compose
   ```

2. Copy the example environment file and edit it:

   ```bash
   cp .env.example .env
   ```

3. Start the core profile:

   ```bash
   docker compose --profile core up -d
   ```

4. Open the portal at `https://home.<your-domain>` and sign in with the
   bootstrap administrator account printed in the compose logs.

## Evaluate in two minutes

A smaller "evaluate" profile starts only the portal and a couple of services so
you can explore the UI without committing a full deployment. See the README
section "Evaluate in 2 minutes" for the exact command.

## Where to go next

- [Architecture](./architecture.md) — how the pieces fit together.
- [Services](../usage/services.md) — what each application does.
- [Single sign-on](../usage/sso.md) — how login and accounts work.

## Accessibility

- Commands are plain text in code blocks; copy them with your screen reader's
  standard text selection.
- Steps are numbered lists; `Tab` moves through links in reading order.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a
browser extension such as Dark Reader.