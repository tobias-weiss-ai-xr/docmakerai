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

Die **Dateien**-App ist Ihr persönlicher Cloud-Speicher. Sie öffnet bei **Alle
Dateien** und zeigt Ordner und Dateien in einer Tabelle mit den Spalten **Name**,
**Größe** und **Geändert**.

## Ansichten

Die linke Sidebar hat diese Ansichten:

- **Alle Dateien** — alles in Ihrem persönlichen Speicher
- **Persönliche Dateien** — nur Ihre eigenen Dateien
- **Neueste** — zuletzt geänderte Dateien
- **Favoriten** — Ordner und Dateien, die Sie als Favoriten markiert haben
- **Freigaben** — mit den Unterseiten **Ausstehende Freigaben**,
  **Dateianfragen**, **Gelöschte Freigaben**, **Mit Ihnen geteilt**,
  **Über einen Link geteilt** und **Von Ihnen geteilt**
- **Ordnerbaum** — die Ordnerhierarchie
- **Gelöschte Dateien** — der Papierkorb

Die Sidebar zeigt außerdem das Speicherkontingent und **Dateien-Einstellungen**.

## Anlegen und hochladen

Wählen Sie **Neu** in der Hauptansicht. Das Menü bietet:

- **Dateien hochladen** oder **Ordner hochladen**
- **Neuer Ordner**
- **Dateianfrage erstellen**
- **Neues Dokument**, **Neue Präsentation**, **Neue Tabelle**,
  **Neue Textdatei** und **Neues PDF-Formular**
- **Vorlagenordner erstellen**
- **Ordnerbeschreibung hinzufügen**

![Neu-Menü: Dateien oder Ordner hochladen und neue Elemente anlegen](../assets/hessenbox-files-new-de.jpg)

Beim Hochladen öffnet sich die Dateiauswahl Ihres Computers; die gewählten Dateien
landen im aktuellen Ordner. Beim Anlegen eines Ordners geben Sie einen Namen ein;
beim Anlegen eines Dokuments öffnet sich der passende Editor.

## Mit Dateien und Ordnern arbeiten

Öffnen Sie eine Zeile über den Ordnernamen, um in einen Ordner zu wechseln. Das
**Aktionen**-Menü eines Ordners bietet:

- **Zu Favoriten hinzufügen**
- **Details**
- **Umbenennen**
- **Verschieben oder kopieren**
- **Erinnerung setzen**
- **Lokal öffnen**
- **Herunterladen**
- **Ordner löschen**

![Aktionen-Menü eines Ordners: Favorit, Details, Umbenennen, Verschieben, Erinnerung, lokal öffnen, Herunterladen und Löschen](../assets/hessenbox-file-actions-de-main.jpg)

Dateien haben ein ähnliches Aktionen-Menü mit Herunterladen und Löschen. Die
Details-Sidebar hat die Tabs **Teilen** und **Aktivität**.

Mit **Filter** grenzen Sie die Liste ein, mit **Zur Kachelansicht wechseln** ändern
Sie das Layout, und das Suchfeld **Hier suchen …** findet Dateien. Die Ansicht ist
nach **Name**, **Größe** und **Geändert** sortierbar.

## Favoriten und Papierkorb

Markieren Sie einen Ordner oder eine Datei als Favorit, um sie in **Favoriten** zu
halten. Löschen verschiebt eine Datei in **Gelöschte Dateien**; dort stellen Sie sie
wieder her oder entfernen sie endgültig.

## WebDAV und Desktop-Sync

Das Dialogfenster **Dateien-Einstellungen** zeigt eine **WebDAV-URL**, zum Beispiel:

```text
https://next.hessenbox.de/remote.php/dav/files/<account>/
```

Nutzen Sie diese URL mit einem WebDAV-Client oder dem Nextcloud-Desktop-Client, um
Ihre Dateien auf einen lokalen Computer zu synchronisieren. Das Dialogfenster hat
außerdem **In die Zwischenablage kopieren** und einen Link **So greifen Sie mit
WebDAV auf Dateien zu**.

## Dateien-Einstellungen

Das Dialogfenster **Dateien-Einstellungen** gruppiert Optionen unter:

- **Allgemein** — Favoriten zuerst, Ordner vor Dateien, Ordnerbaum-Ansicht, Standardansicht
- **Aussehen** — versteckte Dateien, Dateityp-Spalte, Dateiendungen, Bildvorschauen zuschneiden
- **Zusätzliche Einstellungen** — Empfehlungen, Ordnerbeschreibung
- **Warnungen** — Warnung vor Änderung der Dateiendung, Warnung vor dem Löschen
- **WebDAV**
- **Tastaturkürzel**

## Tastaturkürzel in Dateien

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
  **Name**, **Größe** und **Geändert** ändern die Reihenfolge.
- Buttons sind benannt, zum Beispiel **Ordner … öffnen**, **Freigabeoptionen** und
  **Aktionen**. `Tab` (ggf. mehrfach), bis Sie den gewünschten Button hören.
- `Strg+Pos1` (`Ctrl+Home`) bringt Sie an den Seitenanfang.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
