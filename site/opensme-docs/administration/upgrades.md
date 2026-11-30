---
title: "Upgrading openSME-compose"
sidebar_label: "Upgrades"
sidebar_position: 6
description: "Update an existing openSME-compose deployment"
---

# Upgrades

Upgrading replaces the container images and applies any required migrations.
Follow the source repository's `UPGRADE.md` for the exact steps.

## General procedure

1. Read the release notes for breaking changes.
2. Back up the stack (see [Backup and restore](./backup-restore.md)).
3. Pull the new images.
4. Restart the affected services.
5. Verify each service and run the SSO check.

## Rollback

If a service fails after upgrade, restore from the backup taken before the
upgrade and re-point DNS if needed.

## Accessibility

- Commands are plain text in code blocks.
- Status is reported as text in the terminal.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser.