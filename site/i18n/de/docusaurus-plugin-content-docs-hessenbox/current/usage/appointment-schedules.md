---
title: "Terminpläne"
sidebar_label: "Terminpläne"
sidebar_position: 8
description: "Einen öffentlichen Terminplan in next.hessenbox anlegen und Gäste ohne Account freie Slots buchen lassen"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Terminpläne"
  description="Einen öffentlichen Terminplan in next.hessenbox anlegen und Gäste ohne Account freie Slots buchen lassen"
  keywords={["Terminpläne", "next.hessenbox", "Kalender", "Buchung", "Hessischer Hochschulverbund"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "Hochschule"]}
/>

# Terminpläne

Ein Terminplan ist eine wiederverwendbare **öffentliche Buchungsseite**, die an
einen Kalender angebunden ist. Sie legen Ihre verfügbaren Zeiten einmal fest;
Gäste wählen über einen Link einen freien Slot — ohne Account.

:::info
Ein Terminplan ist kein einzelner Termin. Die Buchungen werden in den gewählten
Buchungskalender geschrieben und blockieren diese Zeiten wie andere Termine.
:::

## Terminplan anlegen

![Kalender-Sidebar: roter Kasten und Pfeil markieren den +-Button neben Terminpläne](../assets/hessenbox-appointment-plus.png)

1. Öffnen Sie die **Calendar**-App und sehen Sie die linke Sidebar.
2. Unter **Appointment schedules** klicken Sie auf **+** (**Create new**). Ein
   Dialogfenster **Create appointment schedule** öffnet sich.
3. Füllen Sie den Terminplan aus:

| Feld | Bedeutung |
|------|-----------|
| **Appointment name** | Titel, den Gäste auf der Buchungsseite sehen. **Save** bleibt deaktiviert, bis das Feld einen Wert hat. |
| **Location** | Ort des Termins. |
| **Description** | Kurze Erklärung des Angebots, unter dem Titel. |
| **Duration (minutes)** | Länge eines Buchungsslots. |
| **Increments** | Abstand zwischen Slots — Standard 15 Minuten. |
| **Booking calendar** | Kalender, der die Buchungen aufnimmt. Vorausgewählt **Personal**. |
| **Calendars to check for conflicts** | Kalender, deren bestehende Termine einen Slot blockieren sollen. |
| **Visibility** | **Private – only accessible via link**: Die Buchungsseite ist über den geteilten Link erreichbar, nicht öffentlich gelistet. |

![Terminplan anlegen: Name, Ort, Beschreibung, Dauer, Buchungskalender, Verfügbarkeit und Planungsgrenzen](../assets/hessenbox-appointment-create-dialog.png)

4. Unter **Booking availability** setzen Sie das Zeitfenster für jeden Wochentag,
   zum Beispiel Montag bis Freitag **09:00** bis **17:00**. **Add** erzeugt ein
   zweites Fenster am selben Tag; **Delete slot** entfernt eines. Tage ohne
   Fenster zeigen **No times set**.
5. Unter **Planning restrictions** passen Sie die Schutzgrenzen an:
   - **Buffer before the event** und **Buffer after the event** reservieren Zeit
     um eine Buchung (0 Minuten, bis Sie sie aktivieren und ändern).
   - **Minimum time before next slot** hält eine Pause zwischen Buchungen.
   - **Max slots per day** begrenzt Buchungen pro Tag.
   - **Limit how far in the future appointments can be booked** ist standardmäßig
     aktiviert und auf **2 months** gesetzt.
6. Klicken Sie **Save**. Das Dialogfenster **Appointment schedule saved**
   bestätigt die Erstellung; **Preview** öffnet die öffentliche Buchungsseite und
   **Copy link** kopiert ihre Adresse.

Der Terminplan erscheint danach in der Sidebar unter **Appointment schedules**.

## Buchungsseite teilen

Die öffentliche Adresse folgt diesem Muster:

```text
https://next.hessenbox.de/index.php/apps/calendar/appointment/<schedule-id>
```

Öffnen Sie **Preview** oder nutzen Sie **Copy link** aus dem gespeicherten
Dialogfenster oder dem **Actions**-Menü des Terminplans und geben Sie die Adresse
an Gäste weiter.

![Öffentliche Buchungsseite: Datumsauswähler, Zeitzone und freie Slots](../assets/hessenbox-appointment-book.png)

## Slot buchen (Gast-Ansicht)

1. Wählen Sie ein Datum im Datumsauswähler und, falls nötig, eine Zeitzone.
2. Wählen Sie einen angebotenen Slot unter **Select slot**.
3. Geben Sie **Your name**, **Your email address** und optional eine Notiz unter
   **Please share anything that will help prepare for our meeting** ein.
4. Klicken Sie **Book appointment**. Die Buchung wird in den Buchungskalender
   geschrieben und der Slot verschwindet von der öffentlichen Seite.

![Buchungsformular: Name, E-Mail-Adresse, optionale Notiz, Back und Book appointment](../assets/hessenbox-appointment-book-form.png)

Gäste brauchen **kein** next.hessenbox-Konto; der Link ist der einzige Zugang.
Der Terminplan-Eigentümer braucht ein Konto, um den Plan zu erstellen und zu
verwalten.

## Bestehenden Terminplan verwalten

In der Sidebar bietet das **Actions**-Menü eines Terminplans:

- **Preview** — öffentliche Buchungsseite öffnen
- **Copy link** — Buchungsadresse kopieren
- **Duplicate** — Kopie des Terminplans erstellen
- **Edit** — dasselbe Formular wieder öffnen; **Update** speichert die Änderungen
- **Delete** — Terminplan entfernen

## Warum sich die Bewerbung lohnt

- Sprechstunden werden ein **einziger öffentlicher Link** statt ein E-Mail-Thread.
- Gäste buchen **ohne Account**, was die Hürde für Studierende, externe Partner
  und den Hessischen Hochschulverbund senkt.
- **Konfliktprüfung** und **Buffer** verhindern Doppelbuchungen und Termine direkt
  hintereinander.
- Grenzen wie **Max slots per day** und **how far ahead** halten das Angebot
  überschaubar.
- Das Feature passt zu Beratung, Sprechstunden und Service-Lotsen an den
  Einrichtungen des Verbunds.

## Barrierefreiheit

- Beginnen Sie mit `Strg+Pos1` (`Ctrl+Home`) am Seitenanfang und erschließen Sie
  die Seite; verlassen Sie sich nicht auf eine feste Tab-Reihenfolge.
- Die Formularfelder sind benannt: **Appointment name**, **Location**,
  **Description**, **Duration (minutes)**, **Booking calendar**, **Calendars to
  check for conflicts** und **Visibility**. `Tab` (ggf. mehrfach), bis Sie das
  gewünschte Feld hören.
- Die Wochentagszeilen sind mit dem Tagnamen und den Feldern **Pick a start time
  for …** und **Pick a end time for …** benannt. Buttons **Add** und
  **Delete slot** folgen jeder Zeile.
- Sie sollten die Dialogüberschriften **Create appointment schedule**,
  **Booking availability** und **Planning restrictions** sowie den Button
  **Save** hören.
- **Screenreader (NVDA):** Der Lesemodus erlaubt das Bewegen durch die Seite; der
  Fokusmodus ist nötig, um in Felder zu tippen. `h` springt zwischen Überschriften,
  sodass die Abschnittsüberschriften oben schnell orientieren.
- `Escape` verlässt den Fokusmodus des Screenreaders und löscht in der Regel das
  Formular nicht; schließen Sie das Dialogfenster mit dem **Close**-Button.

Hoher Kontrast und Dark Mode kommen vom Betriebssystem oder Browser — zum Beispiel Windows `Win+Strg+C`, macOS *Increase contrast* oder eine Browser-Erweiterung wie Dark Reader.
