---
title: "Kontakte — Import & Export"
description: "Kontakte mit dem vCard-Format in SOGo 6 übertragen"
sidebar_label: "Import & Export"
---
import VideoFallback from '@site/src/components/VideoFallback';

# Kontakte — Import & Export

Migrieren Sie Kontakte zwischen Anwendungen mit vCard-Import/Export.

## Voraussetzungen

- Ein SOGo 6-Konto mit gültigen Anmeldedaten
- Sie sind bei SOGo 6 angemeldet

## Schritt-für-Schritt-Anleitung

### Schritt 1: Kontaktmodul öffnen

Klicken Sie oben in der Navigationsleiste auf **Kontakte**, um das Adressbuch zu öffnen.

### Schritt 2: Dreipunkt-Menü des Adressbuchs öffnen

Klicken Sie in der Seitenleiste auf das **Dreipunkt-Menü** (⋯) eines
Adressbuchs — Import und Export wirken auf das ausgewählte Buch.

![Das Dreipunkt-Menü eines Adressbuchs mit den Aktionen Import und Export](./assets/contacts-import-export.png)

<VideoFallback
  srcMp4="/docmakerai/clips/contacts-import-export.mp4"
  poster="/docmakerai/clips/contacts-import-export.png"
  captions="/docmakerai/clips/contacts-import-export-de.vtt"
  captionsLang="de"
  captionsLabel="Deutsche Untertitel"
  alt="Kurzclip: Dreipunkt-Menü eines Adressbuchs in SOGo 6 öffnen"
  width="640"
  height="400"
/>

### Schritt 3: Kontakte exportieren

1. Wählen Sie **Export** aus dem Dreipunkt-Menü des Adressbuchs
2. Wählen Sie das Exportformat — **vCard 3.0** (Voreinstellung), **vCard 4.0**, **LDIF** oder **JSON**
3. Klicken Sie auf **Start export** — die Kontakte werden als Datei heruntergeladen

Der Export umfasst immer das gesamte Adressbuch.

### Schritt 4: Kontakte importieren

1. Wählen Sie **Import** aus dem Dreipunkt-Menü des Zieladressbuchs
2. Wählen Sie unter **Import target**, wohin die Kontakte importiert werden
3. Wählen Sie unter **File format** das Format Ihrer Datei — **JSON**, **vCard 3.0**, **vCard 4.0** oder **LDIF**
4. Wählen Sie die hochzuladende Datei aus
5. Klicken Sie auf **Start import**

:::info
vCard (`.vcf`) ist das Standardformat zum Teilen von Kontakten zwischen Anwendungen wie Microsoft Outlook, Apple Kontakte, Gmail und mehr.
:::

## Importoptionen

Der Dialog **Import** bietet:

| Option | Auswahl | Voreinstellung |
|--------|---------|----------------|
| **Import target** | Die Adressbücher, in die Sie schreiben dürfen | Das ausgewählte Adressbuch |
| **File format** | JSON, vCard 3.0, vCard 4.0, LDIF | JSON |
| **File** | Die hochzuladende Datei | — |

Es gibt keine Duplikatbehandlung: Importieren Sie die Datei in ein leeres
Adressbuch, wenn Sie Duplikate vermeiden möchten.

## Exportoptionen

| Format | Beschreibung |
|--------|--------------|
| **vCard 3.0** | Standard-vCard-Format, das fast jede Kontakte-Anwendung versteht (Voreinstellung) |
| **vCard 4.0** | Neueres vCard-Format mit erweiterten Feldern |
| **LDIF** | LDAP Data Interchange Format, z. B. für Verzeichnisdienste |
| **JSON** | Strukturierter Datenaustausch |

:::tip
Um Ihr gesamtes Adressbuch zu sichern, exportieren Sie regelmäßig alle Kontakte in eine vCard-Datei und speichern Sie diese an einem sicheren Ort.
:::

## Fehlerbehebung

| Problem | Mögliche Ursache | Lösung |
|---------|-----------------|--------|
| Import/Export-Aktionen nicht sichtbar | Funktion nicht aktiviert | Kontaktieren Sie Ihren Administrator |
| Import schlägt fehl | Falsches Dateiformat gewählt | Prüfen Sie unter **File format**, ob das Format zu Ihrer Datei passt (JSON, vCard 3.0, vCard 4.0, LDIF) |
| Kontakte erscheinen doppelt | Dieselbe Datei mehrfach importiert | Importieren Sie in ein leeres Adressbuch, oder löschen Sie die Duplikate |
| Bestimmte Felder fehlen | Formatinkompatibilität | Konvertieren Sie die vCard in das vCard 3.0-Format und wiederholen Sie den Vorgang |

## Fazit

Sie haben erfolgreich gelernt, wie Sie Kontakte im vCard-Format in SOGo 6 importieren und exportieren.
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
