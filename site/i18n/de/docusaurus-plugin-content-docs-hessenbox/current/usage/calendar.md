---
title: "Kalender"
sidebar_label: "Kalender"
sidebar_position: 4
description: "Termine anlegen, Kalender verwalten und Kalender teilen in next.hessenbox"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Kalender"
  description="Termine anlegen, Kalender verwalten und Kalender teilen in next.hessenbox"
  keywords={["next.hessenbox", "Kalender", "Termine", "Terminpläne"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Kalender

Die **Kalender**-App öffnet in einer Monatsansicht. Die linke Sidebar hat einen
Datumsauswähler, **Vorheriger Monat**, **Nächster Monat**, **Neuen Termin
erstellen**, **Heute**, ein Suchfeld **Termine filtern …** und die Kalenderliste.

Kalender erscheinen unter **Meine Kalender** (zum Beispiel **Geburtstage von
Kontakten**, **Persönlich** und aus Deck geteilte Kalender), unter
**Besprechungsvorschläge** und unter **Terminpläne**. Jeder Kalender hat
**Kalender bearbeiten** oder **Kalender bearbeiten und teilen** und einen
**Neu erstellen**-Button.

## Termin anlegen

Wählen Sie **Neuen Termin erstellen** oder klicken Sie auf einen Zeitbereich im
Grid.

Der einfache Editor fragt nach:

- **Titel**
- **Startdatum** und **Startzeit**
- **Enddatum** und **Endzeit**
- **Change time zone (current: Europe/Berlin)** — die aktuelle Zeitzone wird angezeigt
- **Ganztägig**
- **Ort**
- **Beschreibung**
- **Teilnehmer** — Personen suchen
- **Speichern**

![Einfacher Termineditor: Titel, Start- und Enddatum/-zeit, Zeitzone, Ort und Beschreibung](../assets/hessenbox-calendar-event-de.jpg)

Über **Weitere Einzelheiten** öffnet sich der ausführliche Editor. Er ergänzt:

- **Erinnerung hinzufügen**
- **Wiederholt sich nicht** / Wiederholung
- **Status**
- **Anzeigen, wenn geteilt** (vollständiger oder eingeschränkter Termin)
- **Anzeigen als** (zum Beispiel „Beschäftigt“)
- **Kategorien**
- **Farbauswahl**
- **Anhänge** (z. B. „Keine Anhänge“)

![Detaillierter Termineditor: Erinnerung, Status, Anzeige, Kategorien, Farbe und Anhänge](../assets/hessenbox-calendar-details-de.jpg)

## Kalender verwalten

Mit **Kalender bearbeiten** / **Kalender bearbeiten und teilen** benennen Sie einen
Kalender um, ändern Farbe, teilen oder löschen ihn. **Kalender-Einstellungen**
öffnet die App-Einstellungen. **Papierkorb** enthält gelöschte Termine.

## Terminpläne

Terminpläne sind öffentliche Buchungsseiten, die aus Ihrem Kalender entstehen.
Siehe [Terminpläne](./appointment-schedules) für Anlegen und Teilen.

## Barrierefreiheit

- Das Kalender-Grid ist eine Tabelle mit Wochentags- und Tageszellen. Der
  Datumsauswähler, **Vorheriger Monat**, **Nächster Monat** und **Heute** sind
  benannte Buttons.
- Im Termin-Editor sind die Felder **Titel**, **Startdatum**, **Startzeit**,
  **Enddatum**, **Endzeit**, **Ort**, **Beschreibung** und **Teilnehmer**.
  `Tab` (ggf. mehrfach), bis Sie das Feld hören.
- `Strg+Pos1` (`Ctrl+Home`) bringt Sie an den Seitenanfang.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
