---
title: "Terminpläne"
sidebar_label: "Terminpläne"
sidebar_position: 8
description: "Einen öffentlichen Terminplan in next.hessenbox anlegen und Gäste ohne Account freie Zeitfenster buchen lassen"
---
import PageSEO from '@site/src/components/PageSEO';
import VideoFallback from '@site/src/components/VideoFallback';

<PageSEO
  title="Terminpläne"
  description="Einen öffentlichen Terminplan in next.hessenbox anlegen und Gäste ohne Account freie Zeitfenster buchen lassen"
  keywords={["Terminpläne", "next.hessenbox", "Kalender", "Buchung", "Hessischer Hochschulverbund"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Terminpläne

Ein Terminplan ist eine wiederverwendbare **öffentliche Buchungsseite**, die an
einen Kalender angebunden ist. Sie legen Ihre verfügbaren Zeiten einmal fest;
Gäste wählen über einen Link ein freies Zeitfenster — ohne Account.

<VideoFallback
  srcMp4="/docmakerai/clips/appointment-schedules-teaser-de.mp4"
  poster="/docmakerai/clips/appointment-schedules-teaser-de.png"
  captions="/docmakerai/clips/appointment-schedules-teaser-de.vtt"
  captionsLang="de"
  captionsLabel="Deutsche Untertitel"
  alt="Kurzvideo: Terminplan erstellen, öffentlichen Link teilen und als Gast ein Zeitfenster buchen"
  width="640"
  height="360"
/>

:::info
Ein Terminplan ist kein einzelner Termin. Die Buchungen werden in den gewählten
Buchungskalender geschrieben und blockieren diese Zeiten wie andere Termine.
:::

## Terminplan anlegen

![Kalender-Sidebar: roter Kasten und Pfeil markieren den +-Button neben Terminplänen](../assets/hessenbox-appointment-plus-de.png)

1. Öffnen Sie die **Kalender**-App und sehen Sie die linke Sidebar.
2. Unter **Terminpläne** klicken Sie auf **+** (**Neu erstellen**). Ein
   Dialogfenster **Terminplan erstellen** öffnet sich.
3. Füllen Sie den Terminplan aus:

| Feld | Bedeutung |
|------|-----------|
| **Terminname** | Titel, den Gäste auf der Buchungsseite sehen. **Speichern** bleibt deaktiviert, bis das Feld einen Wert hat. |
| **Ort** | Ort des Termins. |
| **Beschreibung** | Kurze Erklärung des Angebots, unter dem Titel. |
| **Dauer (Minuten)** | Länge eines Buchungszeitfensters. |
| **Schritte** | Abstand zwischen Zeitfenstern — Standard 15 Minuten. |
| **Buchungskalender** | Kalender, der die Buchungen aufnimmt. Vorausgewählt **Persönlich**. |
| **Kalender die auf Konflikte überprüft werden sollen** | Kalender, deren bestehende Termine ein Zeitfenster blockieren sollen. |
| **Sichtbarkeit** | **Privat – nur über einen Link erreichbar**: Die Buchungsseite ist über den geteilten Link erreichbar, nicht öffentlich gelistet. |

![Terminplan erstellen: Name, Ort, Beschreibung, Dauer, Buchungskalender, Verfügbarkeit und Planungsgrenzen](../assets/hessenbox-appointment-create-dialog-de.jpg)

4. Unter **Buchungsverfügbarkeit** setzen Sie das Zeitfenster für jeden Wochentag,
   zum Beispiel Montag bis Freitag **09:00** bis **17:00**. **Hinzufügen** erzeugt
   ein zweites Fenster am selben Tag; **Zeitfenster löschen** entfernt eines. Tage
   ohne Fenster zeigen **Keine Zeiten gesetzt**.
5. Unter **Planungsbeschränkungen** passen Sie die Schutzgrenzen an:
   - **Puffer vor dem Termin** und **Puffer nach dem Termin** reservieren Zeit um
     eine Buchung (0 Minuten, bis Sie sie aktivieren und ändern).
   - **Mindestzeit bis zum nächsten Slot** hält eine Pause zwischen Buchungen.
   - **Maximale Zeitfenster pro Tag** begrenzt Buchungen pro Tag.
   - **Begrenzung, wie weit in der Zukunft Termine gebucht werden können** ist
     standardmäßig aktiviert und auf **2 Monate** gesetzt.
6. Klicken Sie **Speichern**. Das Dialogfenster **Terminplan gespeichert**
   bestätigt die Erstellung; **Vorschau** öffnet die öffentliche Buchungsseite und
   **Link kopieren** kopiert ihre Adresse.

Der Terminplan erscheint danach in der Sidebar unter **Terminpläne**.

## Buchungsseite teilen

Die öffentliche Adresse folgt diesem Muster:

```text
https://next.hessenbox.de/index.php/apps/calendar/appointment/<schedule-id>
```

Öffnen Sie **Vorschau** oder nutzen Sie **Link kopieren** aus dem gespeicherten
Dialogfenster oder dem **Aktionen**-Menü des Terminplans und geben Sie die Adresse
an Gäste weiter. Für allgemeine Optionen zum Teilen siehe [Freigaben](./sharing).

![Öffentliche Buchungsseite: Datumsauswähler, Zeitzone und freie Zeitfenster](../assets/hessenbox-appointment-book-de.jpg)

## Zeitfenster buchen (Gast-Ansicht)

1. Wählen Sie ein Datum im Datumsauswähler und, falls nötig, eine Zeitzone.
2. Wählen Sie ein angebotenes Zeitfenster unter **Zeitfenster auswählen**.
3. Geben Sie **Ihr Name**, **Ihre E-Mail-Adresse** und optional eine Notiz unter
   **Bitte senden Sie uns alles, was zur Vorbereitung unseres Treffens beiträgt.**
   ein.
4. Klicken Sie **Termin buchen**. Die Buchung wird in den Buchungskalender
   geschrieben und das Zeitfenster verschwindet von der öffentlichen Seite.

![Buchungsformular: Name, E-Mail-Adresse, optionale Notiz, Zurück und Termin buchen](../assets/hessenbox-appointment-book-form-de.jpg)

Gäste brauchen **kein** next.hessenbox-Konto; der Link ist der einzige Zugang.
Der Terminplan-Eigentümer braucht ein Konto, um den Plan zu erstellen und zu
verwalten.

## Bestehenden Terminplan verwalten

In der Sidebar bietet das **Aktionen**-Menü eines Terminplans:

- **Vorschau** — öffentliche Buchungsseite öffnen
- **Link kopieren** — Buchungsadresse kopieren
- **Duplizieren** — Kopie des Terminplans erstellen
- **Bearbeiten** — dasselbe Formular wieder öffnen; **Aktualisieren** speichert die Änderungen
- **Löschen** — Terminplan entfernen

![Aktionen-Menü eines Terminplans: Vorschau, Link kopieren, Duplizieren, Bearbeiten und Löschen](../assets/hessenbox-appointment-actions-de.jpg)

## Typische Probleme

- **Speichern ist deaktiviert** — zuerst einen **Terminname** eingeben.
- **Keine Zeitfenster sichtbar** — für den Wochentag Start- und Endzeit unter **Buchungsverfügbarkeit** setzen. Tage ohne Fenster zeigen **Keine Zeiten gesetzt**.
- **Ein Zeitfenster verschwindet** — ein geprüfter Konfliktkalender hat dort bereits einen Termin, oder ein Gast hat das Zeitfenster gebucht.
- **Keine Buchungen jenseits des Horizonts** — standardmäßig sind **2 Monate** erlaubt. Ändern Sie **Begrenzung, wie weit in der Zukunft Termine gebucht werden können**, wenn Sie spätere Termine brauchen.
- **Zu wenige Zeitfenster pro Tag** — prüfen Sie **Maximale Zeitfenster pro Tag**, die Puffer und **Mindestzeit bis zum nächsten Slot**.
- **Buchungen landen im falschen Kalender** — prüfen Sie **Buchungskalender**; Buchungen werden dort eingetragen.
- **Gäste sehen die Seite nicht** — teilen Sie den genauen öffentlichen Link. Der Terminplan-Eigentümer braucht ein Konto, Gäste nicht.
- **Der Link ist nicht geschützt** — ein Terminplan-Link ist öffentlich; wer den Link hat, kann buchen. Es gibt keinen automatischen Passwortschutz oder Ablauf wie bei einem Datei-Link.

## Barrierefreiheit

- Beginnen Sie mit `Strg+Pos1` (`Ctrl+Home`) am Seitenanfang und erschließen Sie
  die Seite; verlassen Sie sich nicht auf eine feste Tab-Reihenfolge.
- Die Formularfelder sind benannt: **Terminname**, **Ort**, **Beschreibung**,
  **Dauer (Minuten)**, **Buchungskalender**, **Kalender die auf Konflikte
  überprüft werden sollen** und **Sichtbarkeit**. `Tab` (ggf. mehrfach), bis Sie
  das gewünschte Feld hören.
- Die Wochentagszeilen sind mit dem Tagnamen und den Feldern **Pick a start time
  for …** und **Pick a end time for …** benannt. Buttons **Hinzufügen** und
  **Zeitfenster löschen** folgen jeder Zeile.
- Sie sollten die Dialogüberschriften **Terminplan erstellen**,
  **Buchungsverfügbarkeit** und **Planungsbeschränkungen** sowie den Button
  **Speichern** hören.
- **Für Screenreader** finden Sie Informationen zum Lese- und Fokusmodus im [zentralen Hinweis zur Barrierefreiheit](../#barrierefreiheit). `h` springt zwischen Überschriften, sodass die Abschnittsüberschriften oben schnell orientieren.
- `Escape` verlässt den Fokusmodus des Screenreaders und löscht in der Regel das
  Formular nicht; schließen Sie das Dialogfenster mit dem **Schließen**-Button.
- Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum
  Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine
  Browser-Erweiterung wie Dark Reader.
