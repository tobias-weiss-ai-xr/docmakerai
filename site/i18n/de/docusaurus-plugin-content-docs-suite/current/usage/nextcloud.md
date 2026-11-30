---
title: "Dateien (Nextcloud)"
sidebar_label: "Dateien (Nextcloud)"
sidebar_position: 30
description: "Die klassische Cloud: Dateien, Teilen und Apps"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Dateien (Nextcloud)"
  description="Die klassische Cloud: Dateien, Teilen und Apps"
  keywords={["Dateien", "Nextcloud", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>


# Dateien (Nextcloud)

[Nextcloud](https://nextcloud.openedusuite.org) ist die klassische Cloud in
der openEduSuite: Öffnen Sie die Kachel **Nextcloud** im
[Portal](/suite/usage/portal), und das Single Sign-on führt Sie direkt hinein —
ein zweites Login gibt es nicht. Diese Instanz spricht Deutsch; die
Bezeichnungen unten sind die, die Sie tatsächlich sehen.

![Nextcloud-Dashboard nach SSO-Anmeldung](../assets/nextcloud.png)

## Das Dashboard

Nach der Anmeldung landen Sie im **Dashboard**. Es begrüßt Sie mit Namen
und zeigt Widgets — **Empfohlene Dateien** listet aktuelle Dateien mit
Pfad und letzter Änderung. **Anpassen** öffnet **Widgets bearbeiten**:
Schalten Sie **Status**, **Wetter**, **Empfohlene Dateien**,
**Neueste Aktivitäten**, **Teams**, **Favorisierte Dateien**, **An diesem Tag** und
**Letzter Status** ein oder aus, je nachdem, was Ihnen nützt.

Ein Einführungsdialog kann über der Seite liegen („Eine
Kollaborationsplattform, mit der Sie die Kontrolle haben"). **Vorherige**,
**Weiter** und **Überspringen** blättern durch ihn hindurch.

## Apps in dieser Nextcloud

Das App-Menü oben links (**Apps-Menü öffnen**) enthält:

- **Dashboard** — die Startseite oben
- **Dateien** — Ihre Dateien und Ordner
- **Office** — Textdokumente, mit Vorlagen wie Leer, Readme, Meeting
  notes und Product plan
- **Fotos** — Ihre Bilder und Videos: **Alle Medien**, **Alben**,
  **Favoriten**, **An diesem Tag**, **Orte** und mehr
- **Teams** — Gruppen, mit denen Sie teilen; **Neues Team** legt eine an
- **Aktivität** — was mit Ihren Dateien geschah
- **App Store** — der öffentliche Nextcloud-Katalog

Chat und Kalender sind nicht Teil dieser Nextcloud. Die Suite betreibt
dafür eigene Dienste: [Element Chat](/suite/usage/chat) für Nachrichten und
[SOGo](/suite/usage/sogo-classic) für Mail und Kalender.

## Arbeiten mit Dateien

**Dateien** öffnet mit **Alle Dateien**. Die linke Navigation bietet:

- **Persönliche Dateien**, **Neueste**, **Favoriten**, **Schlagworte**,
  **Ordnerbaum**, **Gelöschte Dateien**
- **Freigaben** mit **Mit Ihnen geteilt**, **Von Ihnen geteilt** und
  **Über einen Link geteilt**, dazu **Ausstehende Freigaben**,
  **Dateianfragen** und **Gelöschte Freigaben**
- darunter, wie viel Speicher Sie belegen (zum Beispiel „62,6 MB
  verwendet") und **Dateien-Einstellungen**

Die Liste sortiert nach **Name**, **Aktionen**, **Größe** oder
**Geändert**; eine Zeile am Ende zählt zusammen, was in Sicht ist („6
Dateien · 3 Ordner"). Die Schaltfläche **Zur Kachelansicht wechseln**
stellt auf Kacheln um.

**Neu** erstellt und lädt hoch: **Dateien hochladen**,
**Ordner hochladen**, **Neuer Ordner**, **Dateianfrage erstellen** und
**Textdokument**.

Jede Zeile endet mit zwei Schaltflächen: **Freigabeoptionen** und
**Aktionen**. Das Menü **Aktionen** bietet Favoriten
(**Zu den Favoriten hinzufügen**), **Details**, **Schlagworte verwalten**, **Umbenennen**,
**Verschieben oder kopieren**, **Erinnerung erstellen**, **Lokal öffnen**,
**Herunterladen** und **Datei löschen** (bei Ordnern **Ordner löschen**).
Bei Dateien kommen **Ansicht** und **Datei sperren** hinzu.

## Teilen

**Freigabeoptionen** öffnet das Panel mit den Reitern **Teilen**,
**Aktivität** und **Versionen**. Unter **Teilen**:

- **Interne Freigaben** — interne Empfänger suchen („Nach internen
  Empfängern suchen")
- **Andere mit Zugriff** — wer das Element bereits öffnen kann
- **Interner Link** — „Für Personen, die bereits Zugriff haben"
- **Externe Freigaben** — externe Empfänger eintragen
- **Öffentlichen Link erstellen** — ein Link, den jeder damit nutzen kann

## Aktivität

Die App **Aktivität** listet auf, was geschah — etwa „Sie haben …
erstellt" mit Datum und Uhrzeit. **Alle Aktivitäten**, **Von Ihnen**,
**Von anderen** und Themen wie **Dateiänderungen** oder
**Dateifreigaben** filtern die Liste; **Jederzeit** und **Heute** grenzen
den Zeitraum ein.

## Nextcloud oder OpenCloud

Die Suite betreibt bewusst zwei Clouds:

- **[OpenCloud](/suite/usage/files)** — der eigene Dateidienst der Suite; eng
  mit den übrigen Kacheln verzahnt. Erste Wahl für den Alltag.
- **Nextcloud** — der ausgereifte Allrounder mit eigener App-Welt.
  Erste Wahl, wenn Sie eine Nextcloud-spezifische App brauchen oder ihre
  Arbeitsweisen gewohnt sind.

Beide nutzen dasselbe SSO-Konto; die Dateien liegen in jeder getrennt.

Bleibt Ihnen der Dienst verschlossen, erreicht das
[Helpdesk](/suite/usage/helpdesk-create-ticket) seine Betreiber.

## Barrierefreiheit

| Aktion | Taste |
|--------|-------|
| Durch Dateiliste und Werkzeugleiste bewegen | `Tab` |
| Fokussierte Datei oder Ordner öffnen | `Enter` |
| Kopfsuche öffnen | `Strg K` |
| Zurück zum Seitenanfang | `Strg+Pos1` |

- Tastaturnutzer erreichen zuerst Sprunglinks: „Zur App-Navigation
  springen" und „Zum Hauptinhalt springen", dazu eine
  „Tastatur-Navigationshilfe".
- Der Dateibereich ist eine gewöhnliche Liste mit Werkzeugleiste — `Tab`
  geht sie durch, `Enter` öffnet. Die Kopfsuche, „Apps, Dateien,
  Nachrichten und mehr", zeigt ihre Tastenkombination direkt daneben.

- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“
  oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes
  dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene
  Bedienung gilt weiterhin.
