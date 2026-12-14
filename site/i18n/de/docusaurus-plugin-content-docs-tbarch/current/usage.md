---
title: "Verwendung"
sidebar_label: "Verwendung"
sidebar_position: 2
description: "E-Mails mit thunderbird-archive archivieren, durchsuchen und wiederherstellen — Thunderbird-UI, CLI und MCP-Werkzeuge"
---

# Verwendung

Es gibt drei Wege, mit dem Archiv zu arbeiten: die Thunderbird-Oberfläche,
die lokale Weboberfläche/CLI und die MCP-Werkzeuge. Alle schreiben durch
denselben Verschlüsselungs- und Dedup-Pfad, die Ergebnisse sind also
identisch.

## Thunderbird-Oberfläche

Klicken Sie die **Toolbar-Schaltfläche** der Erweiterung, um das Popup zu
öffnen:

- **Status-Punkt** — grün = Erweiterung + Server verbunden, gelb = Server
  läuft, Erweiterung schweigt, rot = Server läuft nicht.
- **Konto/Ordner-Auswahl** + *Unterordner einbeziehen* → *Ordner
  archivieren* archiviert einen Ordner (optional mit Unterordnern).
- **Alle Ordner archivieren** durchläuft jeden Ordner jedes Kontos.
- **Altersfilter** (*älter als 1 Monat … 15 Jahre*) hält aktuelle Mails in
  der Mailbox; Standard ist 15 Jahre (längste, sicherste). Regeln pro Ordner
  überschreiben den Standard.
- **Als „Archiviert" markieren** markiert neu archivierte Nachrichten
  optional mit einem Keyword.
- **Auto-Sweep** archiviert die Posteingänge aller Konten alle 30 Minuten.
- **Nach dem Archivieren löschen** löscht Mails aus Thunderbird *erst, wenn
  der Server das Blob bestätigt hat* — ein `{skipped: true}`-Dedup-Treffer
  zählt als bestätigt. **Ungelesen-Schutz:** eine frisch archivierte, noch
  *ungelesene* Mail bleibt in der Mailbox (sie wird von einem späteren Lauf
  bereinigt, sobald sie gelesen wurde); entfernt werden nur bereits gelesene
  Nachrichten, Dedup-Treffer oder ein explizites erzwungenes Löschen.
  Deaktivieren für reines Kopieren.

Kontextmenü auf markierten Nachrichten: **„Verschlüsselt archivieren"**.

Der Fortschritt erscheint als Badge (`n/total`, dann ✓/!); die
Zusammenfassung des letzten Laufs steht in der Popup-Fußzeile.

## Suchen und lesen

```sh
bun run src/cli.ts search rechnung            # Treffer in Datum/Absender/Betreff/Empfänger
bun run src/cli.ts show 9089ff12cbaa          # vollständige Rohnachricht per Hash-Präfix
bun run src/cli.ts open 9089ff12cbaa          # entschlüsseln + im Standard-Mailprogramm öffnen
bun run src/cli.ts reindex                    # lokalen Header-Index neu aufbauen
bun run src/ui.ts                             # lokale Weboberfläche (nur Loopback)
```

Der Header-Index wird lokal unter
`~/.cache/thunderbird-archive/index-<dir-hash>.json` zwischengespeichert —
niemals im Sync-Ordner. Nachrichtentexte werden pro Anfrage entschlüsselt
und nie auf der Festplatte zwischengespeichert.

![Suche im Archiv](./assets/archive-search.png)

![Entschlüsselte Nachrichtenansicht](./assets/archive-message.png)

## MCP-Werkzeuge

| Werkzeug | Beschreibung |
|---|---|
| `list_accounts` / `list_folders` / `list_messages` / `fetch_message` | Mails über Thunderbird lesen (markiert nichts als gelesen) |
| `archive_email` | Eine Nachricht holen und als alter-verschlüsselten Blob archivieren |
| `archive_sweep` | Jeden Ordner durchlaufen (löscht nur bei explizitem `deleteAfter: true`) |
| `search_archive` | Suche nach Betreff/Absender/Empfänger/Datum — **benötigt `key_file`** (entschlüsselter Header-Index) |
| `get_archived_message` | Einen Blob entschlüsseln, Header + Textkörper zurückgeben — **benötigt `key_file`** |
| `restore_email` | Den Hash eines Blobs prüfen und ihn in einen Ordner zurückimportieren — **benötigt `key_file`** |
| `verify_archive` | Prüfen, dass jeder Blob entschlüsselbar ist und zu seinem Hash passt — **benötigt `key_file`** |

Die vier entschlüsselnden Werkzeuge (`search_archive`, `get_archived_message`,
`restore_email`, `verify_archive`) benötigen die Einstellung `key_file`; ohne
sie geben sie `no key_file configured` zurück. `archive_email` /
`archive_sweep` funktionieren ohne sie (nur Verschlüsselung), aber dann
verlässt sich die Deduplizierung auf Blob-Dateinamen statt die
Klartext-Hashes kryptografisch zu bestätigen.

## Wiederherstellen

```sh
bun run src/cli.ts restore <sha-präfix> <folderId>
```

Wiederherstellungen entschlüsseln den Blob, prüfen seinen Inhalts-Hash und
importieren ihn über `messages.import` zurück. Wiederherstellungen berühren
`state.jsonl` nicht.

## Semantik, die man kennen sollte

- **Append-only:** archivierte Nachrichten werden nie überschrieben oder
  gelöscht.
- **Dedup:** Der Blob-Name ist der sha256 des Klartexts; zweimaliges
  Archivieren ist ein No-op (`{skipped: true}`).
- **Fetch ist unberührt:** Archivieren markiert keine Mails als gelesen.
- **Privatsphäre:** `state.jsonl` und der Sync-Ordner enthalten keinen
  Betreff, keinen Absender und keinen Text — nur opake Blobs plus einen
  kleinen Index aus internen IDs, Konto, Ordner, Thunderbird-Nachrichten-ID,
  Blob-Hash und Pfad.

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