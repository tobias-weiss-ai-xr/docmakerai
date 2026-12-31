---
title: "Erste Schritte mit SOGo 6"
description: "Erste Schritte mit SOGo 6 — Anmeldung, Bedienoberfläche, Einstellungen und der grüne Speichern-Button"
sidebar_label: "Erste Schritte"
---
import VideoFallback from '@site/src/components/VideoFallback';

# Erste Schritte mit SOGo 6

Willkommen! Diese Seite hilft Ihnen, sich mit der SOGo 6-Oberfläche vertraut zu machen, sodass Sie sofort loslegen können.

## Anmelden

Öffnen Sie Ihren Browser und geben Sie die URL Ihrer SOGo 6-Instanz ein (die öffentliche Demo finden Sie unter `https://demov6.sogo.nu/`). Die Anmeldung ist ein **zweistufiges Formular**:

1. Tragen Sie Ihre **E-Mail-Adresse** ein, wählen Sie bei Bedarf die Oberflächensprache und klicken Sie auf **Weiter**
2. Tragen Sie Ihr **Passwort** ein, setzen Sie optional **Angemeldet bleiben** und klicken Sie auf **Anmelden**

Nach erfolgreicher Anmeldung landen Sie in Ihrem **E-Mail**-Posteingang. Die öffentliche Demo zeigt einen Banner „Demo Version“ — klicken Sie auf **Got it**, um ihn auszublenden.

## Die Bedienoberfläche

Nach der Anmeldung besteht die SOGo-Oberfläche aus vier Hauptbereichen:

- **Kopfbereich** — Suche, erweiterte Suche und Ihr **Avatar** (oben rechts: Design, Profil, Einstellungen, Abmelden).
- **Modulleiste** — Wechseln Sie zwischen **E-Mail**, **Adressbücher**, **Kalender** und **Aufgaben**.
- **Erstellen-Schaltfläche** — **Neue Nachricht** in E-Mail, daneben ein **Dreipunkt-Menü** (⋯), mit dem Sie aus jedem Modul ein Ereignis, einen Kontakt oder eine Aufgabe erstellen.
- **Hauptbereich** — Ordnerliste, Listenansicht und Lesebereich des aktiven Moduls, rechts zusätzlich eine Leiste mit Mini-Widgets (Kalender, Adressbuch, Aufgaben, Notizen).

![Die SOGo 6-Anmeldeseite mit E-Mail-Feld, Sprachauswahl und Passkey-Option](./assets/login-page.png)

<VideoFallback
  srcMp4="/docmakerai/clips/login-page.mp4"
  poster="/docmakerai/clips/login-page.png"
  captions="/docmakerai/clips/login-page-de.vtt"
  captionsLang="de"
  captionsLabel="Deutsche Untertitel"
  alt="Kurzclip: Eingabe der E-Mail-Adresse auf der SOGo 6-Anmeldeseite"
  width="640"
  height="400"
/>

## Einstellungen (Avatar-Menü)

Klicken Sie auf Ihren **Avatar** in der oberen rechten Ecke und wählen Sie **Profil**, **Sicherheit**, **Allgemein**, **Kalender**, **Adressbücher** oder **E-Mail**, um den jeweiligen Einstellungsbereich zu öffnen. Dort konfigurieren Sie Sprache, Zeitzone, Datums- und Zeitformate, Benachrichtigungen, Signaturen und mehr.

Das **Dreipunkt-Menü** (⋯) neben der Erstellen-Schaltfläche ist nicht für Einstellungen da — es erstellt aus jedem Modul heraus neue Einträge: **Ereignis erstellen**, **Neuer Kontakt**, **Neue Aufgabe**.

:::warning[Grünen Speichern-Button verwenden]

Klicken Sie immer auf den **grünen Speichern-Button**, um Ihre Änderungen zu bestätigen. Einstellungen werden **nicht** automatisch gespeichert — wenn Sie die Seite verlassen, ohne auf Speichern zu klicken, gehen Ihre Änderungen verloren.

:::

## Abmelden

Klicken Sie auf Ihren **Avatar** in der oberen rechten Ecke des Kopfbereichs und wählen Sie **Abmelden**, um Ihre Sitzung zu beenden. Sie gelangen zur Anmeldeseite zurück, die danach nur noch den E-Mail-Schritt zeigt. Details finden Sie unter [Abmelden](./sogo-logout).

## Barrierefreiheit

### Tastaturnavigation

SOGo 6 unterstützt die vollständige Tastaturnavigation für die Anmeldung.

| Aktion | Tastenkombination | Hinweise |
|--------|----------------------------------|---------------------------|
| Zum E-Mail-Feld navigieren | `Tab` (ggf. mehrfach) drücken, bis Sie hören: das E-Mail-Feld — es ist in der Regel das erste Feld der Formularfelder |
| Sprachauswahl öffnen | `Tab` zur Sprach-Schaltfläche, `Eingabetaste` zum Öffnen, Pfeiltasten zum Wählen |
| Zum Passwort-Schritt wechseln | `Tab` zu **Weiter**, dann `Eingabetaste` |
| Zum Passwort-Feld wechseln | `Tab` nach dem E-Mail-Schritt |
| „Angemeldet bleiben“ umschalten | `Tab` zum Kontrollfeld (Checkbox), `Leertaste` zum Umschalten |
| Anmeldeformular absenden | `Eingabetaste` im Passwort-Feld oder auf der Schaltfläche **Anmelden** |

Das Formular ist live in zwei Schritten verifiziert: Der erste Bildschirm bietet das E-Mail-Feld, die Sprachauswahl und eine Schaltfläche **Weiter**; der zweite Bildschirm zeigt die gewählte Adresse, das Passwort-Feld mit Passwort-Auge (Passwort anzeigen), das Kontrollfeld „Angemeldet bleiben“ und die Schaltfläche **Anmelden**. `Escape` erreicht zunächst den Fokusmodus des Screenreaders und leert die Eingaben nicht — das Formular bleibt ausgefüllt.
> **NVDA-Hinweis:** NVDA startet im *Lesemodus*. Formularfelder schalten
> automatisch in den *Fokusmodus*; mit `NVDA+Leertaste` wechseln Sie manuell.
> Zwischen Überschriften springen Sie mit `h` (nur im Lesemodus). Alle
> übrigen Hinweise auf dieser Seite gelten für jedes gängige Screenreader-Programm.

### Screenreader-Workflow


1. Ob der Screenreader die Seite nach dem Laden vorliest, hängt von dessen Einstellungen ab. Verlässlicher Einstieg: mit `Strg+Pos1` an den Seitenanfang springen und die Seite anschließend schrittweise durch Navigieren mit `Tab` erschließen
2. `Tab` (ggf. mehrfach) zum E-Mail-Feld — angesagt als Bearbeiten-Feld für Ihre E-Mail-Adresse
3. Geben Sie Ihre E-Mail-Adresse ein
4. `Tab` zu **Weiter** und drücken Sie `Eingabetaste`
5. `Tab` zum Passwort-Feld — "Passwort, Bearbeiten, leer"
6. Geben Sie Ihr Passwort ein
7. `Tab` zum Kontrollfeld „Angemeldet bleiben“ — der Screenreader sagt z. B. „…, Kontrollfeld nicht aktiviert“ an (der zugängliche Name weicht je nach Instanz vom sichtbaren Label ab)
8. `Leertaste` zum Umschalten (falls gewünscht)
9. `Tab` zur Schaltfläche **Anmelden** und drücken Sie `Eingabetaste`

### Hochkontrastmodus

SOGo 6 verfügt derzeit über keinen integrierten Hochkontrastmodus. Browser-/Betriebssystem-Alternativen:
- **Windows:** `Win+Strg+C` schaltet den Hochkontrast um
- **macOS:** Systemeinstellungen → Bedienungshilfen → Anzeige → Kontrast erhöhen
- **Browser-Erweiterungen:** Dark Reader, High Contrast (Chrome)

