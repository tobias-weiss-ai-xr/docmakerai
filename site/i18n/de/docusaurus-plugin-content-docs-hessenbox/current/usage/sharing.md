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
Öffnen Sie **Sharing options** in der Dateizeile oder **Details** im
**Actions**-Menü.

## Interne Freigaben

Unter **Sharing** → **Internal shares**:

- **Search for internal recipients** findet Personen und Teams im Dienst.
- **Others with access** listet alle, die bereits Zugriff haben.
- **Copy internal link** kopiert einen Link für Personen, die bereits angemeldet
  sind.

Wählen Sie einen Empfänger und bestätigen Sie die Freigabe. Der Empfänger sieht
das Element in **Shared with you**.

## Externe Freigaben und öffentliche Links

Unter **External shares** können Sie externe Empfänger eingeben. Unter
**Link shares** wählen Sie **Create a new share link** (oder **Create public
link**).

Auf dieser Instanz verlangt das Dialogfenster für den öffentlichen Link:

- **Password protection** — ein Passwort eingeben
- **Enable link expiration (enforced)** — ein Ablaufdatum eingeben
- **Create share** / **Cancel**

Nach dem Anlegen erscheint der Link unter **Link shares** mit seiner Adresse und
kann an Empfänger weitergegeben werden. Öffentliche Links erlauben Personen ohne
Account, das geteilte Element zu öffnen — abhängig von Passwort und Ablaufdatum.

## Übersichtsseiten für Freigaben

Der Abschnitt **Shares** in der Files-Sidebar verlinkt auf:

- **Deleted shares** — entfernte Freigaben
- **File requests** — Dateien von anderen anfordern
- **Pending shares** — Freigaben, die auf Annahme warten
- **Shared by link** — alle von Ihnen erstellten öffentlichen Links
- **Shared with others** — Elemente, die Sie geteilt haben
- **Shared with you** — Elemente, die mit Ihnen geteilt wurden

## Dateianfragen

**Create file request** im **New**-Menü erstellt eine Seite, auf der andere Dateien
in einen Ordner hochladen können, ohne den Rest Ihrer Dateien zu sehen. Nutzen Sie
das zum Einsammeln von Dokumenten.

## Barrierefreiheit

- Die Sharing-Sidebar hat die Tabs **Sharing** und **Activity**; die Tab-Namen
  werden angesagt.
- Felder sind benannt: **Search for internal recipients**, **Enter external
  recipients**, **Password protection** und **Enable link expiration (enforced)**.
- `Tab` (ggf. mehrfach), bis Sie das benötigte Feld oder den Button hören.
- `Strg+Pos1` (`Ctrl+Home`) bringt Sie an den Seitenanfang.

Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine Browser-Erweiterung wie Dark Reader.
