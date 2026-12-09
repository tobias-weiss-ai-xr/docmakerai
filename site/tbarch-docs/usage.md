---
title: "Usage"
sidebar_label: "Usage"
sidebar_position: 2
description: "Archive, search, and restore mail with thunderbird-archive — Thunderbird UI, CLI, and MCP tools"
---

# Usage

There are three ways to work with the archive: the Thunderbird UI, the local
web UI / CLI, and the MCP tools. All of them write through the same
encryption and dedup path, so the results are identical.

## Thunderbird UI

The extension's UI is in **German** (it follows your Thunderbird language;
the labels below are the German strings you will see). Click the extension's
**toolbar button** to open the popup:

- **Status dot** — green = extension + server connected, yellow = server up
  but extension silent, red = server not running.
- **Konto/Ordner picker** + *Unterordner einbeziehen* → **Ordner archivieren**
  archives a folder (optionally with subfolders).
- **Alle Ordner archivieren** sweeps every folder of every account.
- **Age filter** (*älter als 1 Monat … 15 Jahre*) keeps recent mail in the
  mailbox; the default is 15 Jahre (longest, safest). Per-folder rules
  override the default.
- **Als „Archiviert" markieren** optionally tags newly archived messages.
- **Auto-Sweep** archives the inboxes of all accounts every 30 minutes.
- **Nach dem Archivieren löschen** deletes mail from Thunderbird *after the
  server confirms the blob exists* — a `{skipped: true}` dedup hit counts as
  confirmed. Disable for copy-only behaviour.

Context menu on selected messages: **„Verschlüsselt archivieren"**.

Progress shows as a badge (`n/total`, then ✓/!); the last-run summary is in
the popup footer.

## Search and read

```sh
bun run src/cli.ts search rechnung            # date/from/subject/to matches
bun run src/cli.ts show 9089ff12cbaa          # full raw message by hash prefix
bun run src/cli.ts open 9089ff12cbaa          # decrypt + open in the default mail client
bun run src/cli.ts reindex                    # rebuild the local header index
bun run src/ui.ts                             # local web UI (loopback only)
```

The header index is cached locally at
`~/.cache/thunderbird-archive/index-<dir-hash>.json` — never inside the
synced dir. Bodies are decrypted per request and never cached to disk.

![Archive search UI](./assets/archive-search.png)

![Decrypted message view](./assets/archive-message.png)

## MCP tools

| Tool | Description |
|---|---|
| `list_accounts` / `list_folders` / `list_messages` / `fetch_message` | Read mail through Thunderbird (never marks anything as read) |
| `archive_email` | Fetch one message and archive it as an age-encrypted blob |
| `archive_sweep` | Sweep every folder (deletes only on explicit `deleteAfter: true`) |
| `search_archive` | Search by subject/from/to/date |
| `get_archived_message` | Decrypt one blob, return headers + text body |
| `restore_email` | Verify a blob's hash and re-import it into a folder |
| `verify_archive` | Verify every blob decrypts and matches its hash |

## Restore

```sh
bun run src/cli.ts restore <sha-prefix> <folderId>
```

Restores decrypt the blob, verify its content hash, and re-import it via
`messages.import`. Restores do not touch `state.jsonl`.

## Semantics worth knowing

- **Append-only:** archived messages are never rewritten or deleted.
- **Dedup:** the blob name is the sha256 of the plaintext; archiving twice is
  a no-op (`{skipped: true}`).
- **Fetch is untouched:** archiving never marks mail as read.
- **Privacy:** `state.jsonl` and the sync folder contain no subject, sender,
  or body — only opaque blobs and a hash/ID index.