---
title: "Fehlerbehebung"
sidebar_label: "Fehlerbehebung"
sidebar_position: 3
description: "Häufige Probleme mit thunderbird-archive beheben: Erweiterung nicht verbunden, fehlende age-CLI, Konfigurationsfehler"
---

# Fehlerbehebung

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