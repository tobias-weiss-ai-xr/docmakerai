---
title: "Fehlerbehebung"
sidebar_label: "Fehlerbehebung"
sidebar_position: 3
description: "Häufige Probleme mit thunderbird-archive beheben: Erweiterung nicht verbunden, fehlende age-CLI, Konfigurationsfehler"
---

# Fehlerbehebung

Schnelldiagnose — suchen Sie Ihr Symptom:

| Symptom | Wahrscheinliche Ursache | Weiter zu |
|---|---|---|
| `thunderbirdConnected: false` | Server läuft, Erweiterung schweigt | [Erweiterung nicht verbunden](#thunderbird-extension-not-connected) |
| `age: command not found` | age-CLI fehlt im `PATH` | [age nicht gefunden](#age--age-keygen-command-not-found) |
| `no key_file configured` | `key_file` nicht gesetzt (für Entschlüsselung nötig) | [kein key_file](#no-key_file-configured) |
| `config.toml not found` | Konfiguration nicht kopiert / falscher Pfad | [Konfiguration nicht gefunden](#konfiguration-nicht-gefunden) |
| Age-Geheimnis verloren | kein Wiederherstellungspfad vorhanden | [Geheimnis verloren](#age-geheimnis-verloren) |

## „Thunderbird extension not connected"

Prüfen Sie der Reihe nach:

1. **Läuft der Server?** `curl http://127.0.0.1:8642/health` muss antworten.
   Falls nicht, starten Sie ihn mit `ENABLE_HTTP_SERVER=true bun run
   src/index.ts`.
2. **Haben Sie Thunderbird nach der Installation der `.xpi` neu gestartet?**
   Die Erweiterung wird nur beim Start geladen.
3. **Falscher Port?** Wenn Sie `bridge_port` in `config.toml` geändert haben,
   kann die Erweiterung (die `127.0.0.1:8642` abfragt) den Server nicht
   erreichen. Lassen Sie den Port bei `8642` oder passen Sie die
   Host-Berechtigung der Erweiterung an.
4. **`.xpi` ersetzt, aber nichts fragt ab?** Starten Sie Thunderbird
   vollständig neu. Bleibt es still, prüfen Sie, dass
   `addonStartup.json.lz4` aus dem Profil **nicht** gelöscht wurde — ohne ihn
   überspringt Thunderbird das Startskript der Erweiterung.
5. **`health` erneut prüfen** — `thunderbirdConnected` springt auf `true`,
   sobald sich die Erweiterung angemeldet hat.

## `age` / `age-keygen`: command not found

Der Server ruft die `age`-CLI als Prozess auf. Installieren Sie sie
(`apt install age`, `brew install age`, `pacman -S age` oder die offiziellen
Binäre von [age-encryption.org](https://age-encryption.org/)), bestätigen Sie
mit `age --version` und starten Sie den Server neu.

Unter **Windows** stellen winget/Chocolatey age nicht zuverlässig bereit —
nutzen Sie das offizielle `age-v…-windows-amd64.zip` und ergänzen Sie den
Ordner im **Benutzer-PATH**. Unter **macOS** ohne Adminrechte nach
`~/.local/bin` installieren und in den `PATH` aufnehmen.

> `age-keygen` kann unter Windows/NTFS *"writing secret key to a
> world-readable file"* ausgeben. Das ist eine harmlose Warnung zu den
> Dateiberechtigungen, kein Fehler — der Schlüssel wird trotzdem korrekt
> geschrieben.

## `no key_file configured`

`verify_archive` (und Suche/Wiederherstellung) benötigen die optionale
Einstellung `key_file` — sie müssen Blobs entschlüsseln können. Fügen Sie
`key_file = "~/.config/thunderbird-archive/key.txt"` in `config.toml` hinzu.
`archive_email` funktioniert ohne sie (nur Verschlüsselung), aber dann
verlässt sich die Deduplizierung auf Blob-Dateinamen, statt sie
kryptografisch zu bestätigen.

## Konfiguration nicht gefunden

Der Server lädt standardmäßig
`~/.config/thunderbird-archive/config.toml`. Kopieren Sie sie aus dem Repo
(`cp config.example.toml ~/.config/thunderbird-archive/config.toml`) oder
zeigen Sie mit der `TB_ARCHIVE_CONFIG`-Umgebungsvariable auf einen anderen
Pfad. Fehlende `archive_dir`- oder `age_recipient`-Schlüssel sind harte
Konfigurationsfehler.

## Age-Geheimnis verloren

Die Blobs können **nicht** wiederhergestellt werden — von niemandem. Bewahren
Sie Offline-Kopien des Schlüssels auf; er ist der einzige
Wiederherstellungspfad für das Archiv.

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