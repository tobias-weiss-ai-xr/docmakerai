---
title: "openEduSuite im Überblick"
sidebar_label: "Überblick"
sidebar_position: 0
slug: /
description: "Was die openEduSuite ist und welche Anwendungen sie für Hochschulen mitbringt"
---
import PageSEO from '@site/src/components/PageSEO';
import OesLogo from '@site/static/img/openedusuite-logo.svg';

<PageSEO
  title="openEduSuite im Überblick"
  description="Was die openEduSuite ist und welche Anwendungen sie für Hochschulen mitbringt"
  keywords={["openEduSuite", "Überblick"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

<OesLogo width="96" height="96" role="img" aria-label="openEduSuite-Logo" />

# openEduSuite

Die openEduSuite ist ein Open-Source-Digital-Arbeitsplatz für Hochschulen:
eine zusammengeschaltete Suite etablierter Open-Source-Anwendungen hinter
einem Login — für Lehre, Zusammenarbeit und Verwaltung.

## Ein Login, viele Anwendungen

Die Suite ist über Single Sign-On verbunden: Sie melden sich einmal mit
Ihrem Hochschulkonto an, und jede Anwendung erkennt Sie. Das Ändern Ihres
Passworts erfolgt an einer zentralen Stelle.

## Die Anwendungen

Die Anwendungen unten sind die, die das Referenz-Portal unter
[home.openedusuite.org](https://home.openedusuite.org) zeigt — die
vollständige Kachelliste steht in [Das Portal](/suite/usage/portal).

| Bereich | Anwendung | Wofür |
|---------|-----------|-------|
| E-Mail & Groupware | **SOGo** | E-Mail, Kalender, Kontakte und Aufgaben |
| Dateien | **OpenCloud**, **Nextcloud** | Persönliche und geteilte Dateien, Freigabelinks |
| Wiki & Wissen | **XWiki** | Wikis und Dokumentation |
| Projekte | **OpenProject** | Projektplanung und Zusammenarbeit |
| Chat & Forum | **Element**, **Discourse** | Nachrichten und Diskussionen |
| Diagramme | **draw.io**, **Excalidraw** | Diagramme und Whiteboards |
| Lernplattform | **ILIAS** | Kurse und E-Learning |
| Videokonferenzen | **BigBlueButton** | Online-Lehre und Meetings |
| Wissenschaftliches Schreiben | **Typst**, **Overleaf** | Paper im Browser, Live-Vorschau und LaTeX |
| Gemeinsame Notizen | **HedgeDoc** | Kollaborative Markdown-Notizen |
| Veranstaltungen | **Indico** | Veranstaltungsmanagement und Kalender |
| Formulare | **Grist** | Formulare und Tabellen-Datenbanken |
| Terminbuchung | **calrs** | Öffentliche Slot-Buchung, ganz ohne Konto |
| Digitalisierung | **Kitodo** | Digitalisierungs-Workflows für Sammlungen |
| Helpdesk | **Request Tracker (RT)** | Support-Tickets |
| KI & Entwicklung | **Open WebUI**, **Dify**, **F13**, **OpenScience**, **Forgejo** | Sprachmodelle, Assistenten, Text- und Forschungswerkbänke, Code-Repositories |
| Automatisierung | **n8n**, **Operaton**, **EWOKS** | Workflow-Automatisierung, Prozesse, wissenschaftliche Workflows |

Über diese Instanz hinaus sind im openEduSuite-Projekt weitere
Komponenten vorgesehen, unter ihnen BookStack, Planka, Etherpad, Moodle,
JupyterHub, RStudio, LimeSurvey, Paperless-ngx und Mayan EDMS. Nicht jede
Einrichtung betreibt jede Anwendung — das Portal Ihrer Hochschule zeigt
die für Sie verfügbaren Anwendungen.

## Die Dokumentation im Überblick

- **Portal**: [Das Portal](/suite/usage/portal) — Ihr digitaler Arbeitsplatz
  mit allen App-Kacheln an einem Ort
- **Anmeldung und Ihr Konto**: [Anmelden: Ein Login für alle Anwendungen](/suite/usage/sso-login)
  und [Ihr Konto](/suite/usage/sso-account) — ein Login für alle Anwendungen,
  Passwortwechsel, Zwei-Faktor-Authentifizierung
- **Dateien**: [Dateien mit OpenCloud](/suite/usage/files) — Dateien speichern,
  teilen und gemeinsam bearbeiten
- **Dateien (klassische Cloud)**: [Dateien (Nextcloud)](/suite/usage/nextcloud) —
  die klassische Cloud neben OpenCloud
- **Klassische Post**: [Mail klassisch: SOGo (Personal & Studierende)](/suite/usage/sogo-classic)
  — die beiden klassischen Webmail-Instanzen
- **Chat**: [Chat (Element)](/suite/usage/chat) — Nachrichten im offenen
  Matrix-Netzwerk, mit der Erstanmelde-Verifizierung erklärt
- **Forum**: [Forum (Discourse)](/suite/usage/discourse) — Fragen, Ankündigungen
  und Threads, ohne Konto lesbar
- **Wiki**: [Wiki (XWiki)](/suite/usage/xwiki) — die gemeinsame Wissensbasis und
  das Beschäftigten-Wiki
- **Projekte**: [Projekte und Aufgaben (OpenProject)](/suite/usage/openproject)
  — Pläne, Status, Arbeitspakete und Zeitpläne
- **Konferenzen**: [Videokonferenzen (BigBlueButton)](/suite/usage/bbb) — Ihre
  Konferenzräume für Lehrveranstaltungen, Seminare, Besprechungen
- **Paper**: [Papier schreiben (Typst)](/suite/usage/typst) — Textsatz im
  Browser, mit Live-Vorschau
- **Diagramme**: [Diagramme (draw.io)](/suite/usage/drawio) — Flussdiagramme
  und Netzwerkpläne im Browser
- **Whiteboard**: [Whiteboard (Excalidraw)](/suite/usage/excalidraw) — Ideen auf
  einem gemeinsamen Board skizzieren
- **LaTeX**: [LaTeX (Overleaf)](/suite/usage/overleaf) — Paper, live kompiliert
- **Notizen**: [Notizen (HedgeDoc)](/suite/usage/hedgedoc) — gemeinsame
  Markdown-Notizen
- **Kurse**: [Lernplattform (ILIAS)](/suite/usage/lms) — Kurse und Materialien
  der eigenen Suite
- **Veranstaltungen**: [Veranstaltungen (Indico)](/suite/usage/indico) — der
  Campus-Veranstaltungskalender, von der Ankündigung bis ins Archiv
- **Formulare**: [Formulare und Tabellen (Grist)](/suite/usage/grist) —
  souveräne Datenerfassung, vom Formular zur Tabelle
- **Terminbuchung**: [Terminbuchung (calrs)](/suite/usage/calrs) — öffentliche
  Slot-Buchung für jedes Mitglied, ganz ohne Konto
- **Bibliothek**: [Bibliothek (Kitodo)](/suite/usage/kitodo) — digitalisierte
  Sammlungen
- **Text-KI**: [Text-Assistenz (F13)](/suite/usage/f13) — KI für Behördentexte,
  mit Quellenprüfung
- **KI-Chat**: [KI-Chat (Open WebUI)](/suite/usage/ai-chat) — Fragen stellen und
  mit Texten arbeiten, einschließlich wiederverwendbarer Wissensbasen für die Dokumentsuche
- **KI-Assistenten**: [Eigene KI-Assistenten bauen (Dify)](/suite/usage/dify) —
  Assistenten um die Modelle der Hochschule bauen
- **Forschung**: [OpenScience](/suite/usage/openscience) — Agents,
  Tools und Daten-Workflows im Browser
- **KI & Entwicklung**: [KI & Entwicklung](/suite/ai/overview) — wie Chat,
  Assistenten, Text-Assistenz, Forschung, Wissensbasen, Coding-Agents, Modelle und Guardrails zusammenwirken
- **Code & Repositories**: [Code & Repositories (Forgejo)](/suite/ai/forgejo) —
  die Git-Forge hinter den Entwicklungsfunktionen
- **Agentische Entwicklung**: [Agentische Entwicklung](/suite/ai/agentic-development) —
  repo-bezogene Agent-Läufe in Open WebUI für berechtigte Nutzende
- **Modelle**: [Modelle und das KI-Gateway](/suite/ai/models) — Aliase,
  Schlüssel pro App und Budgets
- **Guardrails**: [KI-Schutz und Guardrails](/suite/ai/guardrails) —
  Schutzfilter, PII-Behandlung und Fail-Closed-Verhalten
- **Workflows**: [Workflows (EWOKS)](/suite/usage/ewoks) — wissenschaftliche
  Workflows im Browser bauen und verfolgen
- **Prozesse**: [Prozesse und Aufgaben (Operaton)](/suite/usage/operaton-tasks)
  — Ihre Aufgaben und Prozesse starten
- **Automatisierung**: [Automatisierung mit n8n](/suite/usage/n8n) — kleine
  Automatisierungen bauen, die Anwendungen verbinden
- **Helpdesk**: [Helpdesk: Ein Ticket erstellen](/suite/usage/helpdesk-create-ticket)
  — das Support-Ticketsystem (Request Tracker)
- **SOGo** (E-Mail, Kalender, Kontakte, Aufgaben) ist hier vollständig
  dokumentiert: beginnen Sie mit [SOGo 6](/sogo6/) oder [SOGo 5](/sogo5/)
- **Verwaltung**: [Verwaltung der Suite](/suite/administration) —
  Benutzerverwaltung, Rollen und App-Konfiguration
- **Betrieb**: [Betrieb der Suite](/suite/operation) — Bereitstellung,
  Updates, Überwachung und Fehlerbehebung

## Wo Sie beginnen

1. Öffnen Sie das openEduSuite-Portal Ihrer Hochschule
2. Melden Sie sich einmal mit Ihrem Hochschulkonto an
3. Starten Sie Anwendungen aus dem Portal
4. Für E-Mail, Kalender und Aufgaben lesen Sie die [SOGo-Anleitungen](/sogo6/)

## Barrierefreiheit

- Die App-Tabelle ist eine gewöhnliche Tabelle: `Tab` geht Zelle für
  Zelle, die Pfeiltasten bewegen innerhalb einer Zeile, `Enter` folgt
  einem Link. Screenreader lesen App-Name und Zweck Zelle für Zelle vor.
- Die Links unten sind einfache Listen — `Tab` geht sie in Leserichtung
  durch; jeder Linkname verrät, wohin er führt. Verlieren Sie die
  Orientierung, führt `Strg+Pos1` zurück zum Seitenanfang.

- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“
  oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes
  dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene
  Bedienung gilt weiterhin.
