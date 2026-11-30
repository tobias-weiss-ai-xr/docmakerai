---
title: "openSME-compose – Überblick"
sidebar_label: "Überblick"
sidebar_position: 0
slug: /
description: "Was openSME-compose ist und wo seine Betriebsdokumentation lebt"
---

# openSME-compose

openSME-compose ist ein selbst hostbarer, auf Docker Compose basierender
Anwendungs-Stack für kleine und mittlere Organisationen: eine kuratierte
Auswahl von Open-Source-Diensten hinter einem einzigen Single Sign-On, mit
Betriebswerkzeugen für Installation, Upgrades, Backups, Härtung und
Supply-Chain-Nachweise.

Diese Seite ist die Dokumentations-Einstiegsseite innerhalb von docmakerai. Die
maßgebliche, versionskontrollierte Dokumentation lebt im
[openSME-compose-Repository](https://github.com/tobias-weiss-ai-xr/opensme-compose)
und bleibt dort die Quelle der Wahrheit — wo Prosa und ausführbare Artefakte
sich widersprechen, gewinnen die Compose-Dateien, Verträge und Tests.

## Was der Stack bietet

- **Single Sign-On** über Zitadel (OIDC) für jeden Dienst im Stack.
- **Zusammenarbeit und Inhalte** durch Dienste wie OpenCloud/Nextcloud, XWiki,
  OpenProject, HedgeDoc, draw.io und Excalidraw.
- **Kommunikation** über SOGo (Mail, Kalender, Kontakte, Aufgaben) und Matrix.
- **KI-Dienste** über Open WebUI und Dify, angebunden über einen Intercom-Broker.
- **Betriebswerkzeuge** für reproduzierbare Deploys, verschlüsselte Backups,
  SBOM-/VEX-Nachweise, Performance-Baselines und SSO-Verifikation.

Nicht jede Organisation betreibt jeden Dienst — die Compose-Profile und
Vertragsdateien im Quell-Repository bestimmen, was für eine bestimmte
Installation aktiviert ist.

## Wohin als Nächstes

- **Stack auf dem eigenen Server installieren:**
  [README → Quick Start](https://github.com/tobias-weiss-ai-xr/opensme-compose#quick-start)
- **In zwei Minuten ausprobieren:**
  [README → Evaluate in 2 minutes](https://github.com/tobias-weiss-ai-xr/opensme-compose#evaluate-in-2-minutes)
- **Zusammenhänge verstehen:**
  [ARC42.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/ARC42.md)
- **Host dimensionieren / Speicherbudget:**
  [PERFORMANCE.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/PERFORMANCE.md)
- **Bestehende Installation aktualisieren:**
  [UPGRADE.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/UPGRADE.md)
- **Sichern, wiederherstellen, verschlüsseln, extern versenden:**
  [backup-restore.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/backup-restore.md)
- **Vollständiges Dokumentationsverzeichnis:**
  [docs/README.md](https://github.com/tobias-weiss-ai-xr/opensme-compose/blob/main/docs/README.md)

## Geltungsbereich

openSME-compose ist ein Stack für Betrieb und Administration. Endnutzer-Guides
für die einzelnen Anwendungen (Mail, Dateien, Wiki, …) werden im
[openEduSuite-Abschnitt](/suite/) und in den [SOGo-Guides](/sogo6/)
dokumentiert; dieser Abschnitt verlinkt stattdessen auf die
Betriebsdokumentation.

## Barrierefreiheit

- Die obigen Links sind einfache Listen — `Tab` durchläuft sie in
  Lesereihenfolge; jeder Linkname sagt, wohin er führt.
- Externe Links öffnen standardmäßig im gleichen Tab; nutzen Sie die
  Tastenkombination Ihres Browsers für „in neuem Tab öffnen", wenn diese Seite
  geöffnet bleiben soll.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

- **Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS *Increase contrast*
  oder eine Browser-Erweiterung wie Dark Reader.
