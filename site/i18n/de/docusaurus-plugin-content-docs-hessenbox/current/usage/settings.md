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

**Settings** → **Personal info** zeigt:

- Ihre Gruppen
- Ihr Speicherkontingent, zum Beispiel **78 GB of 1 TB (8%)**
- **Profile picture** — PNG oder JPG hochladen, aus Files wählen oder entfernen
- **Full name**, **Pronouns**, **Email**, zusätzliche E-Mail-Adressen
- **Phone number**, **Location**, **Date of birth**
- **Language**, **Locale**, **First day of week**, **Timezone**
- **Website**, **X (formerly Twitter)**, **Bluesky**, **Fediverse (e.g.
  Mastodon)**

Profilfelder haben Sichtbarkeitsstufen; der Scope-Button neben einem Feld zeigt,
ob der Wert lokal, föderiert oder öffentlich ist. Über den Scope-Button ändern
Sie, wer ihn sehen kann.

## Weitere Einstellungsseiten

Die Settings-Navigation hat:

- **Personal info**
- **Security**
- **Notifications**
- **Sharing**
- **Appearance and accessibility**
- **Availability**
- **Flow**
- **Privacy**

**Appearance and accessibility** steuert Theme, Kontrast und Schrift.
**Security** verwaltet Sitzungen und Geräte. **Notifications** steuert, welche
Ereignisse Benachrichtigungen auslösen. **Sharing** steuert das Standardverhalten
beim Teilen. **Availability** und **Flow** betreffen Präsenz und automatisierte
Abläufe.

## Settings-Menü

Das **Settings-Menü** oben rechts neben Ihrem Namen bietet:

- **Show QR code for mobile app login**
- **Appearance and accessibility**
- **Settings**
- **Accounts**
- **Help & privacy**
- **Log out**

**Accounts** zeigt Account- und Gerinformationen.

## Kontingent und Speicher

Die Files-Sidebar zeigt das Kontingent, zum Beispiel **78 GB of 1 TB used** mit
einem Fortschrittsbalken. Das genaue Kontingent hängt vom Account ab. Löschen
verschiebt Dateien in **Deleted files**; endgültiges Entfernen gibt Platz frei.

## WebDAV und Sync

Das Dialogfenster **Files settings** zeigt eine **WebDAV URL**:

```text
https://next.hessenbox.de/remote.php/dav/files/<account>/
```

Nutzen Sie sie mit einem WebDAV-Client oder dem Nextcloud-Desktop-Client. Das
Dialogfenster hat **Copy to clipboard** und **How to access files using WebDAV**.

## Tastaturkürzel

Die Files-Kürzel stehen in [Dateien und Ordner](./files#tastaturkürzel-in-files). Häufige:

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
- **Screenreader (NVDA):** Der Lesemodus erlaubt das Bewegen durch die Seite; der
  Fokusmodus ist nötig, um in Felder zu tippen. `h` springt zwischen Überschriften.
- `Escape` verlässt den Fokusmodus des Screenreaders und löscht in der Regel keine
  Formularwerte; schließen Sie ein Dialogfenster mit dem sichtbaren **Close**- oder
  **Cancel**-Button.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
