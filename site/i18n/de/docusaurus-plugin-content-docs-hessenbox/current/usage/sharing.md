---
title: "Freigaben"
sidebar_label: "Freigaben"
sidebar_position: 3
description: "Dateien mit Personen, Teams und öffentlichen Links in next.hessenbox teilen"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Freigaben"
  description="Dateien mit Personen, Teams und öffentlichen Links in next.hessenbox teilen"
  keywords={["next.hessenbox", "Freigaben", "öffentlicher Link", "Dateianfragen"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Freigaben

Freigaben werden in der Details-Sidebar einer Datei oder eines Ordners verwaltet.
Öffnen Sie **Freigabeoptionen** in der Dateizeile oder **Details** im
**Aktionen**-Menü.

## Interne Freigaben

Unter **Teilen** → **Interne Freigaben**:

- **Nach internen Empfängern suchen** findet Personen und Teams im Dienst.
- **Andere mit Zugriff** listet alle, die bereits Zugriff haben.
- **Internen Link kopieren** kopiert einen Link für Personen, die bereits
  angemeldet sind.

![Interne Freigaben: Nach internen Empfängern suchen, Zugriffsliste und internen Link kopieren](../assets/hessenbox-sharing-internal-de.jpg)

Wählen Sie einen Empfänger und bestätigen Sie die Freigabe. Der Empfänger sieht
das Element in **Mit Ihnen geteilt**.

## Externe Freigaben und öffentliche Links

Unter **Externe Freigaben** können Sie externe Empfänger eingeben. Unter
**Linkfreigaben** wählen Sie **Neuen Freigabe-Link erstellen** (oder
**Öffentlichen Link erstellen**). Informationen zur WebDAV-Verbindung Ihrer
Dateien finden Sie unter [Einstellungen und Barrierefreiheit](./settings).

Auf dieser Instanz verlangt das Dialogfenster für den öffentlichen Link:

- **Passwortschutz** — ein Passwort eingeben
- **Ablaufdatum des Links aktivieren (erzwungen)** — ein Ablaufdatum eingeben
- **Freigabe erstellen** / **Abbrechen**

![Dialog für öffentliche Links: Passwortschutz und erzwungenes Ablaufdatum](../assets/hessenbox-sharing-link-de.jpg)

Nach dem Anlegen erscheint der Link unter **Linkfreigaben** mit seiner Adresse und
kann an Empfänger weitergegeben werden. Öffentliche Links erlauben Personen ohne
Account, das geteilte Element zu öffnen — abhängig von Passwort und Ablaufdatum.

## Übersichtsseiten für Freigaben

Der Abschnitt **Freigaben** in der Dateien-Sidebar verlinkt auf:

- **Ausstehende Freigaben** — Freigaben, die auf Annahme warten
- **Dateianfragen** — Dateien von anderen anfordern
- **Gelöschte Freigaben** — entfernte Freigaben
- **Mit Ihnen geteilt** — Elemente, die mit Ihnen geteilt wurden
- **Über einen Link geteilt** — alle von Ihnen erstellten öffentlichen Links
- **Von Ihnen geteilt** — Elemente, die Sie geteilt haben

## Dateianfragen

**Dateianfrage erstellen** im **Neu**-Menü erstellt eine Seite, auf der andere
Dateien in einen Ordner hochladen können, ohne den Rest Ihrer Dateien zu sehen.
Nutzen Sie das zum Einsammeln von Dokumenten.

## Barrierefreiheit

- Die Freigaben-Sidebar hat die Tabs **Teilen** und **Aktivität**; die Tab-Namen
  werden angesagt.
- Felder sind benannt: **Nach internen Empfängern suchen**, **Externe Empfänger
  eingeben**, **Passwortschutz** und **Ablaufdatum des Links aktivieren
  (erzwungen)**.
- `Tab` (ggf. mehrfach), bis Sie das benötigte Feld oder den Button hören.
- `Strg+Pos1` (`Ctrl+Home`) bringt Sie an den Seitenanfang.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
