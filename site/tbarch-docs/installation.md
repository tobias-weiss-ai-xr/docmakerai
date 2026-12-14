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
| **Runtime** | [Bun](https://bun.sh) 1.4+ (Windows: `winget install Oven-sh.Bun`) |
| **age CLI** | `age` / `age-keygen` v1.2.1+ on `PATH` (the server shells out to it) |
| **Config** | `~/.config/thunderbird-archive/config.toml` (Windows: `%USERPROFILE%\.config\…`) |

The steps below use `sh` syntax. On Windows run them from PowerShell with
`$env:VAR = "value"` instead of `VAR=value`, and note the platform-specific
hints in [age CLI](#age-cli-per-platform) and [Start the server](#4-start-the-mcp-server--http-bridge).

## 1. Generate an age identity

```sh
mkdir -p ~/.config/thunderbird-archive
age-keygen -o ~/.config/thunderbird-archive/key.txt
```

`age-keygen` prints the matching **public key** (`age1...`) — copy it. Keep
the key file **outside** any synced folder; it is the only recovery path for
the archive.

### age CLI per platform

- **Debian/Ubuntu**: `sudo apt install age` · **Arch**: `sudo pacman -S age`
- **macOS**: official binary from
  [age releases](https://github.com/FiloSottile/age/releases) (`age-v…-darwin-amd64.tar.gz`; Apple Silicon: `-arm64`). No admin rights? Install to `~/.local/bin` and add it to `PATH`.
- **Windows**: winget/Chocolatey do not reliably provide age — download the
  official `age-v…-windows-amd64.zip`, unpack it (e.g. `%LOCALAPPDATA%\age\`)
  and add that folder to your **user PATH**. `age-keygen` may then warn
  *"writing secret key to a world-readable file"* — harmless on NTFS.

Verify with `age --version` (and `age-keygen --version`) before continuing.

## 2. Configure

```sh
cp config.example.toml ~/.config/thunderbird-archive/config.toml
```

Edit the config:

- `archive_dir` — **inside a cloud-synced folder**, e.g.
  `archive_dir = "~/Nextcloud/email-archive"`.
- `age_recipient` — the `age1...` public key from step 1.
- `key_file` — path to the age secret key. Optional, but needed for search,
  read, restore and verify (they decrypt blobs); without it only archiving
  works, and dedup trusts blob filenames instead of cryptographically
  confirming them.

## 3. Install dependencies and build the extension

```sh
bun install
bash scripts/build-xpi.sh        # → dist/thunderbird-archive.xpi
```

On Windows, run `build-xpi.sh` from **Git Bash** (bundled with Git for
Windows) or WSL — it is a POSIX shell script.

## 4. Start the MCP server (+ HTTP bridge)

```sh
# Linux / macOS
ENABLE_HTTP_SERVER=true bun run src/index.ts
```

```powershell
# Windows (PowerShell)
$env:ENABLE_HTTP_SERVER = "true"
bun run src/index.ts
```

The bridge binds loopback only (`127.0.0.1:8642`). Sanity check:

```sh
curl http://127.0.0.1:8642/health
# → {"status":"ok","thunderbirdConnected":true,...}
```

For a systemd user service, see `deploy/tbarch-server.service` in the
repository. On Windows, keep the bridge alive by starting it with
`Start-Process` or a scheduled task (closing the terminal would otherwise
stop the server); on macOS, a login item or launchd agent does the same.

## 5. Install the extension in Thunderbird

1. Open Thunderbird → **Add-ons and Themes** (Strg/Cmd+Umschalt+A).
2. Click the **gear** icon → **Install Add-on From File...**.
3. Pick `dist/thunderbird-archive.xpi` and confirm.
4. **Restart Thunderbird completely** — the extension only loads at startup.

Alternate route (no UI): copy the `.xpi` into your Thunderbird profile's
`extensions/` folder — Linux `~/.thunderbird/<profile>/`, macOS
`~/Library/Application Support/Thunderbird/Profiles/<profile>/`, Windows
`%APPDATA%\Thunderbird\Profiles\<profile>\` — and restart Thunderbird. The
profile path is also shown under **Help → Troubleshooting Information**
(*Profile Folder*). Unsigned add-ons need
`xpinstall.signatures.required=false` and `extensions.autoDisableScopes=0`
for the sideload route.

![Thunderbird with the extension installed](./assets/thunderbird-main.png)

*The extension's toolbar button sits in the Thunderbird toolbar; its popup is
the control center.*

![thunderbird-archive configuration menu](./assets/thunderbird-archive-config-menu.png)

*The configuration menu (popup): account, folders to include, sub-folder and
age filters, and the post-archive options (tag, delete).*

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

## Accessibility

- Everything on this page happens in Thunderbird's own dialogs and menus:
  `Tab` moves between fields and buttons, `Enter` confirms, `Escape` cancels.
- If you lose your orientation, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page.
- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.

## Where to go next

- [Usage](./usage.md) — archive, search, restore.
- [Troubleshooting](./troubleshooting.md) — connection problems, missing
  `age`, config errors.