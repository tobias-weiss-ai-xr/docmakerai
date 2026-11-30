---
title: "Backup and Restore in openSME-compose"
sidebar_label: "Backup & Restore"
sidebar_position: 5
description: "Back up, restore, encrypt and ship backups off-site"
---

# Backup and Restore

Backups are encrypted and can be shipped off-site. The exact commands live in
the source repository's `backup-restore.md`.

## What is backed up

- Service data volumes (databases, files, mail).
- Configuration and secrets (encrypted).
- The identity provider's state.

## Basic workflow

1. Run the backup script provided with the stack.
2. Verify the backup archive and its checksum.
3. Store the archive and the encryption key in separate locations.

## Restore

1. Install the stack on the target host.
2. Restore the volumes and configuration from the archive.
3. Re-point DNS and verify each service.

## Accessibility

- Backup commands are plain text in code blocks.
- Progress is reported as text in the terminal.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser.