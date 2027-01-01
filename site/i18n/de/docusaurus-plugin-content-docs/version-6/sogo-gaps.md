---
title: "Gap-Analyse"
description: "Prüfung auf fehlende Assets, verwaiste Dateien und SOGo-6-UI-Unterschiede in der veröffentlichten SOGo-6-Dokumentation"
sidebar_label: "Gap-Analyse"
---

# Gap-Analyse — SOGo-6-Dokumentation

> **Letzte Prüfung:** 2026-12-31
> **Umfang:** `site/versioned_docs/version-6/` (Englisch), `site/i18n/de/docusaurus-plugin-content-docs/version-6/` (Deutsch), beide `assets/`-Ordner sowie `site/static/clips/`
> **Methode:** automatisierter Asset- und Clip-Abgleich plus eine skriptgesteuerte Live-Sitzung in der SOGo-6-Demo unter `https://demov6.sogo.nu/` (demo/demo)

---

## 1. Asset-Prüfung (✅ SAUBER)

Jede Screenshot-Referenz in beiden version-6-Bäumen zeigt auf eine vorhandene Datei, und jedes ausgelieferte Asset wird von mindestens einer Seite referenziert.

| Baum | Assets auf Festplatte | Referenziert | Fehlend | Verwaist |
|---|---|---|---|---|
| `versioned_docs/version-6/` (EN) | 29 | 29 | 0 | 0 |
| `i18n/de/…/version-6/` (DE) | 18 | 18 | 0 | 0 |

Der DE-Baum enthält bewusst weniger Screenshots: Seine Seiten betten die gemeinsamen Clips aus `site/static/clips/` ein und behalten nur die Schritt-Screenshots, die von den EN-Aufnahmen abweichen.

## 2. Clip-Prüfung (✅ SAUBER)

| Prüfung | Ergebnis |
|---|---|
| `VideoFallback`-Einbettungen in den beiden version-6-Bäumen | 40 |
| Clips (`srcMp4`) und Poster (`poster`) referenziert von version-6-Seiten | 24 + 24 — alle in `site/static/clips/` vorhanden |
| Kaputte Clip-Referenzen | 0 |
| Clips ohne Untertitelspur | 0 (WebVTT-Gate: scripts/check_vtt_captions.py) |

Die Liste der Clips ohne Untertitel in `scripts/tests/test_docs_quality.py` (`_VIDEOS_WITHOUT_CAPTIONS`) ist nun leer und das Gate ist strikt: Jede veröffentlichte Clip-Einbettung muss eine WebVTT-Spur tragen, erzwungen durch `scripts/check_vtt_captions.py`.

## 3. Live-UI-Prüfung (2026-12-31) — Feststellungen und Korrekturen

Geprüft mit einer skriptgesteuerten Browser-Sitzung (Playwright/Chromium) in der Live-SOGo-6-Demo, angemeldet als demo/demo. Alles Folgende wurde aus der laufenden Oberfläche gelesen — nicht aus dem Gedächtnis oder aus älteren Aufnahmen.

### 3.1 In der Live-Demo verifiziert

| Bereich | Verifiziertes Verhalten |
|---|---|
| Einstiegs-URL | `https://demov6.sogo.nu/` leitet auf die lokalisierte App unter `/en` weiter; der frühere `/SOGo/`-Pfad endet mit einem 404 |
| Anmeldung | Zweistufiges Formular — E-Mail-Adresse, Sprachauswahl und **Weiter**, danach Passwort, **Angemeldet bleiben** und **Anmelden** |
| Avatar-Menü (oben rechts) | Design (Dunkel/Hell/Auto), **Profil**, **Sicherheit**, Einstellungs-Einträge **Allgemein**, **Kalender**, **Adressbücher**, **E-Mail** sowie **Abmelden** |
| Dreipunkt-Menü (⋯) | Nur Erstellen-Aktionen — **Ereignis erstellen**, **Neuer Kontakt**, **Neue Aufgabe** |
| Modulleiste | **E-Mail**, **Adressbücher**, **Kalender**, **Aufgaben** als Tabs unterhalb des Kopfbereichs |
| Widget-Leiste rechts | Mini-Widgets für Kalender, Adressbuch, Aufgaben und Notizen |
| Einstellungsseiten | **Allgemein**, **Kalender**, **Adressbücher**, **E-Mail**, **Profil** (Identitäten und Signaturen), **Sicherheit** (Passwortänderung, Zwei-Faktor-Authentifizierung) — jedes Einstellungsformular endet mit **Zurücksetzen** und **Speichern** |
| Aufgaben-Modul | In der Demo verfügbar, mit Beispielaufgaben |
| Abmelden | Beendet die Sitzung und führt zur Anmeldeseite; danach wird nur der E-Mail-Schritt angezeigt |

### 3.2 Gefundene und in dieser Runde behobene Lücken (✅ BEHOBEN)

| Dokument | Veraltete Angabe vor der Prüfung | Korrektur (auf der DE-Seite und dem EN-Pendant) |
|---|---|---|
| `sogo-login.md` | Beispiel-URL `https://demov6.sogo.nu/SOGo/` (in der Live-Demo tot) | Beispiel-URL ist jetzt `https://demov6.sogo.nu/` |
| `sogo-login.md` | Einschrifige Anmeldung: Benutzername und Passwort in einem Formular mit **Anmelden**-Button | Zweistufige Anmeldung dokumentiert: E-Mail-Adresse, **Weiter**, danach Passwort und **Anmelden** |
| `sogo-login.md` | Einstellungen über das Dreipunkt-Menü (⋯) | Einstellungen über das Avatar-Menü; das Dreipunkt-Menü erstellt nur Ereignisse, Kontakte und Aufgaben |
| `sogo-login.md` | Modulnamen **Kalender** und **Kontakte** | Live-Beschriftungen **Kalender** und **Adressbücher** |
| `sogo-preferences.md` | Dreipunkt-Menü öffnet die Einstellungsseite; ein Tab **Benachrichtigungen** und eine Einstellung **Erster Wochentag** | Einstellungen über das Avatar-Menü; die Allgemein-Tabelle listet die Live-Felder (Sprache, Zeitzone, Datums- und Zeitstil, Standardansicht, Benachrichtigungen) |
| `sogo-spec-auth-session.md` | Standard-URL `https://demov6.sogo.nu/SOGo/` in zwei Pipeline-Tabellen | Korrigiert zu `https://demov6.sogo.nu/` |

### 3.3 Einschränkungen der Demo-Instanz (verifiziert, auf den betroffenen Seiten dokumentiert)

- Das Avatar-Menü zeigt einen **Delegieren**-Eintrag, der in der Demo deaktiviert ist — siehe `sogo-delegation.md`
- Die Kontaktliste ließ sich in der geprüften Demo-Sitzung nicht laden ("Could not load contacts"); die Kontakt-Seiten zeigen den Ablauf wie auf dem dedizierten SOGo-6-Teststack aufgenommen
- Ressourcen-Konten sind in der Demo nicht angelegt — siehe `sogo-resource-booking.md`
- Die ausgelieferte Anmelde-Aufnahme zeigt eine Passkey-Option; das hängt von der Instanzkonfiguration ab, die demov6-Demo zeigt derzeit nur den E-Mail-Schritt

---

## 4. Dokumentationsbestand (Endzustand)

### 26 Tutorial-Seiten

| Bereich | Seiten | Abgedeckte Funktionen |
|---|---|---|
| Grundlagen | `sogo-login.md`, `sogo-logout.md`, `sogo-password-change.md`, `sogo-preferences.md` | Anmeldeablauf, Abmelden über das Avatar-Menü, Passwortänderung und Zwei-Faktor-Authentifizierung, Einstellungen |
| Kalender | `sogo-calendar-create-event.md`, `sogo-calendar-recurring.md`, `sogo-calendar-views.md`, `sogo-calendar-edit-delete.md`, `sogo-calendar-ical.md`, `sogo-calendar-share.md`, `sogo-calendar-subscribe.md`, `sogo-calendar-freebusy.md` | Ereigniserstellung, Wiederholungen, Ansichtswechsel, Bearbeiten/Löschen, iCal-Import/-Export, Freigaben, Abonnements, Frei/Gebucht |
| Kontakte | `sogo-contacts-add.md`, `sogo-contacts-edit-delete.md`, `sogo-contacts-import-export.md` | Kontaktformular, Bearbeiten, vCard-Import/-Export |
| E-Mail | `sogo-mail-read.md`, `sogo-mail-compose.md`, `sogo-mail-reply-forward-delete.md`, `sogo-mail-folder-management.md`, `sogo-mail-folders-filters.md`, `sogo-mail-signatures.md`, `sogo-vacation.md` | Lesen, Verfassen, Antworten/Weiterleiten/Löschen, Ordner, Filter, Signaturen, Abwesenheitsnotiz |
| Werkzeuge | `sogo-global-search.md`, `sogo-delegation.md`, `sogo-tasks.md`, `sogo-resource-booking.md` | Globale Suche, Delegation, Aufgaben, Ressourcenbuchung |

Fünf `sogo-spec-*.md`-Seiten dokumentieren die Aufnahme-Szenarien hinter diesen Tutorials.

### Qualitäts-Hinweise

- **Einheitliches Format**: alle Tutorials folgen derselben Vorlage (Front Matter, Einführung, Voraussetzungen, Schritte mit Visualisierungen, Barrierefreiheits-Abschnitt, Tab Fehlerbehebung)
- **Aufnahmen**: 18 Abläufe wurden live vom SOGo-6-Teststack neu aufgenommen; Schritt-Screenshots und Clips sind in beiden Bäumen verdrahtet
- **Erweiterte Funktionen**: Delegation, Aufgaben und Ressourcenbuchung tragen Infrastruktur-Hinweise, wo die Demo den vollen Ablauf nicht zeigen kann

---

## 5. Verlauf der Lückenschließung (Runden 2026-06)

Die ersten Prüfrunden (2026-06-16) haben 15 bekannte Lücken geschlossen: 14 fehlende Schritt-Screenshots wurden neu aufgenommen, Seiten für Abmelden, Einstellungen, Kalender-Bearbeitung und Ansichtswechsel, iCal- und Kontakte-Import/-Export, globale Suche, Mail-Lesen, Antworten/Weiterleiten/Löschen, Ordnerverwaltung, Filter, Signaturen, Passwortänderung, Delegation, Aufgaben und Ressourcenbuchung wurden geschrieben und 10 verwaiste GIF-/PNG-Dateien wurden aus dem deutschen Baum entfernt. Diese Arbeit ist Teil des veröffentlichten Baums; die Abschnitte oben spiegeln die Nachprüfung vom 2026-12-31 wider.

## 6. Offene Punkte

| Priorität | Punkt | Status |
|---|---|---|
| P1 | WebVTT-Untertitel für die 19 gelisteten Clips | ✅ Erledigt — jede veröffentlichte Clip-Einbettung trägt eine WebVTT-Spur, erzwungen durch scripts/check_vtt_captions.py |
| P3 | Mehrstufige kommentierte Aufnahmen für den Ablauf calendar-create-event | 🟡 Geplant |
| P3 | Diese Live-Prüfung nach dem nächsten SOGo-6-UI-Update wiederholen | 🟡 Wiederkehrend |

**Zusammenfassung:** Die version-6-Bäume sind asset-seitig sauber (0 fehlend, 0 verwaist, 0 kaputte Clip-Referenzen). Die Live-Nachprüfung vom 2026-12-31 gegen demov6.sogo.nu ergab sechs veraltete UI-Aussagen in drei Seiten (plus DE-Spiegel); alle wurden in dieser Runde behoben. Offen sind nur noch die geplanten mehrstufigen Aufnahmen.

## Barrierefreiheit

### Tastaturnavigation

In der Live-Demo verifiziert (2026-12-31): SOGo 6 hat keine anwendungseigenen Tastenkombinationen. Verlässlich sind `Tab` (Fokus bewegen), `Eingabetaste` (aktivieren), `Escape` (Dialoge und Menüs schließen) und die nativen Pfeiltasten in Dropdowns und Listen.

| Ziel | So erreichen Sie es |
|---|---|
| Modul wechseln | `Tab` (ggf. mehrfach), bis Sie hören: die Modul-Schaltfläche, zum Beispiel „Kalender, Schaltfläche“, dann `Eingabetaste` |
| Menü öffnen (Erstellen-Menü oder Avatar-Menü) | `Tab` zur Schaltfläche, `Eingabetaste` zum Öffnen, Pfeiltasten zwischen den Einträgen, `Eingabetaste` aktiviert |
| Dialog oder Menü verlassen | `Escape` — der Dialog schließt sich, Ihre Eingaben bleiben erhalten |

### Reihenfolge der Screenreader-Navigation

1. Kopfbereich mit Suche und der Avatar-Schaltfläche ganz rechts
2. Modulleiste mit E-Mail, Adressbüchern, Kalender und Aufgaben
3. Modulinhalt — Ordnerliste, Listenansicht und Hauptbereich
4. Dialoge und Menüs öffnen sich über der aktuellen Ansicht

Ein verlässlicher Einstieg ist `Strg+Pos1` an den Seitenanfang, danach erschließen Sie die Seite mit `Tab`.

### Hochkontrastmodus

SOGo 6 verfügt derzeit über keinen integrierten Hochkontrastmodus. Browser-/Betriebssystem-Alternativen:
- **Windows:** `Win+Strg+C` schaltet den Hochkontrast um
- **macOS:** Systemeinstellungen → Bedienungshilfen → Anzeige → Kontrast erhöhen
- **Browser-Erweiterungen:** Dark Reader, High Contrast (Chrome)

- **Orientierung:** verlieren Sie Ihren Platz, drücken Sie `Strg+Pos1`, um zum
  Seitenanfang zurückzukehren und von dort weiterzunavigieren.
