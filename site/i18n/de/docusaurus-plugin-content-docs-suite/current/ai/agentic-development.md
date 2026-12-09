---
title: "Agentische Entwicklung"
sidebar_label: "Agentische Entwicklung"
sidebar_position: 3
slug: agentic-development
description: "Repo-bezogene Coding-Agent-Läufe und Entwicklerwerkzeuge in Open WebUI für berechtigte Nutzende"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Agentische Entwicklung"
  description="Repo-bezogene Coding-Agent-Läufe und Entwicklerwerkzeuge in Open WebUI für berechtigte Nutzende"
  keywords={["Agentische", "Entwicklung", "Open", "WebUI", "Forgejo", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

# Agentische Entwicklung

Die Coding-Agent-Funktionen der Suite sind keine eigene öffentliche
Portal-Kachel. Sie sind eine Erweiterung innerhalb von **Open WebUI** für
berechtigte Nutzende, aufbauend auf den [Forgejo](/suite/ai/forgejo)-Repositories.
Den Zugang finden Sie über das [Portal](/suite/usage/portal).

![KI-Chat in Open WebUI: eine Frage wird gestellt und eine Antwort erscheint](../assets/ai-chat.png)


## Was berechtigte Nutzende tun können

Innerhalb von Open WebUI können berechtigte Nutzende den Assistenten bitten,
an einem Repository zu arbeiten:

- ein Repository **klonen** und Dateiliste sowie HEAD zurückgeben;
- ein Repository nach einem Muster **durchsuchen**;
- ein Repository mit einem repo-bezogenen Coding-Agent **analysieren**;
- den Agenten in einer isolierten, kurzlebigen Umgebung **ausführen**;
- das Job-Ergebnis **lesen**, einschließlich der Modellantwort im Log;
- einen Report in einen Matrix-Raum **senden**.

Der Agent ist im Repository verankert: Die Dateiliste wird mit der Frage
übergeben, damit die Antwort den tatsächlichen Code betrifft statt einer
allgemeinen Vermutung. Das ist eine Determinismus-Hilfe, kein Ersatz für das
Lesen des Repositories.

## Isolierte Läufe: Jobs und der unkernel-Gast

Eine Repository-Analyse kann in zwei Arten isolierter Umgebungen laufen:

- **Ein Einmal-Job** (`pi_run`): ein kurzlebiger Kubernetes-Job mit eigenem
  temporärem Dateisystem. Der standardmäßige, gehärtete Lauf.
- **Der unkernel-Gast** (`pi_unkernel`): Der Agent läuft in einem kleinen Gast,
  der einen echten Linux-Kernel in WebAssembly bootet. Der Gast startet in
  unter einer Sekunde, sieht das Repository nur durch ein
  schreibgeschütztes Fenster und macht keine Netzwerkzugriffe außer über das
  Modell-Gateway der Suite. Das ist die striktere der beiden Grenzen; er
  steht berechtigten Nutzenden zur Verfügung und kann mehrere Minuten für
  eine Antwort benötigen.

Beide Läufe enden nach einer Frage: Sie sind Einmal-Läufe, hinterlassen nichts
und geben ihr Ergebnis als Report zurück, den Sie vor dem Handeln prüfen.

## Sicherheit und Grenzen

- **Auf Repositories begrenzt:** Die Werkzeuge sind für Repository-Arbeit, kein
  allgemeiner Agent für beliebige Daten.
- **Isolierte Läufe:** Der Agent läuft in einer kurzlebigen Sandbox mit eigenem
  temporärem Dateisystem; er erhält keine Cluster-Credentials.
- **Gateway-Verkehr:** Modellaufrufe gehen über das Gateway der Suite, mit dem
  Schlüssel, Budget und den Guardrails der App.
- **Egress-Allowlist:** Die Sandbox erreicht nur das Modell-Gateway, die
  Forge/den Ingress, DNS und die für Job-Verwaltung nötige Cluster-API.
- **Kein dauerhafter Agent:** Jeder Lauf ist ein Job oder ein ephemerer Gast,
  kein persistenter Agent-Dienst.
- **Menschliche Prüfung:** Ergebnisse sind Reports, keine Entscheidungen.
  Behandeln Sie sie als Entwürfe, die ein Mensch prüft.

## Was nicht öffentlich ist

Die Entwicklerwerkzeuge sind keine Portal-Kachel und kein öffentlicher
Chat-Dienst. Sie sind nur für berechtigte Nutzende innerhalb von Open WebUI
verfügbar. Für allgemeinen KI-Chat nutzen Sie [KI-Chat (Open WebUI)](/suite/usage/ai-chat);
für Repositories nutzen Sie [Code & Repositories (Forgejo)](/suite/ai/forgejo).

## Barrierefreiheit

- Die Werkzeuge werden über die gewöhnliche Open-WebUI-Chat-Oberfläche genutzt:
  `Tab` bewegt durch Eingabefeld und Buttons; `Enter` sendet eine Nachricht.
- Ergebnisse erscheinen als Chat-Nachrichten oder Reports; Screenreader lesen
  sie als normalen Gesprächstext.
- `Strg+Pos1` führt zurück zum Seitenanfang.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“ oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene Bedienung gilt weiterhin.
