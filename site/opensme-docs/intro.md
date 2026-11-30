---
title: "openSME-compose Overview"
sidebar_label: "Overview"
sidebar_position: 0
slug: /
description: "What openSME-compose is and where its operator documentation lives"
---

# openSME-compose

openSME-compose is a self-hostable, Docker-Compose-based application stack for
small and medium organisations: a curated set of open-source services behind one
single sign-on, with operator tooling for installation, upgrades, backups,
hardening and supply-chain evidence.

This section is the documentation landing page inside docmakerai. The
authoritative, version-controlled documentation lives in the
[openSME-compose repository](https://github.com/tobias-weiss-ai-xr/opensme-compose)
and is kept there as the source of truth — where prose and executable artifacts
disagree, the compose files, contracts and tests win.

## What the stack provides

- **Single sign-on** through Zitadel (OIDC) for every service in the stack.
- **Collaboration and content** services such as OpenCloud/Nextcloud, XWiki,
  OpenProject, HedgeDoc, draw.io and Excalidraw.
- **Communication** through SOGo (mail, calendar, contacts, tasks) and Matrix.
- **AI services** through Open WebUI and Dify, connected via an intercom broker.
- **Operations tooling** for reproducible deploys, encrypted backups, SBOM/VEX
  evidence, performance baselining and SSO verification.

Not every organisation runs every service — the compose profiles and contract
files in the source repository determine what is enabled for a given deployment.

## Where to go next

- **Install the stack on your own server:**
  [README → Quick Start](https://github.com/tobias-weiss-ai-xr/opensme-compose#quick-start)
- **Try it in two minutes:**
  [README → Evaluate in 2 minutes](https://github.com/tobias-weiss-ai-xr/opensme-compose#evaluate-in-2-minutes)
- **Understand how the pieces fit:**
  [ARC42.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/ARC42.md)
- **Size a host / memory budget:**
  [PERFORMANCE.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/PERFORMANCE.md)
- **Update an existing deployment:**
  [UPGRADE.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/UPGRADE.md)
- **Back up, restore, encrypt, ship off-site:**
  [backup-restore.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/backup-restore.md)
- **Full documentation index:**
  [docs/README.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/README.md)

## Scope note

openSME-compose is an operator- and administrator-focused stack. End-user
guides for the individual applications (mail, files, wiki, …) are documented
in the [openEduSuite section](/suite/) and the [SOGo guides](/sogo6/); this
section links to the operator documentation instead of duplicating it.

## Accessibility

- The links above are plain lists — `Tab` steps through them in reading order;
  each link name tells you where it leads.
- External links open in the same tab by default; use your browser's "open in
  new tab" shortcut if you want to keep this page open.
- If you lose your orientation, `Ctrl+Home` (German keyboards: `Strg+Pos1`)
  returns to the top of the page.

- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader.
