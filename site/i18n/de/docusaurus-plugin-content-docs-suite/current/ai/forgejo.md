---
title: "Code & Repositories (Forgejo)"
sidebar_label: "Code & Repositories (Forgejo)"
sidebar_position: 2
slug: forgejo
description: "Git-Repositories, Code-Review und CI in der openEduSuite — die Forge hinter den Entwicklungsfunktionen"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Code & Repositories (Forgejo)"
  description="Git-Repositories, Code-Review und CI in der openEduSuite — die Forge hinter den Entwicklungsfunktionen"
  keywords={["Forgejo", "Code", "Repositories", "Git", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

# Code & Repositories (Forgejo)

[Forgejo](https://git.openedusuite.org) ist die Git-Forge der Suite. Sie
speichert Repositories, Branches und Commits und ist der Einstiegspunkt für
die Entwicklungsfunktionen in [Agentische Entwicklung](/suite/ai/agentic-development).

Das Portal zeigt eine Kachel **Forgejo (Git Forge)**. Melden Sie sich mit
Ihrem openEduSuite-Konto über das [Portal](/suite/usage/portal) an; die Forge nutzt denselben Login wie die anderen
Anwendungen.

![Die Forgejo-Kachel im openEduSuite-Portal — Repositories, Code-Review und CI](../assets/portal-forgejo-tile.png)


## Was die Forge tut

- **Repositories:** Git-Repositories anlegen, klonen, forken und durchsuchen.
- **Branches und Commits:** auf Branches arbeiten, Verlauf prüfen und
  Änderungen vergleichen.
- **Issues und Pull Requests:** Arbeit diskutieren, Änderungen reviewen und
  Beiträge zusammenführen.
- **CI:** Pushes können ein CI-Gate auslösen, das eine Repository-Prüfung in
  einem isolierten Kubernetes-Job ausführt; das Ergebnis erscheint als Job-Log,
  nicht als dauerhaft laufender Runner in der Forge.

Die Forge ist kein Dateispeicher. Nutzerdateien und Artefakte gehören zu
Cloud-FS (OpenCloud/Nextcloud), während Forgejo Git-Objekte speichert. Siehe
[Dateien mit OpenCloud](/suite/usage/files) und [Dateien (Nextcloud)](/suite/usage/nextcloud).

## Grenzen und Sicherheit

- Die Forge ist für Code und Repository-Zusammenarbeit, nicht für
  vertrauliche Dokumente. Committen Sie keine Secrets, personenbezogenen
  Daten oder internen Credentials.
- CI-Jobs sind begrenzt und digest-gepinnt; sie sind kein allgemeiner
  privilegierter Cluster-Agent.
- Die Portal-Kachel öffnet den öffentlichen Forge-Einstieg; die Sichtbarkeit
  eines Repositories hängt von seinen Einstellungen und Ihrem Konto ab.

## Barrierefreiheit

- Die Forge ist eine gewöhnliche Webanwendung: `Tab` bewegt durch Navigation,
  Listen und Formulare; `Enter` öffnet das fokussierte Element.
- Repository-Seiten nutzen Standardlinks und Buttons; Screenreader lesen
  Dateinamen, Commit-Nachrichten und Aktionen vor.
- `Strg+Pos1` führt zurück zum Seitenanfang.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“ oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene Bedienung gilt weiterhin.
