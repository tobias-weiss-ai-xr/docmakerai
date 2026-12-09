---
title: "Installation"
sidebar_label: "Installation"
sidebar_position: 1
description: "Install thunderbird-archive: age identity, config, MCP server, and the Thunderbird extension"
---

# Installation

## Requirements

| Component | Requirement |
|---|---|
| **Thunderbird** | 115.0 or newer |
| **Runtime** | [Bun](https://bun.sh) 1.4+ |
| **age CLI** | `age` / `age-keygen` on `PATH` (the server shells out to it) |
| **Config** | `~/.config/thunderbird-archive/config.toml` |

## 1. Generate an age identity

```sh
mkdir -p ~/.config/thunderbird-archive
age-keygen -o ~/.config/thunderbird-archive/key.txt
```

`age-keygen` prints the matching **public key** (`age1...`) — copy it. Keep
the key file **outside** any synced folder; it is the only recovery path for
the archive.

## 2. Configure

```sh
cp config.example.toml ~/.config/thunderbird-archive/config.toml
```

Edit the config:

- `archive_dir` — **inside a cloud-synced folder**, e.g.
  `archive_dir = "~/Nextcloud/email-archive"`.
- `age_recipient` — the `age1...` public key from step 1.
- `key_file` — path to the age secret key. Optional, but enables
  `verify_archive` and cryptographically-checked dedup.

## 3. Install dependencies and build the extension

```sh
bun install
bash scripts/build-xpi.sh        # → dist/thunderbird-archive.xpi
```

## 4. Start the MCP server (+ HTTP bridge)

```sh
ENABLE_HTTP_SERVER=true bun run src/index.ts
```

The bridge binds loopback only (`127.0.0.1:8642`). Sanity check:

```sh
curl http://127.0.0.1:8642/health
# → {"status":"ok","thunderbirdConnected":true,...}
```

For a systemd user service, see `deploy/tbarch-server.service` in the
repository.

## 5. Install the extension in Thunderbird

1. Open Thunderbird → **Add-ons and Themes** (Strg/Cmd+Umschalt+A).
2. Click the **gear** icon → **Install Add-on From File...**.
3. Pick `dist/thunderbird-archive.xpi` and confirm.
4. **Restart Thunderbird completely** — the extension only loads at startup.

![Thunderbird with the extension installed](./assets/thunderbird-main.png)

*The extension's toolbar button sits in the Thunderbird toolbar; its popup is
the control center.*

After a restart, `curl http://127.0.0.1:8642/health` must report
`thunderbirdConnected: true`.

## 6. Register the MCP client

Point your MCP client at the server as a **stdio** MCP server:

```json
{
  "mcpServers": {
    "thunderbird-archive": {
      "command": "bun",
      "args": ["run", "src/index.ts"]
    }
  }
}
```

## Where to go next

- [Usage](./usage.md) — archive, search, restore.
- [Troubleshooting](./troubleshooting.md) — connection problems, missing
  `age`, config errors.