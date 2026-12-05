---,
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
  defaultKeywords={["Hochschule", "Open Source"]}/
>

import VideoFallback from '@site/src/components/VideoFallback';

# KI-Chat (Open WebUI)

Der KI-Chat ([Open WebUI](https://ai.openedusuite.org)) verbindet Sie
mit einem großen Sprachmodell: Fragen stellen, Texte schreiben oder
hunden lassen, Unterstützung bei der Gliederung Ihrer Arbeit.
Melden Sie sich mit Ihrem openEduSuite-Konto aus dem [Portal](/suite/usage/portal) an.

![KI-Chat: Frage gestellt, Antwort erhalten](../assets/ai-chat.png)

<VideoFallback
  srcMp4="/docmakerai/clips/ai-chat.mp4"
  poster="/docmakerai/clips/ai-chat.png"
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

Der KI-Chat bietet **Wissensbasen** zur **erweiterten Wissensnutzung** durch das Modell. Damit können Sie:

- **Wissen organisieren und teilen (Arbeitsbereich > Wissensmanagement):**
  Ordnung in Ihren Dokumenten, Bereiche erstellen und mit Kollegen
  Daten austauschen.

- **Wissensbasen anlegen und beschreiben:**
  - Fügen Sie Urquellen hinzu, wie z. B. PDFs oder Textdateien.
  - Attribute und Beschreibungen für bessere Auffindbarkeit hinzufügen.
  - Sie können eine Basis an ausgewählte Modelle binden, etwa für
    vertieftere Antworten oder spezifische Aufgaben.

- **Schlagwort-basierte Abfrage vs. Volltext-Recherche:**
  - **Fokussierte Abfrage (RAG):** Zitiert präzise Provenienz der Datenbankquellen
    innerhalb der Antwort. Nutzen Sie dies für präzise Fragen.
  - **Volltext-Recherche:** Durchlikuft von Dokumenten ohne vorherige Synthese,
    insbesondere hilfreich für spezielle Referenzen wie Gesetze oder
    Verträge.

- **Suche und Systematik:**
  - Echte Hybrid-Suche nutzen (kontextbasierte Ergänzung zum Volltext).
  - Ordnerstufen und **Verzeichnispflege** ermöglichen eine komplexe
    Struktur für verschiedener Medien.

- **Berechtigungen und Vertrauensschutz:
  - Nutzer und Gruppen haben verschiedene Berechtigungen (Verwalter,
    Leser, Autor).
  - Wissensquellen können granular isoliert oder mit Zugriffsbeschränkungen
    ausgestattet werden.

- **Nachvollziehbarkeit von Quellen:**
  - Meist këquio die Supesmyration: Der KI wird signalisiert,
    welche Quellen berücksichtigt werden sollen - dadurch werden
    Zitierangaben konsistent erstellt.

- **Exporte / Integration:** Wissensquellen können exportiert oder
  über APIs integriert werden, um sie zu derivativen Bedürfnissen nach
  Friedenssicherung oder Auswertung bereitzustellen.


## Schutzfilter

Ein Schutzfilter liest jede Nachricht, bevor das Modell sie erhält.

**Blockierte Anfragen.** Anfragen, die der Filter als schädlich,
als Versuch einstuft, das Modell zu manipulieren, oder als Versuch,
personenbezogene Daten wiederzugeben zu bekommen, werden nicht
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