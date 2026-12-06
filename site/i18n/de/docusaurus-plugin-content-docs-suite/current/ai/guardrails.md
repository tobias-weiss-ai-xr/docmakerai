---
title: "KI-Schutz und Guardrails"
sidebar_label: "KI-Schutz und Guardrails"
sidebar_position: 5
slug: guardrails
description: "Wie die Suite KI-Chats schützt: Schutzfilter, PII-Redaktion, Fail-Closed-Verhalten und Gateway-Grenzen"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="KI-Schutz und Guardrails"
  description="Wie die Suite KI-Chats schützt: Schutzfilter, PII-Redaktion, Fail-Closed-Verhalten und Gateway-Grenzen"
  keywords={["KI", "Schutz", "Guardrails", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

# KI-Schutz und Guardrails

Die Suite schützt KI-Chats mit einem Filter, der jede Nachricht liest, bevor
das Modell sie sieht. Der Filter kombiniert Inhaltsmoderation mit
Prompt-Injection-Prüfungen und dem Umgang mit personenbezogenen Daten.

![KI-Chat: eine Anfrage, Kontaktdaten wiederzugeben, blockiert vom Schutzfilter](../assets/ai-chat.png)

## Was der Filter tut

- **Inhaltsmoderation:** schädliche Anfragen werden blockiert; kontroverse
  Anfragen werden je nach Kategorie geloggt oder blockiert.
- **Prompt-Injection und Jailbreak:** Versuche, das Modell aus seinen Regeln
  zu drängen, werden als eigene Kategorie behandelt und blockiert.
- **PII-Behandlung:** Anfragen, die personenbezogene Daten wiedergeben sollen,
  werden blockiert; bereits im Gespräch vorhandene personenbezogene Daten
  werden redigiert, bevor das Modell sie sieht.

Der Hinweis im Chat ist auf Deutsch, auch wenn Sie in einer anderen Sprache
chatten. Der Text in Klammern nennt die Kategorie, zum Beispiel *Unsafe PII*
oder *Controversial Jailbreak*. Wird eine harmlose Frage blockiert, war der
Filter möglicherweise nicht erreichbar oder hat sich geirrt: Warten Sie einige
Minuten und fragen Sie erneut, oder formulieren Sie um. Melden Sie es dem
[Helpdesk](/suite/usage/helpdesk-create-ticket), wenn es häufiger passiert.
Den Zugang zum Chat finden Sie über das [Portal](/suite/usage/portal).

## Fail-Closed-Verhalten

Kann der Schutzfilter sein Guard-Modell nicht erreichen, blockiert der Chat
die Anfrage, statt ungeprüft zu antworten. Das ist bewusst: Ein fehlender
Guard wird als unsicher behandelt, nicht als Grund, den Schutz zu umgehen.

## Logging und Datenschutz

Der Filter loggt Entscheidungen in PII-minimaler Form: Zeitstempel, Aktion,
Urteil, Kategorien, Injection- und PII-Flags, Latenz und Fehlerstatus. Er loggt
nicht den Klartext des Gesprächs. Das Log liegt beim Chat-Deployment und dient
dem Betrieb, nicht der Inhaltsüberwachung.

## Gateway-Grenzen

- Der Modellverkehr geht über das Gateway der Suite, nicht direkt an eine
  Modell-Runtime.
- Jede App hat einen eigenen Schlüssel und ein Budget; eine App kann nicht
  frei das Kontingent einer anderen App verbrauchen.
- Es gibt keinen automatischen Rückfall auf ein externes Cloud-Modell.

## Menschliche Prüfung

Der Filter reduziert Risiko; er macht die KI nicht korrekt. Prüfen Sie wichtige
Aussagen, nutzen Sie Quellenprüfung, wo sie verfügbar ist, und fügen Sie keine
vertraulichen oder persönlichen Daten ein, die Sie nicht offen teilen würden.

## Barrierefreiheit

- Der Hinweis des Filters ist gewöhnlicher Text im Gespräch; es gibt nichts
  zusätzlich zu bedienen.
- `Strg+Pos1` führt zurück zum Seitenanfang.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“ oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene Bedienung gilt weiterhin.
