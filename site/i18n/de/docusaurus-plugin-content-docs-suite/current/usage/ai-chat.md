---
title: "KI-Chat (Open WebUI)"
sidebar_label: "KI-Chat"
sidebar_position: 15
description: "Fragen stellen und mit Texten arbeiten im KI-Chat der Hochschule"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="KI-Chat (Open WebUI)"
  description="Fragen stellen und mit Texten arbeiten im KI-Chat der Hochschule"
  keywords={["KI-Chat", "Open", "WebUI", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["Hochschule", "Open Source"]}
/>

import VideoFallback from '@site/src/components/VideoFallback';

# KI-Chat (Open WebUI)

Der KI-Chat ([Open WebUI](https://ai.openedusuite.org)) verbindet Sie
mit einem großen Sprachmodell: Fragen stellen, Texte schreiben oder
zusammenfassen lassen, Unterstützung bei der Gliederung Ihrer Arbeit.
Melden Sie sich mit Ihrem openEduSuite-Konto aus dem [Portal](/suite/usage/portal) an.

![KI-Chat: Frage gestellt, Antwort erhalten](../assets/ai-chat.png)

<VideoFallback
  srcMp4="/docmakerai/clips/ai-chat.mp4"
  poster="/docmakerai/clips/ai-chat.png"
  captions="/docmakerai/clips/ai-chat-de.vtt"
  captionsLang="de"
  captionsLabel="Deutsche Untertitel"
  alt="Kurzclip: eine Frage an den KI-Chat stellen und eine Antwort erhalten"
  width="640"
  height="400"
/>

## Eine Frage stellen

1. Öffnen Sie den KI-Chat und melden Sie sich bei Bedarf an
2. Schreiben Sie unten Ihre Frage in das Eingabefeld — die
   Vorschlagskarten können als Einstieg dienen
3. Senden Sie mit `Enter` — die Antwort erscheint, während sie
   geschrieben wird
4. Stellen Sie Rückfragen — der Chat behält den Zusammenhang des
   Gesprächs, wie der Clip oben zeigt

Über dem Eingabefeld sehen Sie, welches Modell antwortet — dort können
Sie ein anderes wählen, falls die Hochschule mehrere anbietet.

## Gut mit der KI arbeiten

- Geben Sie Kontext: wofür der Text ist, für wen, in welcher Sprache
- Bei langen Texten: einfügen und sagen, was geschehen soll
  (zusammenfassen, kürzen, prüfen)
- Prüfen Sie wichtige Aussagen — die KI kann sich bestimmt irren
- Fügen Sie keine vertraulichen oder persönlichen Daten ein, die Sie
  nicht offen teilen würden; fragen Sie im
  [Helpdesk](/suite/usage/helpdesk-create-ticket), wenn Sie unsicher sind,
  was erlaubt ist.

## Wissensbasen

Der KI-Chat kann **Wissensbasen** aus **Arbeitsbereich → Wissen** nutzen.
Eine Wissensbasis ist eine Sammlung von Dokumenten, die das Modell
durchsuchen und zitieren kann. Nutzen Sie sie, wenn Sie Fragen über
mehrere Dateien stellen wollen, statt sie in jede Nachricht einzufügen.

### Wann eine Wissensbasis sinnvoll ist

| Bedarf | Nutzung |
| --- | --- |
| Frage zu einer Datei in einem Gespräch | Datei direkt in den Chat hochladen |
| Mehrere Dokumente über Gespräche hinweg wiederverwenden | Wissensbasis |
| Kurze Referenz oder Stilvorgabe immer im Kontext | Notiz oder Volltext-Anhang |

### Wissensbasis anlegen und füllen

1. Öffnen Sie **Arbeitsbereich → Wissen** und wählen Sie **Erstellen**
   (oder **Neu**).
2. Geben Sie einen Namen und eine Beschreibung an.
3. Laden Sie PDFs, Textdateien oder andere Dokumente hoch; warten Sie,
   bis die Verarbeitung abgeschlossen ist, bevor Sie Fragen stellen.
4. Hängen Sie die Wissensbasis an einen Chat oder an ein Modell, damit
   das Modell sie in späteren Gesprächen nutzen kann.

![Open WebUI: Wissensspeicher erstellen](../assets/openwebui-knowledge-create-de.jpg)

### An einen Chat oder ein Modell hängen

- In einem Chat nutzen Sie die Wissensanhänge im Eingabebereich. Das
  Modell durchsucht dann für dieses Gespräch die angehängten Inhalte.
- Für ein Modell öffnen Sie das **Wissen**-Feld des Modells und hängen
  die Wissensbasis an. Das Modell durchsucht nur die ihm zugeordneten
  Wissensbasen.
- Hängen Sie nichts an, kann das Modell alle Wissensbasen durchsuchen,
  auf die Sie Zugriff haben.

### Abrufmodi

- **Fokussierte Suche (RAG, Standard):** Das Modell durchsucht die
  Sammlung und nutzt die für Ihre Frage relevanten Passagen. Das ist
  besonders für große Sammlungen geeignet.
- **Volltext:** Das ganze Dokument wird Wort für Wort an das Modell
  übergeben. Nutzen Sie das für kurze Referenztexte, Stilvorgaben oder
  präzise Formulierungen.

Open WebUI kann Stichwort- und Vektorsuche kombinieren (Hybridsuche)
und zeigt Quellenverweise unter einer Antwort. Klicken Sie auf einen
Verweis, um die zitierte Passage zu öffnen, wenn die Vorschau das
unterstützt.

### Organisation und Zugriff

- Dateien lassen sich in **verschachtelten Ordnern** innerhalb einer
  Wissensbasis organisieren.
- **Verzeichnis-Synchronisation** kann einen lokalen Ordner oder eine
  entfernte Quelle in eine Wissensbasis spiegeln; nur neue oder geänderte
  Dateien werden hochgeladen.
- Der Zugriff wird über **Eigentum und Zugriffsrechte** geregelt: Eine
  Wissensbasis kann privat sein, mit Gruppen oder einzelnen Nutzenden
  geteilt werden oder öffentlich sein. Das Menü **Zugriff** in der Zeile
  der Wissensbasis öffnet diese Freigaben.
- An ein Modell gebundene Wissensbasen sind ebenfalls begrenzt: Das Modell
  durchsucht nur die Wissensbasen, die ihm zugeordnet sind.
- Wissensbasen lassen sich als Sicherung exportieren und über die
  REST-API verwalten.

Nutzen Sie Wissensbasen für wiederverwendbare Dokumentensammlungen, nicht
für vertrauliche Materialien, die Sie nicht mit dem Modellanbieter teilen
würden. Fragen Sie im
[Helpdesk](/suite/usage/helpdesk-create-ticket), wenn Sie unsicher sind,
was hochgeladen werden darf.

### Typische Probleme

- **Keine Antwort aus einem Dokument:** Warten Sie, bis die Verarbeitung
  abgeschlossen ist; prüfen Sie die Dateivorschau; stellen Sie sicher, dass
  die Wissensbasis angehängt ist; fragen Sie genauer.
- **Keine Quellenverweise:** Verweise erscheinen, wenn das Modell
  Dokumentpassagen abruft. Notizen, Webseiten und einige Dateitypen zeigen
  möglicherweise keine Vorschau.
- **Zugriff verweigert:** Prüfen Sie Ihre Berechtigung für
  **Arbeitsbereich → Wissen** und die Zugriffsrechte der Wissensbasis.
- **Volltext zu groß:** Nutzen Sie die fokussierte Suche oder ein kleineres
  Dokument.

### Erweitert

- Externe Vektor-Datenbanken wie Qdrant, Milvus oder pgvector können als
  Wissensquellen dienen; das ist eine fortgeschrittene, experimentelle
  Einrichtung.
- Das Werkzeug `oikb` kann eine Wissensbasis mit einem lokalen Ordner,
  einem Git-Repository, einem S3-Bucket oder einem Confluence-Space
  synchron halten.

### Die institutionelle Wissensbasis abfragen (KB-Recherche)

Der Chat bietet außerdem die institutionelle Wissens-Pipeline: Wählen Sie
im Modellwähler das Modell **KB-Recherche** (Anbieter **Wissensbasis (KB)**).
Es antwortet ausschließlich aus den kuratierten institutionellen
Wissensbasen, nicht aus Ihren eigenen Uploads.

- Das Modell erscheint im **Modellwähler** unter dem Anbieter
  **Wissensbasis (KB)**.
- **Öffentliche Wissensbasen** — eine **Basis-Wissensbasis** mit Fakten zur
  Philipps-Universität Marburg und die **Fleet-Runbooks** — stehen allen
  angemeldeten Nutzenden zur Verfügung.
- **Fachspezifische Wissensbasen** (z. B. FB12 Mathematik und Informatik,
  FB20 Medizin) werden nur für Mitglieder der jeweiligen Gruppe beantwortet;
  Gruppen außerhalb des Zuständigkeitsbereichs werden abgelehnt. Die
  Sichtbarkeit wird serverseitig über die Gruppenzugehörigkeit gesteuert
  (Default-Deny-Allowlist im KB-Gateway).
- Antworten zitieren die Fakten in einem Block, der mit
  `Gefunden in der Wissensbasis:` beginnt, mit nummerierten Fakten, die
  jeweils eine Gruppenkennzeichnung wie `_(Gruppe: kb_marburg_baseline)_`
  tragen. Es werden nur Fakten aus Gruppen zitiert, denen Sie angehören.
- Ist die Wissensbasis nicht erreichbar (z. B. bei Zeitüberschreitung oder
  Authentifizierungsfehler), liefert das Modell `[KB nicht erreichbar]`.

Diese Pipeline ist getrennt von der weiter oben beschriebenen
Self-Service-Funktion **Arbeitsbereich → Wissen**: Sie antwortet aus den
kuratierten institutionellen Wissensbasen, während die Funktion
**Arbeitsbereich → Wissen** selbst hochgeladene Dokumente bedient.

## Schutzfilter

Ein Schutzfilter liest jede Nachricht, bevor das Modell sie erhält.

**Blockierte Anfragen.** Anfragen, die der Filter als schädlich,
als Versuch einstuft, das Modell zu manipulieren, oder als Versuch,
personenbezogene Daten wiedergegeben zu bekommen, werden nicht
beantwortet. Stattdessen zeigt der Chat einen Hinweis:

![KI-Chat: eine Anfrage, Kontaktdaten wiederzugeben, blockiert vom Schutzfilter](../assets/ai-chat-blocked.png)

> Die Anfrage wurde vom Schutzfilter blockiert (Unsafe PII).

Der Hinweis ist auf Deutsch, in welcher Sprache Sie auch chatten; der
Text in Klammern nennt die Kategorie — zum Beispiel *Controversial
Jailbreak*, wenn jemand versucht, das Modell aus seiner Rolle zu
drängen. Wird eine harmlose Frage blockiert, war der Filter möglicherweise
nicht erreichbar oder hat sich geirrt: Warten Sie einige Minuten und fragen
Sie erneut, oder formulieren Sie um. Melden Sie es dem
[Helpdesk](/suite/usage/helpdesk-create-ticket), wenn es wiederholt passiert.

## Barrierefreiheit

| Aktion | Taste |
|--------|-------|
| Neuen Chat starten | `Strg+Umschalt+O` |
| Chats durchsuchen | `Strg+K` |
| Zum Eingabefeld bewegen | `Tab` |
| Nachricht senden | `Enter` |

- Der Chat ist eine gewöhnliche Webseite: `Tab` bringt Sie zum
  Eingabefeld, `Enter` sendet die fokussierte Nachricht.
- Verlieren Sie die Orientierung, drücken Sie `Strg+Pos1`, um zum
  Seitenanfang zurückzukehren.
- Der Hinweis des Filters ist gewöhnlicher Text im Gesprächsverlauf —
  es gibt nichts zusätzlich zu bedienen.

- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“
  oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes
  dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene
  Bedienung gilt weiterhin.