---
title: "Kalender — Import & Export (iCal)"
description: "Kalender mit dem iCal-Format (.ics) in SOGo 6 importieren und exportieren"
sidebar_label: "Import & Export (iCal)"
---
import VideoFallback from '@site/src/components/VideoFallback';

# Kalender — Import & Export (iCal)

Teilen Sie Ihren Kalender mit anderen, indem Sie ihn als iCal-Datei exportieren, oder importieren Sie Kalender aus anderen Anwendungen in SOGo.

## Voraussetzungen

- Ein SOGo 6-Konto mit gültigen Anmeldedaten
- Sie sind bei SOGo 6 angemeldet

## Schritt-für-Schritt-Anleitung

### Schritt 1: Kalendermodul öffnen

Klicken Sie oben in der Navigationsleiste auf **Kalender**, um die Kalenderansicht zu öffnen.

### Schritt 2: Dreipunkt-Menü des Kalenders öffnen

Klicken Sie in der Kalenderliste auf das **Dreipunkt-Menü** (⋯) neben dem
Kalender — jeder Kalender hat sein eigenes Menü mit Link, Import und Export.

![Das Dreipunkt-Menü eines Kalenders mit Get Calendar Link, Import Calendar und Export Calendar](./assets/calendar-ical.png)

<VideoFallback
  srcMp4="/docmakerai/clips/calendar-ical.mp4"
  poster="/docmakerai/clips/calendar-ical.png"
  captions="/docmakerai/clips/calendar-ical-de.vtt"
  captionsLang="de"
  captionsLabel="Deutsche Untertitel"
  alt="Kurzclip: Dreipunkt-Menü eines Kalenders in SOGo 6 öffnen"
  width="640"
  height="400"
/>

### Schritt 3: Kalender exportieren

1. Wählen Sie im Dreipunkt-Menü des Kalenders **Export Calendar**
2. Der Kalender wird als `.ics`-Datei (iCal) heruntergeladen

### Schritt 4: Kalender importieren

1. Wählen Sie im Dreipunkt-Menü des Zielkalenders **Import Calendar**
2. Klicken Sie auf **Choose .ics file** und wählen Sie die Datei aus, die Sie importieren möchten
3. Klicken Sie auf **Import Calendar**, um den Import zu starten

:::info
iCal (`.ics`) ist ein Standard-Kalenderdateiformat, das von den meisten Kalenderanwendungen unterstützt wird, einschließlich Google Kalender, Microsoft Outlook und Apple Kalender.
:::

## Importoptionen

Der Import-Dialog bietet keine Optionen: Die Ereignisse aus der gewählten
`.ics`-Datei werden in den Kalender importiert, über dessen Menü Sie den
Import gestartet haben.

:::warning
Der Import eines Kalenders mit Hunderten von Ereignissen kann mehrere Minuten dauern. Schließen Sie die Seite nicht, während der Import läuft.
:::

## Freigabe über iCal

Um Ihren Kalender in einer anderen Anwendung (z. B. auf dem Smartphone) zu abonnieren, benötigen Sie die Kalender-URL:

1. Öffnen Sie das **Dreipunkt-Menü** (⋯) des gewünschten Kalenders
2. Wählen Sie **Get Calendar Link** — der Dialog zeigt die Abo-URL (sie steht nicht im Export-Dialog)
3. Teilen Sie die URL mit anderen; sie können Ihren Kalender damit in ihrer eigenen Anwendung abonnieren

## Fehlerbehebung

| Problem | Mögliche Ursache | Lösung |
|---------|-----------------|--------|
| Import Calendar nicht sichtbar | Falsches Menü geöffnet | Nutzen Sie das Dreipunkt-Menü (⋯) eines Kalenders in der Kalenderliste — nicht die Symbolleiste |
| Import schlägt fehl | Ungültiges `.ics`-Dateiformat | Überprüfen Sie, ob die Datei in einer Kalenderanwendung geöffnet werden kann |
| Exportdatei ist leer | Kalender hat keine Ereignisse | Fügen Sie vor dem Export Ereignisse zum Kalender hinzu |

## Fazit

Sie haben erfolgreich gelernt, wie Sie Kalender im iCal-Format in SOGo 6 importieren und exportieren.
## Barrierefreiheit

### Tastaturnavigation

Diese Anwendung unterstützt die Tastaturnavigation. Keine Maus erforderlich.

| Aktion | Tastenkombination | Hinweise |
|--------|-------------------|----------|
| Module navigieren | `Tab` / `Umschalt+Tab` | Wechselt zwischen Bereichen |
| Auswählen/Aktivieren | `Eingabetaste` oder `Leertaste` | Link oder Schaltfläche aktivieren |
| Abbrechen/Schließen | `Escape` | Aktuelle Aktion abbrechen |
| Listen navigieren | `Pfeiltasten` | Durch Einträge bewegen |

**Reihenfolge der Screenreader-Navigation:**
1. Modul-Navigation → `Tab` zum Betreten
2. Modulinhalte → `Pfeiltasten` zum Navigieren
3. Aktionsschaltflächen → `Leertaste` oder `Eingabetaste` zum Aktivieren
4. Formulare → `Tab` zwischen Feldern, Pfeiltasten für Dropdowns

### Hochkontrastmodus

SOGo unterstützt den Hochkontrast- und Dunkelmodus. Aktivierung über Benutzereinstellungen oder systemweite Barrierefreiheitseinstellungen:
- **Windows:** `Win+Strg+C` schaltet den Hochkontrast um
- **macOS:** Systemeinstellungen → Bedienungshilfen → Anzeige → Kontrast erhöhen
- **Browser-Erweiterungen:** Dark Reader, High Contrast (Chrome)

- **Orientierung:** verlieren Sie Ihren Platz, drücken Sie `Strg+Pos1`, um zum
  Seitenanfang zurückzukehren und von dort weiterzunavigieren.
