---
title: "Modelle und das KI-Gateway"
sidebar_label: "Modelle und das KI-Gateway"
sidebar_position: 4
slug: models
description: "Wie die Suite den KI-Verkehr über ein Gateway leitet — Modell-Aliase, Schlüssel pro App und Budgets"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Modelle und das KI-Gateway"
  description="Wie die Suite den KI-Verkehr über ein Gateway leitet — Modell-Aliase, Schlüssel pro App und Budgets"
  keywords={["Modelle", "KI", "Gateway", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

# Modelle und das KI-Gateway

Jede KI-App der Suite nutzt ein internes Gateway für den Modellverkehr. Die
Apps sprechen nicht direkt mit einer Modell-Runtime. Das Gateway gibt jeder
App einen eigenen Schlüssel, führt Nutzungsstatistik und erlaubt der Suite,
das Modell hinter einem Alias zu wechseln, ohne die App zu ändern.

## Modell-Aliase

Die sichtbaren Modellnamen sind Aliase. Im [KI-Chat](/suite/usage/ai-chat) wählen
Sie das Modell über dem Eingabefeld. Den Zugang zum KI-Chat finden Sie über das [Portal](/suite/usage/portal).

| Alias | Zweck |
|---|---|
| **qwen3-next-80b** | großes Modell für anspruchsvollen Chat, Autorarbeit und Agent-Läufe |
| **qwen3-30b** | kleineres, schnelleres Modell für Zusammenfassungen, Triage und einfachere Aufgaben |
| **nomic-embed-text** | Embeddings für Retrieval und Dokumentsuche |

Die Suite nutzt das große Modell für anspruchsvolle Arbeit und das kleinere
für einfachere Aufgaben. Embeddings sind ein eigener Alias, den Assistenten
und Retrieval-Funktionen wie [Dify](/suite/usage/dify) und [OpenScience](/suite/usage/openscience)
nutzen.

Je nach Betrieb können zusätzliche Aliase aus dem hessian.AI HiP-Gateway
verfügbar sein. Wählen Sie sie im Modellauswahlfeld, wenn Ihre Instanz sie anbietet.

## Schlüssel pro App und Budgets

Jede Anwendung hat einen eigenen Schlüssel im Gateway. Der Schlüssel ist kein
Nutzerpasswort; er ist die Identität der App für den Modellverkehr. Das Gateway
kann Modell-Allowlists und Budgets pro Schlüssel durchsetzen, sodass eine App
nicht frei das Kontingent einer anderen App verbraucht. Die Schlüssel werden
außerhalb von Git verwaltet und nicht im Portal angezeigt.

## Kein Cloud-Fallback

Der Modellverkehr bleibt im Gateway der Suite. Es gibt keinen automatischen
Rückfall auf ein externes Cloud-Modell. Das ist eine Souveränitätsentscheidung:
Daten und Modellanfragen bleiben unter der Kontrolle des Betreibers.

## Was das für Nutzende bedeutet

- Sie müssen die Backend-Modell-ID nicht kennen; wählen Sie den Alias in der App.
- Die App, die Sie nutzen, bestimmt Schlüssel und Budget.
- Ist ein Modell nicht verfügbar, zeigt die App möglicherweise einen Fehler oder
  eine Fallback-Meldung; sie sendet Ihre Anfrage nicht stillschweigend an einen
  externen Anbieter.

## Barrierefreiheit

- Die Modellauswahl ist ein gewöhnliches Bedienelement in der Chat-Oberfläche:
  `Tab` erreicht es, `Enter` oder die Pfeiltasten wählen eine Option.
- Der Modellname ist sichtbarer Text; Screenreader lesen ihn vor.
- Verlieren Sie die Orientierung, drücken Sie `Strg+Pos1`, um zum
  Seitenanfang zurückzukehren.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“
  oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes
  dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene
  Bedienung gilt weiterhin.
