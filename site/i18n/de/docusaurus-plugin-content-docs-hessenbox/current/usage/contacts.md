---
title: "Kontakte"
sidebar_label: "Kontakte"
sidebar_position: 5
description: "Adressbücher, Kontaktgruppen und Teams in next.hessenbox verwalten"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Kontakte"
  description="Adressbücher, Kontaktgruppen und Teams in next.hessenbox verwalten"
  keywords={["next.hessenbox", "Kontakte", "Adressbücher", "Teams"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Kontakte

Die **Kontakte**-App verwaltet Adressbücher, Kontaktgruppen und Teams.

## Adressbücher

Die Sidebar bietet **Kontakte importieren**, **Neuer Kontakt**, **Alle Kontakte**,
einen **Adressbuch hinzufügen**-Button und Ihre Adressbücher. Ist ein Adressbuch
leer, zeigt die Seite **Es gibt noch keine Kontakte** mit einem **Kontakt
erstellen**-Button.

**Kontakte importieren** nimmt eine Kontaktdatei (zum Beispiel vCard oder CSV) und
fügt die Einträge einem Adressbuch hinzu.

## Kontaktgruppen

**Add contact group** legt eine Gruppe innerhalb eines Adressbuchs an. In der deutschen Oberfläche bleibt dieser Button teilweise englisch.
Nutzen Sie Gruppen, um Kontakte nach Rolle oder Team zu organisieren.

## Teams

Unter **Teams** können Sie eigene Teams für Freigaben anlegen. Wählen Sie
**Ein neues Team erstellen**; die Beschreibung sagt, dass Sie Nextcloud-Nutzer,
Kontakte oder Personen per E-Mail hinzufügen können. Teams erscheinen in der
Sidebar und werden in Freigaben und Aktivitätsansichten genutzt.

![Neues Team erstellen: eigener Teamname für Freigaben](../assets/hessenbox-contacts-team-de.jpg)

## Kontakte-Einstellungen

Der Button **Kontakte-Einstellungen** (Screenreader-Name: **Einstellungen der Kontakte-App öffnen**) öffnet die App-Einstellungen.
Damit verwalten Sie Adressbücher und Kontaktgruppen.

## Barrierefreiheit

- Die Sidebar listet Buttons **Kontakte importieren**, **Neuer Kontakt**,
  **Adressbuch hinzufügen**, **Add contact group** und **Ein neues Team
  erstellen**.
- Der Hauptbereich wird als **Kontakte** angesagt; leere Adressbücher zeigen einen
  klaren **Es gibt noch keine Kontakte**-Hinweis.
- `Strg+Pos1` (`Ctrl+Home`) bringt Sie an den Seitenanfang.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
