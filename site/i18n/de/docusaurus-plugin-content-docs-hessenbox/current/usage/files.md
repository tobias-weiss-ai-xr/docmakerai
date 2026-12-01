---
title: "Dateien und Ordner"
sidebar_label: "Dateien und Ordner"
sidebar_position: 2
description: "Dateien in next.hessenbox hochladen, anlegen, organisieren, teilen und löschen"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Dateien und Ordner"
  description="Dateien in next.hessenbox hochladen, anlegen, organisieren, teilen und löschen"
  keywords={["next.hessenbox", "Dateien", "Ordner", "Upload", "WebDAV"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Dateien und Ordner

Die **Files**-App ist Ihr persönlicher Cloud-Speicher. Sie öffnet bei **All
files** und zeigt Ordner und Dateien in einer Tabelle mit den Spalten **Name**,
**Size** und **Modified**.

## Ansichten

Die linke Sidebar hat diese Ansichten:

- **All files** — alles in Ihrem persönlichen Speicher
- **Personal files** — nur Ihre eigenen Dateien
- **Recent** — zuletzt geänderte Dateien
- **Favorites** — Ordner und Dateien, die Sie als Favoriten markiert haben
- **Shares** — mit den Unterseiten **Deleted shares**, **File requests**,
  **Pending shares**, **Shared by link**, **Shared with others** und
  **Shared with you**
- **Folder tree** — die Ordnerhierarchie
- **Deleted files** — der Papierkorb

Die Sidebar zeigt außerdem das Speicherkontingent und **Files settings**.

## Anlegen und hochladen

Wählen Sie **New** in der Hauptansicht. Das Menü bietet:

- **Upload from device** — **Upload files** oder **Upload folders**
- **Create new** — **New folder**, **Create file request**, **New document**,
  **New presentation**, **New spreadsheet**, **New text file**, **New PDF form**,
  **Create templates folder** und **Add folder description**

Beim Hochladen öffnet sich die Dateiauswahl Ihres Computers; die gewählten Dateien
landen im aktuellen Ordner. Beim Anlegen eines Ordners geben Sie einen Namen ein;
beim Anlegen eines Dokuments öffnet sich der passende Editor.

## Mit Dateien und Ordnern arbeiten

Öffnen Sie eine Zeile über den Ordnernamen, um in einen Ordner zu wechseln. Das
**Actions**-Menü eines Ordners bietet:

- **Add to favorites**
- **Details**
- **Rename**
- **Move or copy**
- **Set reminder**
- **Open locally**
- **Download**
- **Delete folder**

Dateien haben ein ähnliches Actions-Menü mit Download und Löschen. Die
Details-Sidebar hat die Tabs **Sharing** und **Activity**.

Mit **Filters** grenzen Sie die Liste ein, mit **Switch to grid view** ändern Sie
das Layout, und das Suchfeld **Search here …** findet Dateien. Die Ansicht ist
nach **Name**, **Size** und **Modified** sortierbar.

## Favoriten und Papierkorb

Markieren Sie einen Ordner oder eine Datei als Favorit, um sie in **Favorites** zu
halten. Löschen verschiebt eine Datei in **Deleted files**; dort stellen Sie sie
wieder her oder entfernen sie endgültig.

## WebDAV und Desktop-Sync

Das Dialogfenster **Files settings** zeigt eine **WebDAV URL**, zum Beispiel:

```text
https://next.hessenbox.de/remote.php/dav/files/<account>/
```

Nutzen Sie diese URL mit einem WebDAV-Client oder dem Nextcloud-Desktop-Client, um
Ihre Dateien auf einen lokalen Computer zu synchronisieren. Das Dialogfenster hat
außerdem **Copy to clipboard** und einen Link **How to access files using WebDAV**.

## Files settings

Das Dialogfenster **Files settings** gruppiert Optionen unter:

- **General** — Favoriten zuerst, Ordner vor Dateien, Ordnerbaum-Ansicht, Standardansicht
- **Appearance** — versteckte Dateien, Dateityp-Spalte, Dateiendungen, Bildvorschauen zuschneiden
- **Additional settings** — Empfehlungen, Ordnerbeschreibung
- **Warnings** — Warnung vor Änderung der Dateiendung, Warnung vor dem Löschen
- **WebDAV**
- **Keyboard shortcuts**

## Tastaturkürzel in Files

Das Dialogfenster listet:

| Aktion | Taste |
|--------|-------|
| Dateiaktionen | `A` |
| Favorit hinzufügen/entfernen | `S` |
| Details-Sidebar öffnen | `D` |
| Umbenennen | `F2` |
| Löschen | `Delete` |
| Alle Dateien auswählen | `Strg` + `A` |
| Auswahl aufheben | `Escape` |
| Auswählen/abwählen | `Strg` + `Leertaste` |
| Bereich auswählen | `Strg` + `Shift` + `Leertaste` |
| Zum übergeordneten Ordner | `Alt` + `↑` |
| Datei darüber/darunter | `↑` / `↓` |
| Links/rechts im Grid | `←` / `→` |
| Grid-Ansicht umschalten | `V` |
| Kürzel anzeigen | `?` |

## Barrierefreiheit

- Tabellen werden mit ihren Spaltenüberschriften angesagt; die Sortierbuttons
  **Name**, **Size** und **Modified** ändern die Reihenfolge.
- Buttons sind benannt, zum Beispiel **Open folder …**, **Sharing options** und
  **Actions**. `Tab` (ggf. mehrfach), bis Sie den gewünschten Button hören.
- `Strg+Pos1` (`Ctrl+Home`) bringt Sie an den Seitenanfang.

Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine Browser-Erweiterung wie Dark Reader.
