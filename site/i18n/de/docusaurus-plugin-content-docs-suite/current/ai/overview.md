---
title: "KI & Entwicklung"
sidebar_label: "KI & Entwicklung"
sidebar_position: 1
slug: overview
description: "Wie die KI-Funktionen der openEduSuite zusammenwirken — Chat, Assistenten, Text-Assistenz, Forschung, Coding-Agents, Modelle und Guardrails"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="KI & Entwicklung"
  description="Wie die KI-Funktionen der openEduSuite zusammenwirken — Chat, Assistenten, Text-Assistenz, Forschung, Coding-Agents, Modelle und Guardrails"
  keywords={["KI", "Entwicklung", "openEduSuite", "Open", "WebUI", "Dify", "F13", "OpenScience", "Forgejo"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

# KI & Entwicklung

Die KI-Funktionen der openEduSuite teilen ein Modell-Gateway und einen
Login. Sie unterscheiden sich in ihrem Zweck: ein allgemeiner Chat, ein
Baukasten für eigene Assistenten, eine spezialisierte Text-Assistenz, eine
Forschungswerkbank und Entwicklerwerkzeuge für Repositories. Dieser Abschnitt
erklärt, wie sie zusammenhängen und wo jede Funktion dokumentiert ist.

![KI-Chat: Frage gestellt, Antwort erhalten](../assets/ai-chat.png)

## Die KI-Funktionen im Überblick

| Funktion | Was sie tut | Anleitung |
|---|---|---|
| **KI-Chat (Open WebUI)** | Fragen stellen, Texte schreiben oder zusammenfassen, Modell wählen, Schutzfilter nutzen | [KI-Chat (Open WebUI)](/suite/usage/ai-chat) |
| **KI-Assistenten (Dify)** | Eigene Assistenten, Chatbots und kleine Workflows aus Vorlagen und Wissen bauen | [Eigene KI-Assistenten bauen (Dify)](/suite/usage/dify) |
| **Text-Assistenz (F13)** | Behördentexte entwerfen, recherchieren und zusammenfassen, mit Quellenprüfung | [Text-Assistenz (F13)](/suite/usage/f13) |
| **OpenScience** | Forschungswerkstätten mit Sessions, Dateien, Terminal, Compute und Autoresearch | [OpenScience](/suite/usage/openscience) |
| **Code & Repositories (Forgejo)** | Git-Repositories, Code-Review und CI — die Forge hinter den Entwicklungsfunktionen | [Code & Repositories (Forgejo)](/suite/ai/forgejo) |
| **Agentische Entwicklung** | Repo-bezogene Coding-Agent-Läufe und Entwicklerwerkzeuge in Open WebUI für berechtigte Nutzende | [Agentische Entwicklung](/suite/ai/agentic-development) |
| **Wissensbasen** | Arbeitsplatz-Wissensbasen für RAG und Volltextabfrage in Open WebUI, mit Quellenverweisen, Ordnern, Synchronisation und Zugriffskontrollen | [KI-Chat (Open WebUI)](/suite/usage/ai-chat#wissensbasen) |
| **Modelle und das KI-Gateway** | Ein Gateway, Modell-Aliase, Schlüssel pro App und Budgets | [Modelle und das KI-Gateway](/suite/ai/models) |
| **KI-Schutz und Guardrails** | Schutzfilter, PII-Behandlung, Fail-Closed-Verhalten und Gateway-Grenzen | [KI-Schutz und Guardrails](/suite/ai/guardrails) |

## Ein Login, ein Gateway

Jede KI-App nutzt denselben openEduSuite-Login. Der Modellverkehr läuft über
ein internes Gateway: Die Apps sprechen nicht direkt mit einer Modell-Runtime.
Das Gateway gibt jeder App einen eigenen Schlüssel, führt Nutzungsstatistik und
erlaubt der Suite, das Modell hinter einem Alias zu wechseln, ohne die App zu
ändern.

Die sichtbaren Modellnamen sind Aliase. Im KI-Chat wählen Sie das Modell über
dem Eingabefeld. Für anspruchsvolle Arbeit nutzt die Suite ein großes Modell,
für einfachere Aufgaben wie Zusammenfassungen und Triage ein kleineres,
schnelleres Modell. Embeddings sind ein eigener Alias für Retrieval und
Dokumentsuche.

## Was öffentlich ist und was intern bleibt

Die Portal-Kacheln sind die öffentlichen Einstiegspunkte: **Open WebUI**,
**Dify**, **F13**, **OpenScience** und neuerdings **Forgejo**. Die
Coding-Agent-Werkzeuge sind keine eigene öffentliche Kachel; sie sind eine
Erweiterung innerhalb von Open WebUI für berechtigte Nutzende. Sie erlauben
das Klonen eines Repositories, die Suche darin, einen repo-bezogenen Agent-Lauf
in einer isolierten Umgebung und das Ergebnis als Report in einem Matrix-Raum.

Diese Unterscheidung ist wichtig: Die Entwicklerwerkzeuge sind kein
allgemeiner öffentlicher Agent-Dienst. Sie sind auf Repositories und
berechtigte Konten begrenzt, und ihr Modellverkehr unterliegt weiterhin den
Schlüsseln, Budgets und Guardrails des Gateways.

## Sicherheit und Grenzen

- **Schutzfilter:** Jede Chat-Nachricht wird geprüft, bevor das Modell sie
  sieht. Schädliche Anfragen, Prompt-Injection-Versuche und Anfragen nach
  personenbezogenen Daten werden blockiert; persönliche Daten im Gespräch
  werden redigiert.
- **Fail-Closed:** Kann der Schutzfilter sein Guard-Modell nicht erreichen,
  blockiert der Chat, statt ungeprüft zu antworten.
- **Kein Cloud-Fallback:** Der Modellverkehr bleibt im Gateway der Suite; es
  gibt keinen automatischen Rückfall auf ein externes Cloud-Modell.
- **Wichtige Aussagen prüfen:** Die KI kann sich bestimmt irren. Nutzen Sie
  Quellenprüfung, wo sie verfügbar ist, und fügen Sie keine vertraulichen oder
  persönlichen Daten ein, die Sie nicht offen teilen würden.
- **Menschliche Prüfung:** Agent-Ergebnisse sind Reports, keine Entscheidungen.
  Behandeln Sie sie als Entwürfe, die ein Mensch prüft.

## Wo Sie beginnen

1. Melden Sie sich über das [Portal](/suite/usage/portal) mit Ihrem
   openEduSuite-Konto an.
2. Öffnen Sie den **KI-Chat** für allgemeine Fragen und Textarbeit; nutzen Sie **Arbeitsbereich → Wissen** für wiederverwendbare Dokumentensammlungen.
3. Öffnen Sie **Dify**, wenn Sie einen wiederverwendbaren Assistenten bauen
   wollen.
4. Öffnen Sie **F13** für Behördentexte mit Quellenprüfung.
5. Öffnen Sie **OpenScience** für Forschungssessions und Daten-Workflows.
6. Öffnen Sie **Forgejo** für Repositories; berechtigte Nutzende erreichen die
   agentischen Entwicklungswerkzeuge über Open WebUI.

## Barrierefreiheit

- Die KI-Apps sind gewöhnliche Webseiten: `Tab` bewegt durch Navigation,
  Felder und Buttons; `Enter` öffnet das fokussierte Element oder sendet eine
  Nachricht.
- Im KI-Chat: `Strg+Shift+O` für einen neuen Chat, `Strg+K` für die Chat-Suche,
  `Enter` zum Senden.
- `Strg+Pos1` führt zurück zum Seitenanfang.
- Kontrast und Dunkelmodus kommen vom Betriebssystem oder Browser; bietet eine
  App ein eigenes Theme, schalten Sie es in den Einstellungen.
