---
title: "Erste Schritte mit openSME-compose"
sidebar_label: "Erste Schritte"
sidebar_position: 1
description: "openSME-compose auf dem eigenen Server installieren"
---

# Erste Schritte

Diese Seite ist ein kurzer Einstieg. Die maßgeblichen Anleitungen leben im
[openSME-compose-Repository](https://github.com/tobias-weiss-ai-xr/opensme-compose).

## Voraussetzungen

- Ein Linux-Host mit installiertem Docker und Docker Compose.
- Ein öffentlicher Domainname (oder eine lokale Test-Domain) mit DNS-Eintrag zum Host.
- Mindestens 8 GB RAM und 40 GB freier Speicher für eine kleine Installation.

## Schnellstart

1. Repository klonen:

   ```bash
   git clone https://github.com/tobias-weiss-ai-xr/opensme-compose.git
   cd opensme-compose
   ```

2. Beispieldatei für die Umgebung kopieren und bearbeiten:

   ```bash
   cp .env.example .env
   ```

3. Kern-Profil starten:

   ```bash
   docker compose --profile core up -d
   ```

4. Das Portal unter `https://home.<ihre-domain>` öffnen und mit dem
   Bootstrap-Administrator-Konto anmelden, das in den Compose-Logs ausgegeben wird.

## In zwei Minuten ausprobieren

Ein kleineres „Evaluate"-Profil startet nur das Portal und einige Dienste, damit
Sie die Oberfläche erkunden können, ohne eine vollständige Installation
aufzusetzen. Siehe README-Abschnitt „Evaluate in 2 minutes" für den genauen
Befehl.

## Wohin als Nächstes

- [Architektur](./architecture.md) — wie die Teile zusammenpassen.
- [Dienste](../usage/services.md) — was jede Anwendung leistet.
- [Single Sign-On](../usage/sso.md) — wie Anmeldung und Konten funktionieren.

## Barrierefreiheit

- Befehle sind als Klartext in Code-Blöcken angegeben; kopieren Sie sie mit der
  üblichen Textauswahl Ihres Screenreaders.
- Schritte sind nummerierte Listen; `Tab` bewegt sich in Lesereihenfolge durch die Links.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

---

**Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
Betriebssystem oder Browser.