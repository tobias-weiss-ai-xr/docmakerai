---
title: "openSME-compose Architecture"
sidebar_label: "Architecture"
sidebar_position: 2
description: "How openSME-compose fits together: profiles, SSO, and data flows"
---

# Architecture

openSME-compose is a Docker-Compose-based application stack. Every service runs
as a container; a reverse proxy terminates TLS and routes requests by hostname.

## Building blocks

- **Reverse proxy** (Traefik or Caddy) — TLS termination and routing.
- **Identity provider** (Zitadel) — OIDC single sign-on for every service.
- **Application services** — OpenCloud, SOGo, XWiki, OpenProject, and others.
- **Data stores** — PostgreSQL, MariaDB, Redis, and object storage, one per
  service where needed.

## Profiles

Not every organisation runs every service. Compose profiles (`core`, `office`,
`collab`, `ai`, `notes`, …) let you enable only what you need. The profile list
and the contract files in the source repository are the source of truth for what
is available.

## Single sign-on

All user-facing services trust Zitadel as their OIDC provider. A user signs in
once at the portal and is then silently signed in to every service.

## Data and backups

Each service keeps its own data volume. Backups are encrypted and can be shipped
off-site; see [Backup and restore](../administration/backup-restore.md).

## Accessibility

- Headings describe each section; use your screen reader's heading navigation
  (`h` in NVDA browse mode) to jump between blocks.
- Diagrams are described in text; no information depends on colour alone.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser.