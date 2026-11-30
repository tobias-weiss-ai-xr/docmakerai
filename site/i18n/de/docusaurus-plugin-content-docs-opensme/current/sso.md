---
title: "Single Sign-On in openSME-compose"
sidebar_label: "Single Sign-On"
sidebar_position: 4
description: "Wie Anmeldung und Konten in openSME-compose funktionieren"
---

# Single Sign-On

openSME-compose nutzt Zitadel als Identity Provider. Jeder Dienst im Stack
vertraut Zitadel über OIDC, sodass ein Konto Zugang zu allen gewährt.

## Erste Anmeldung

1. Das Portal unter `https://home.<ihre-domain>` öffnen.
2. Mit dem Bootstrap-Administrator-Konto anmelden.
3. Das Administrator-Passwort sofort ändern.

## Benutzer hinzufügen

Benutzer werden in der Zitadel-Verwaltungskonsole angelegt. Sie werden der
Organisation und den Gruppen zugeordnet, die auf Dienst-Rollen abgebildet sind.

## Anwendungszugriff

Jeder Dienst prüft Gruppen und Rollen des Benutzers, bevor Zugriff gewährt wird.
Wenn sich ein Benutzer am Portal, aber nicht an einem Dienst anmelden kann,
prüfen Sie die Gruppenzuordnung für diesen Dienst.

## Barrierefreiheit

- Anmeldeformulare verwenden Standard-HTML-Eingabefelder; Screenreader lesen
  Beschriftungen und Fehler vor.
- Bei fehlgeschlagener Anmeldung wird die Fehlermeldung als Text neben dem
  Formular angezeigt.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

---

**Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
Betriebssystem oder Browser.