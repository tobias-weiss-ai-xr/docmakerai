---
title: "Troubleshooting"
sidebar_label: "Troubleshooting"
sidebar_position: 3
description: "Fix common thunderbird-archive problems: extension not connected, missing age CLI, config errors"
---

# Troubleshooting

Quick diagnosis — find your symptom:

| Symptom | Likely cause | Go to |
|---|---|---|
| `thunderbirdConnected: false` | server up, extension silent | [Extension not connected](#thunderbird-extension-not-connected) |
| `age: command not found` | age CLI missing from `PATH` | [age not found](#age--age-keygen-command-not-found) |
| `no key_file configured` | `key_file` not set (needed for decrypt) | [no key_file](#no-key_file-configured) |
| `config.toml not found` | config not copied / wrong path | [Config not found](#config-not-found) |
| Lost the age secret key | no recovery path exists | [Lost key](#lost-the-age-secret-key) |

## "Thunderbird extension not connected"

Check, in order:

1. **Is the server running?** `curl http://127.0.0.1:8642/health` must
   respond. If not, start it with `ENABLE_HTTP_SERVER=true bun run
   src/index.ts`.
2. **Did you restart Thunderbird after installing the `.xpi`?** The extension
   only loads at startup.
3. **Wrong port?** If you changed `bridge_port` in `config.toml`, the
   extension (which polls `127.0.0.1:8642`) cannot reach it. Keep the port at
   `8642` or update the extension's host permission to match.
4. **Replaced the `.xpi` but nothing polls?** Restart Thunderbird completely.
   If it stays silent, check that `addonStartup.json.lz4` was NOT deleted from
   the profile — without it Thunderbird skips starting the background script.
5. **Check `health` again** — `thunderbirdConnected` flips to `true` once the
   extension announces itself.

## `age` / `age-keygen`: command not found

The server shells out to the `age` CLI. Install it (`apt install age`,
`brew install age`, `pacman -S age`, or the official binaries from
[age-encryption.org](https://age-encryption.org/)), confirm with
`age --version`, and restart the server.

On **Windows**, winget/Chocolatey do not reliably provide age — use the
official `age-v…-windows-amd64.zip` and add the folder to your **user PATH**.
On **macOS** without admin rights, install to `~/.local/bin` and add it to
`PATH`.

> `age-keygen` may print *"writing secret key to a world-readable file"* on
> Windows/NTFS. This is a harmless warning about file permissions, not an
> error — the key is still written correctly.

## `no key_file configured`

`verify_archive` (and search/restore) require the optional `key_file`
setting — they must decrypt blobs. Add
`key_file = "~/.config/thunderbird-archive/key.txt"` to `config.toml`.
`archive_email` works without it (encrypt-only), but then dedup trusts blob
filenames instead of cryptographically confirming them.

## Config not found

The server loads `~/.config/thunderbird-archive/config.toml` by default. Copy
it from the repo (`cp config.example.toml
~/.config/thunderbird-archive/config.toml`) or point elsewhere with the
`TB_ARCHIVE_CONFIG` env var. A missing `archive_dir` or `age_recipient` is a
hard config error.

## Lost the age secret key

The blobs **cannot** be recovered — not by anyone. Keep offline copies of the
key; it is the only recovery path for the archive.

## Accessibility

- Everything on this page happens in Thunderbird's own dialogs and menus:
  `Tab` moves between fields and buttons, `Enter` confirms, `Escape` cancels.
- If you lose your orientation, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page.
- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.