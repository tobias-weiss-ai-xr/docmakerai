---
title: "thunderbird-archive Overview"
sidebar_label: "Overview"
sidebar_position: 0
slug: /
description: "Age-encrypted, content-addressed email archiving for Thunderbird — what it is and where its documentation lives"
---

# thunderbird-archive

thunderbird-archive is a Thunderbird WebExtension plus a FastMCP server that
archives your email as **age-encrypted, content-addressed blobs**. It fetches
raw RFC822 messages from Thunderbird over a local HTTP polling bridge and
writes each one to `<archive_dir>/<first-2-chars-of-sha256>/<sha256>.age`
(blobs are sharded into 256 subfolders to keep any single directory small for
the sync client), decryptable only with your [age](https://age-encryption.org/)
secret key.

The point of the design: the archive can live in a **cloud-synced folder**
(Nextcloud, Syncthing, …) without ever putting mail plaintext where a third
party can read it. The sync folder holds only opaque `.age` files plus a small
`state.jsonl` index. That index records, per message, only an internal id, the
account/folder it came from, the Thunderbird message id, the blob hash and
path — **never the subject, sender, or body**.

This section is the documentation landing page inside docmakerai. The
authoritative, version-controlled documentation lives in the
[thunderbird-archive repository](https://github.com/tobias-weiss-ai-xr/thunderbird-archive)
and is kept there as the source of truth.

## What it does

- **Encrypts before writing.** Every message is encrypted with your age
  public key before it touches disk; plaintext never leaves the process.
- **Content-addressed and append-only.** The blob name is the sha256 of the
  plaintext, so archiving the same message twice is a no-op (dedup), and
  nothing is ever rewritten or deleted.
- **Reachable from AI tools.** An MCP server exposes archiving, search, and
  restore to any MCP client (Claude Desktop, VS Code, …).
- **A Thunderbird UI.** Toolbar popup and context menu for one-click folder
  or full sweeps, with an age filter and optional auto-sweep.

## How a message becomes an archive blob

```
Thunderbird ──(raw RFC822, local HTTP bridge)──▶ MCP server
                                                  │
                                                  ├─ sha256(plaintext) → blob name
                                                  ├─ age-encrypt(plaintext) → <xx>/<sha256>.age
                                                  └─ append to state.jsonl (id, account,
                                                     folder, TB msg-id, hash, path)
                                                        │
                                                        ▼
                                              <archive_dir>/  (cloud-synced folder)
```

Plaintext never reaches the sync folder: only the opaque `.age` blob and the
hash/ID index are written there.

![The extension popup — the control center](./assets/extension-popup.png)

## Where to go next

- **Install everything (extension, server, config):**
  [Installation](./installation.md)
- **Archive, search, and restore mail:**
  [Usage](./usage.md)
- **Fix common problems:**
  [Troubleshooting](./troubleshooting.md)

## Scope note

thunderbird-archive is a personal archiving tool, not a groupware suite. It
documents the Thunderbird extension and its local server; the age encryption
format itself is documented upstream at
[age-encryption.org](https://age-encryption.org/).

## Accessibility

- The links above are plain lists — `Tab` steps through them in reading order;
  each link name tells you where it leads.
- Screenshots carry descriptive alt text; the information they show is
  repeated in the surrounding text.
- If you lose your orientation, `Ctrl+Home` (German keyboards: `Strg+Pos1`)
  returns to the top of the page.
- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.