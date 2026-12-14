---
title: "Installation"
sidebar_label: "Installation"
sidebar_position: 1
description: "thunderbird-archive installieren: age-Identität, Konfiguration, MCP-Server und die Thunderbird-Erweiterung"
---

# Installation

## Voraussetzungen

| Komponente | Anforderung |
|---|---|
| **Thunderbird** | 115.0 oder neuer |
| **Laufzeit** | [Bun](https://bun.sh) 1.4+ (Windows: `winget install Oven-sh.Bun`) |
| **age-CLI** | `age` / `age-keygen` v1.2.1+ im `PATH` (der Server ruft sie als Prozess auf) |
| **Konfiguration** | `~/.config/thunderbird-archive/config.toml` (Windows: `%USERPROFILE%\.config\…`) |

Die Beispiele unten nutzen `sh`-Syntax. Unter Windows setzen Sie Umgebungsvariablen in
PowerShell mit `$env:VAR = "wert"` statt `VAR=wert`; plattformspezifische Hinweise
stehen bei [age-CLI](#age-cli-pro-plattform) und [MCP-Server starten](#4-mcp-server--http-brücke-starten).

## 1. Age-Identität erzeugen

```sh
mkdir -p ~/.config/thunderbird-archive
age-keygen -o ~/.config/thunderbird-archive/key.txt
```

`age-keygen` gibt den passenden **Öffentlichen Schlüssel** (`age1...`) auf
stdout aus — kopieren Sie ihn. Bewahren Sie die Schlüsseldatei **außerhalb**
jedes Sync-Ordners auf; sie ist der einzige Wiederherstellungspfad für das
Archiv.

### Age-CLI pro Plattform

- **Debian/Ubuntu**: `sudo apt install age` · **Arch**: `sudo pacman -S age`
- **macOS**: offizielles Binärpaket von den
  [age-Releases](https://github.com/FiloSottile/age/releases)
  (`age-v…-darwin-amd64.tar.gz`; Apple Silicon: `-arm64`). Ohne Adminrechte:
  Installation nach `~/.local/bin` und in den `PATH` aufnehmen.
- **Windows**: winget/Chocolatey stellen age nicht zuverlässig bereit —
  offizielles `age-v…-windows-amd64.zip` laden, entpacken (z. B. nach
  `%LOCALAPPDATA%\age\`) und diesen Ordner zum **Benutzer-PATH** hinzufügen.
  `age-keygen` kann dann *"writing secret key to a world-readable file"*
  warnen — unter NTFS harmlos.

Mit `age --version` (und `age-keygen --version`) prüfen, bevor Sie fortfahren.

## 2. Konfigurieren

```sh
cp config.example.toml ~/.config/thunderbird-archive/config.toml
```

Konfiguration bearbeiten:

- `archive_dir` — **innerhalb eines Cloud-Sync-Ordners**, z. B.
  `archive_dir = "~/Nextcloud/email-archive"`.
- `age_recipient` — der `age1...`-Öffentliche Schlüssel aus Schritt 1.
- `key_file` — Pfad zum age-Geheimnis. Optional, aber für Suche, Lesen,
  Wiederherstellen und Verifizierung erforderlich (sie entschlüsseln Blobs);
  ohne ihn funktioniert nur das Archivieren, und die Deduplizierung verlässt
  sich auf Blob-Dateinamen statt die Klartext-Hashes kryptografisch zu
  bestätigen.

## 3. Abhängigkeiten installieren und die Erweiterung bauen

```sh
bun install
bash scripts/build-xpi.sh        # → dist/thunderbird-archive.xpi
```

Unter Windows `build-xpi.sh` aus **Git Bash** (in Git for Windows enthalten)
oder WSL ausführen — es ist ein POSIX-Shell-Skript.

## 4. MCP-Server (+ HTTP-Brücke) starten

```sh
# Linux / macOS
ENABLE_HTTP_SERVER=true bun run src/index.ts
```

```powershell
# Windows (PowerShell)
$env:ENABLE_HTTP_SERVER = "true"
bun run src/index.ts
```

Die Brücke bindet nur auf Loopback (`127.0.0.1:8642`). Test:

```sh
curl http://127.0.0.1:8642/health
# → {"status":"ok","thunderbirdConnected":true,...}
```

Für einen systemd-Benutzerdienst siehe `deploy/tbarch-server.service` im
Repository. Unter Windows die Brücke mit `Start-Process` oder einem
geplanten Task am Leben halten (das Schließen des Terminals beendet den
Server sonst); unter macOS erledigt ein Login-Item oder launchd-Agent dasselbe.

## 5. Die Erweiterung in Thunderbird installieren

1. Thunderbird öffnen → **Erweiterungen und Themes** (Strg/Cmd+Umschalt+A).
2. Auf das **Zahnrad-Symbol** (Einstellungen) → *Add-on aus Datei
   installieren…* klicken.
3. `dist/thunderbird-archive.xpi` auswählen und bestätigen.
4. **Thunderbird vollständig neu starten** — die Erweiterung wird nur beim
   Start geladen.

Alternative ohne Oberfläche: `.xpi` in den `extensions/`-Ordner des
Thunderbird-Profils kopieren — Linux `~/.thunderbird/<Profil>/`, macOS
`~/Library/Application Support/Thunderbird/Profiles/<Profil>/`, Windows
`%APPDATA%\Thunderbird\Profiles\<Profil>\` — und Thunderbird neu starten.
Den Profildienst zeigt auch **Hilfe → Problemanalysen-Informationen**
(*Profilordner*). Für die Sideload-Route ohne Signatur gelten
`xpinstall.signatures.required=false` und `extensions.autoDisableScopes=0`.

![Thunderbird mit installierter Erweiterung](./assets/thunderbird-main.png)

*Die Toolbar-Schaltfläche der Erweiterung sitzt in der Thunderbird-Toolbar;
ihr Popup ist das Kontrollzentrum.*

![Konfigurationsmenü von thunderbird-archive](./assets/thunderbird-archive-config-menu.png)

*Das Konfigurationsmenü (Popup): Konto, einzubindende Ordner, Unterordner- und
Altersfilter sowie die Optionen nach dem Archivieren (Taggen, Löschen).*

Nach dem Neustart muss `curl http://127.0.0.1:8642/health`
`thunderbirdConnected: true` melden.

## 6. MCP-Client registrieren

Binden Sie den Server in Ihrem MCP-Client als **stdio**-MCP-Server ein:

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

## Barrierefreiheit

- Alles auf dieser Seite passiert in Thunderbirds eigenen Dialogen und Menüs:
  `Tab` wechselt zwischen Feldern und Schaltflächen, `Enter` bestätigt,
  `Escape` bricht ab.
- Verlieren Sie die Orientierung, drücken Sie `Strg+Pos1`, um zum
  Seitenanfang zurückzukehren.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“
  oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes
  dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene
  Bedienung gilt weiterhin.

## Weiterführend

- [Verwendung](./usage.md) — archivieren, suchen, wiederherstellen.
- [Fehlerbehebung](./troubleshooting.md) — Verbindungsprobleme, fehlendes
  `age`, Konfigurationsfehler.