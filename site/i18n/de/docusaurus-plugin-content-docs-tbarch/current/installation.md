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
| **Laufzeit** | [Bun](https://bun.sh) 1.4+ |
| **age-CLI** | `age` / `age-keygen` im `PATH` (der Server ruft sie als Prozess auf) |
| **Konfiguration** | `~/.config/thunderbird-archive/config.toml` |

## 1. Age-Identität erzeugen

```sh
mkdir -p ~/.config/thunderbird-archive
age-keygen -o ~/.config/thunderbird-archive/key.txt
```

`age-keygen` gibt den passenden **Öffentlichen Schlüssel** (`age1...`) auf
stdout aus — kopieren Sie ihn. Bewahren Sie die Schlüsseldatei **außerhalb**
jedes Sync-Ordners auf; sie ist der einzige Wiederherstellungspfad für das
Archiv.

## 2. Konfigurieren

```sh
cp config.example.toml ~/.config/thunderbird-archive/config.toml
```

Konfiguration bearbeiten:

- `archive_dir` — **innerhalb eines Cloud-Sync-Ordners**, z. B.
  `archive_dir = "~/Nextcloud/email-archive"`.
- `age_recipient` — der `age1...`-Öffentliche Schlüssel aus Schritt 1.
- `key_file` — Pfad zum age-Geheimnis. Optional; ermöglicht `verify_archive`
  und kryptografisch geprüfte Deduplizierung.

## 3. Abhängigkeiten installieren und die Erweiterung bauen

```sh
bun install
bash scripts/build-xpi.sh        # → dist/thunderbird-archive.xpi
```

## 4. MCP-Server (+ HTTP-Brücke) starten

```sh
ENABLE_HTTP_SERVER=true bun run src/index.ts
```

Die Brücke bindet nur auf Loopback (`127.0.0.1:8642`). Test:

```sh
curl http://127.0.0.1:8642/health
# → {"status":"ok","thunderbirdConnected":true,...}
```

Für einen systemd-Benutzerdienst siehe `deploy/tbarch-server.service` im
Repository.

## 5. Die Erweiterung in Thunderbird installieren

1. Thunderbird öffnen → **Erweiterungen und Themes** (Strg/Cmd+Umschalt+A).
2. Auf das **Zahnrad-Symbol** (Einstellungen) → *Add-on aus Datei
   installieren…* klicken.
3. `dist/thunderbird-archive.xpi` auswählen und bestätigen.
4. **Thunderbird vollständig neu starten** — die Erweiterung wird nur beim
   Start geladen.

![Thunderbird mit installierter Erweiterung](./assets/thunderbird-main.png)

*Die Toolbar-Schaltfläche der Erweiterung sitzt in der Thunderbird-Toolbar;
ihr Popup ist das Kontrollzentrum.*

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

## Weiterführend

- [Verwendung](./usage.md) — archivieren, suchen, wiederherstellen.
- [Fehlerbehebung](./troubleshooting.md) — Verbindungsprobleme, fehlendes
  `age`, Konfigurationsfehler.