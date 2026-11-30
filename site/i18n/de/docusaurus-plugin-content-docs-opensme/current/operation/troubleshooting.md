---
title: "Fehlerbehebung für openSME-compose"
sidebar_label: "Fehlerbehebung"
sidebar_position: 8
description: "Häufige Probleme und ihre Diagnose"
---

# Fehlerbehebung

## Ein Dienst startet nicht

- Container-Logs prüfen: `docker compose logs <service>`.
- Die Umgebungsvariablen des Dienstes in `.env` verifizieren.
- Sicherstellen, dass das erforderliche Datenvolume existiert und beschreibbar ist.

## Single Sign-On schlägt fehl

- Prüfen, ob Zitadel vom Dienst-Container erreichbar ist.
- Die OIDC-Client-Konfiguration prüfen (Client-ID, Secret, Redirect-URIs).
- Die Gruppenzugehörigkeit des Benutzers prüfen.

## Das Portal zeigt eine leere Seite

- Die Reverse-Proxy-Logs auf Routing-Fehler prüfen.
- Sicherstellen, dass DNS auf den Host auflöst.
- Browser-Cache leeren und erneut versuchen.

## Barrierefreiheit

- Log-Ausgaben sind Klartext; Screenreader können sie zeilenweise lesen.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

---

**Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
Betriebssystem oder Browser.