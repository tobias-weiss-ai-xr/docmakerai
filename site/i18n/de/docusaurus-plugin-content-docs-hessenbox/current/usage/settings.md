---
title: "Einstellungen und Barrierefreiheit"
sidebar_label: "Einstellungen und Barrierefreiheit"
sidebar_position: 7
description: "Profil, Kontingent, WebDAV, Darstellung und Tastaturbedienung in next.hessenbox"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Einstellungen und Barrierefreiheit"
  description="Profil, Kontingent, WebDAV, Darstellung und Tastaturbedienung in next.hessenbox"
  keywords={["next.hessenbox", "Einstellungen", "Barrierefreiheit", "WebDAV", "Kontingent"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Einstellungen und Barrierefreiheit

## Persönliche Informationen

**Einstellungen** → **Persönliche Informationen** zeigt:

- Ihre Gruppen
- Ihr Speicherkontingent, zum Beispiel **78 GB von 1 TB (8%)**
- **Profilbild** — PNG oder JPG hochladen, aus Dateien wählen oder entfernen
- **Vollständiger Name**, **Pronomen**, **E-Mail-Adresse**, zusätzliche
  E-Mail-Adressen
- **Telefonnummer**, **Ort**, **Geburtsdatum**
- **Sprache**, **Gebietsschema**, **Erster Tag der Woche**, **Zeitzone**
- **Webseite**, **X (früher Twitter)**, **Bluesky**, **Fediverse (wie z. B.
  Mastodon)**

Profilfelder haben Sichtbarkeitsstufen; der Button **Ändern des Geltungsbereich von …** neben einem Feld zeigt, ob der Wert lokal, federated oder öffentlich ist. Über diesen Button ändern Sie, wer ihn sehen kann.

![Persönliche Informationen: Profilbild, Details, Sprache, Gebietsschema, erster Wochentag und Zeitzone](../assets/hessenbox-settings-profile-de.jpg)

## Weitere Einstellungsseiten

Die Einstellungsnavigation hat:

- **Persönliche Informationen**
- **Sicherheit**
- **Benachrichtigungen**
- **Teilen**
- **Aussehen und Barrierefreiheit**
- **Verfügbarkeit**
- **Ablauf**
- **Datenschutz**

**Aussehen und Barrierefreiheit** steuert Design, Kontrast und Schrift.
**Sicherheit** verwaltet Sitzungen und Geräte. **Benachrichtigungen** steuert,
welche Ereignisse Benachrichtigungen auslösen. **Teilen** steuert das
Standardverhalten beim Teilen; Einzelheiten finden Sie unter [Freigaben](./sharing).
**Verfügbarkeit** und **Ablauf** betreffen Präsenz und automatisierte Abläufe.

![Aussehen und Barrierefreiheit: System-, helles, dunkles und kontrastreiches Design](../assets/hessenbox-settings-appearance-de.jpg)

## Einstellungen-Menü

Das **Einstellungen-Menü** oben rechts neben Ihrem Namen bietet:

- **QR-Code für die Anmeldung in der Mobile-App anzeigen**
- **Aussehen und Barrierefreiheit**
- **Einstellungen**
- **Konten**
- **Hilfe & Datenschutz**
- **Abmelden**

**Konten** zeigt Account- und Geräteinformationen.

## Kontingent und Speicher

Die Dateien-Sidebar zeigt das Kontingent, zum Beispiel **78 GB von 1 TB
verwendet** mit einem Fortschrittsbalken. Das genaue Kontingent hängt vom Account
ab. Löschen verschiebt Dateien in **Gelöschte Dateien**; endgültiges Entfernen
gibt Platz frei.

## WebDAV und Sync

Das Dialogfenster **Dateien-Einstellungen** zeigt eine **WebDAV-URL**:

```text
https://next.hessenbox.de/remote.php/dav/files/<account>/
```

Nutzen Sie sie mit einem WebDAV-Client oder dem Nextcloud-Desktop-Client. Das
Dialogfenster hat **In die Zwischenablage kopieren** und **So greifen Sie mit
WebDAV auf Dateien zu**.

![WebDAV-Bereich: Kopierbutton und Hilfe-Link](../assets/hessenbox-webdav-de.jpg)

## Tastaturkürzel

Die Dateien-Kürzel stehen in [Dateien und Ordner](./files#tastaturkürzel-in-dateien). Häufige:

- `A` öffnet Dateiaktionen
- `S` schaltet Favorit um
- `D` öffnet Details
- `F2` benennt um
- `Delete` löscht
- `Strg+A` wählt alles aus
- `Escape` hebt die Auswahl auf
- `V` schaltet Grid-Ansicht um
- `?` zeigt die Kürzelliste

## Barrierefreiheit

- Beginnen Sie mit `Strg+Pos1` (`Ctrl+Home`) am Seitenanfang.
- Verlassen Sie sich nicht auf eine feste Tab-Reihenfolge; orientieren Sie sich
  an den Namen, die Sie hören.
- **Für Screenreader** finden Sie Informationen zum Lese- und Fokusmodus im [zentralen Hinweis zur Barrierefreiheit](../intro#barrierefreiheit). `h` springt zwischen Überschriften.
- `Escape` verlässt den Fokusmodus des Screenreaders und löscht in der Regel keine
  Formularwerte; schließen Sie ein Dialogfenster mit dem sichtbaren **Schließen**-
  oder **Abbrechen**-Button.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
