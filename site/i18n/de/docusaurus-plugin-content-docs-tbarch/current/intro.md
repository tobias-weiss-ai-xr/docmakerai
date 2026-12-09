---
title: "thunderbird-archive – Überblick"
sidebar_label: "Überblick"
sidebar_position: 0
slug: /
description: "Alter-verschlüsseltes, inhaltsadressiertes E-Mail-Archiv für Thunderbird — was es ist und wo seine Dokumentation liegt"
---

# thunderbird-archive

thunderbird-archive ist eine Thunderbird-WebExtension plus FastMCP-Server, die
E-Mails als **alter-verschlüsselte, inhaltsadressierte Blobs** archiviert. Sie
holt rohe RFC822-Nachrichten aus Thunderbird über eine lokale HTTP-Polling-
Brücke und schreibt jede als `<archive_dir>/<sha256-des-Klartexts>.age` —
entschlüsselbar nur mit dem eigenen age-Geheimnis.

Der Designpunkt: Das Archiv kann in einem **Cloud-Sync-Ordner** liegen
(Nextcloud, Syncthing, …), ohne dass E-Mail-Klartext dort in lesbarer Form für
Dritte entsteht. Der Sync-Ordner enthält nur opake `.age`-Dateien plus eine
kleine `state.jsonl`-Indexdatei (Hashes und IDs — nie Betreff, Absender oder
Text).

Dieser Abschnitt ist die Dokumentations-Landingpage innerhalb von docmakerai.
Die maßgebliche, versionskontrollierte Dokumentation lebt im
[thunderbird-archive-Repository](https://github.com/tobias-weiss-ai-xr/thunderbird-archive)
— dort ist die Quelle der Wahrheit.

## Was es tut

- **Verschlüsselt vor dem Schreiben.** Jede Nachricht wird mit dem eigenen
  age-Öffentlichen Schlüssel verschlüsselt, bevor sie die Festplatte berührt.
- **Inhaltsadressiert und append-only.** Der Blob-Name ist der sha256 des
  Klartexts: dasselbe Message zweimal zu archivieren ist ein No-op (Dedup),
  und nichts wird jemals überschrieben oder gelöscht.
- **Über MCP erreichbar.** Ein MCP-Server stellt Archivierung, Suche und
  Wiederherstellung jedem MCP-Client bereit (Claude Desktop, VS Code, …).
- **Thunderbird-UI.** Toolbar-Popup und Kontextmenü für Ordner- oder
  Komplettdurchläufe mit Altersfilter und optionalem Auto-Sweep.

![Das Extension-Popup — das Kontrollzentrum](./assets/extension-popup.png)

## Wo es weitergeht

- **Alles installieren (Extension, Server, Konfiguration):**
  [Installation](./installation.md)
- **E-Mails archivieren, suchen, wiederherstellen:**
  [Verwendung](./usage.md)
- **Probleme lösen:**
  [Fehlerbehebung](./troubleshooting.md)

## Barrierefreiheit

- Die Links oben sind einfache Listen — `Tab` durchläuft sie in Lesereihen-
  folge; jeder Linktext sagt, wohin er führt.
- Screenshots haben beschreibenden Alt-Text; die gezeigten Informationen
  wiederholen sich im umgebenden Text.
- `Strg+Pos1` springt an den Seitenanfang zurück.