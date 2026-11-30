---
title: "openSME-compose – Architektur"
sidebar_label: "Architektur"
sidebar_position: 2
description: "Wie openSME-compose zusammenspielt: Profile, SSO und Datenflüsse"
---

# Architektur

openSME-compose ist ein auf Docker Compose basierender Anwendungs-Stack. Jeder
Dienst läuft als Container; ein Reverse-Proxy beendet TLS und leitet Anfragen
anhand des Hostnamens weiter.

## Bausteine

- **Reverse-Proxy** (Traefik oder Caddy) — TLS-Beendigung und Routing.
- **Identity Provider** (Zitadel) — OIDC Single Sign-On für jeden Dienst.
- **Anwendungsdienste** — OpenCloud, SOGo, XWiki, OpenProject und andere.
- **Datenspeicher** — PostgreSQL, MariaDB, Redis und Objektspeicher, je nach Bedarf pro Dienst.

## Profile

Nicht jede Organisation betreibt jeden Dienst. Compose-Profile (`core`, `office`,
`collab`, `ai`, `notes`, …) erlauben es, nur das zu aktivieren, was benötigt wird.
Die Profil-Liste und die Vertragsdateien im Quell-Repository sind die
maßgebliche Quelle.

## Single Sign-On

Alle nutzerseitigen Dienste vertrauen Zitadel als OIDC-Provider. Ein Benutzer
meldet sich einmal am Portal an und ist dann stillschweigend bei jedem Dienst
angemeldet.

## Daten und Backups

Jeder Dienst verwaltet sein eigenes Datenvolume. Backups werden verschlüsselt und
können extern versendet werden; siehe [Sichern und wiederherstellen](../administration/backup-restore.md).

## Barrierefreiheit

- Überschriften beschreiben jeden Abschnitt; nutzen Sie die Übersprungnavigation
  Ihres Screenreaders (`h` im NVDA-Lesemodus), um zwischen Blöcken zu springen.
- Diagramme werden im Text beschrieben; keine Information hängt allein von Farbe ab.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

---

**Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
Betriebssystem oder Browser.