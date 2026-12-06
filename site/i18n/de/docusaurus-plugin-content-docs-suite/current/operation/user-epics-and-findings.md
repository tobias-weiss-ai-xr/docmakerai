---
title: "User-Epics und Befunde aus dem Feld"
sidebar_label: "Epics & Befunde"
sidebar_position: 2
description: "Das openEduSuite-Angebot als User-Epics und Stories, dazu das Fehlerregister der Begehung vom Dezember 2026"
---

# User-Epics & Befunde aus dem Feld

Wir beschreiben die Plattform vom Nutzersitz aus: sechs Epics mit den Stories,
an denen Nutzer:innen die Plattform messen dürfen — darunter das Register aller
Befunde, die eine geführte Begehung des laufenden Systems am 2026-12-04
zutage förderte. Jeder Befund hat eine ID, einen Status und eine Folgeaufgabe.

## E1 — Onboarding & Identität

**US-1.1** *Als neue Mitarbeiterin erhalte ich eine Einladungs-Mail und setze
mein openEduSuite-Passwort selbst.* Die Mail trägt den Aktionslink
(Passwort setzen + E-Mail bestätigen) und den Hinweis, dass die Dienste im
Universitätsnetz (bzw. über VPN) erreichbar sind.
**US-1.2** *Als Admin lade ich ganze Staff-Listen ein — previewbar und
idempotent.* Ein Trockenlauf druckt den Empfängerplan, bevor etwas verschickt
wird; fehlende Konten werden bei Bedarf aus dem Verzeichnis importiert.
**US-1.3** *Jede Action-Mail wiederholt den Netzwerk-Hinweis*, damit im
Homeoffice niemand ins Leere klickt.

## E2 — Inventar & Beschaffung

**US-2.1** *Als IT-Verwaltung sehe ich ein belastbares Inventar* — physische
Server, virtuelle Maschinen (eigene Kategorie), Hörsaal-AV, Leih-Notebooks, mit
Standorten und Herstellern. **US-2.2** *Als Einkäuferin steht zu jedem Asset
Bestellnummer und Lieferant — und dieselbe Nummer existiert auf der
Abrechnungsseite als Bestellung.* Inventar- und Rechnungswerkzeug teilen sich
Nummernkreis und Lieferantennamen statt ein zweites Schema zu pflegen.

## E3 — Wissensbasen & Fähigkeiten

**US-3.1** *Ich frage das Basiswissen der Universität ab und bekomme belegbare
Antworten.* **US-3.2** *Ich verwalte mein persönliches Set an Wissensbasen und
bette es per Manifest in mein Agent-Harness ein.* **US-3.3** *Ich installiere
kuratierte Agent-Skills versioniert und prüfbar (SHA-256).*

## E4 — Betrieb & Beobachtbarkeit

**US-4.1** *Operator:innen halten Log-Rauschklassen auf null; Regressionen
melden über den Log-Ruler statt über Tickets.* **US-4.2** *Dienste mit
Mailversand laufen über einen Namespace-Adapter, der Mails übernimmt, protokolliert und
fremde Absender ablehnt.*

## E5 — Portal & Auffindbarkeit

**US-5.1** *Jeder neue Dienst erscheint als Kachel mit korrekter Beschriftung
in allen vier Oberflächensprachen — Laufzeitkatalog und Sprachbundle landen in
einem Commit.* Den Zugang zu den Diensten finden Sie über das [Portal](/suite/usage/portal).

## E6 — GitOps & Auslieferung

**US-6.1** *Ich push auf main; Images bauen, GitOps gleicht ab, Spiegel bleiben
ohne Handreconcile synchron.* **US-6.2** *Bootstrap-Jobs dürfen das Anwenden
neuer Konfiguration nicht blockieren.*

## Befunde, 2026-12-04

| ID | Epic | Befund | Status |
|---|---|---|---|
| DEF-01 | E1 | Keycloaks Action-Mail-Endpoint ist PUT, nicht POST; POST liefert nackten 404 | dokumentiert |
| DEF-02 | E1 | Realm-Standardgruppen leer — Baseline-Leserecht entsteht nicht beim ersten Login | offen |
| DEF-03 | E1 | Verzeichnis-/E-Mail-Feld ist read-only; Personal-Aliase müssen an der Quelle gepflegt werden | offen |
| DEF-04 | E1 | Theme-Job lief viermal in den Backoff: kcadm braucht ein beschreibbares `HOME` | behoben |
| DEF-05 | E1 | UTF-8-Semantik der Theme-Sprachdateien noch nicht empirisch belegt | offen |
| DEF-06 | E1 | Der Sammel-Einloader hat keinen Live-Rundlauf für den Verzeichnis-Import | offen |
| DEF-07 | E2 | Inventar-Cleanup traf Notiztexte statt nur Asset-Tags — Löschrisiko | behoben |
| DEF-08 | E2 | API-Schlüssel als Klartext in `/tmp`, Laufzeit 2046 | offen (Secret-Store) |
| DEF-09 | E2 | Bestellungen im Rechnungskern hängen an Lieferanten-ID, nicht Kunden-ID | dokumentiert |
| DEF-10 | E4 | SMTP-Adapter hebt das Dot-Stuffing nicht auf (RFC 5321 §4.5.2) — führende Punkte reisen doppelt mit | offen |
| DEF-11 | E4 | Adapter kappt lange Protokollzeilen; Empfänger akkumulieren bei MAIL-Retries | offen (klein) |
| DEF-12 | E3/E6 | Abnahme-Gates riefen nacktes `pytest`; die Python-Umgebung der Flotte hat keine globalen Pakete | offen (Normierung auf uv) |
| DEF-13 | E3 | Merge-Konflikt zweier Automatisierungszweige um dieselbe Dokumentdatei | offen |
| DEF-14 | E6 | Ein Sync-Hook blockierte das Anwenden einer neuen ConfigMap bis zum manuellen Eingriff | offen (Hook-Umbau) |
| DEF-15 | E6 | Der Quellcode-Spiegel hängt an einer Arbeitsplatten-Cron — er stirbt mit dem Rechner | offen |
| OBS-16 | E4 | Eine flüchtige „connection refused“-Zeile im Rollout-Fenster; Rauschklassen sonst null | beobachten |

## Folge-Arbeitskette

Live-Seeding der Wissensbasen und Standardgruppen (E1/E3), Dot-Stuffing-Patch
des Mail-Adapters, Normierung der Test-Gates auf `uv`, beide Dienstpasswörter in
den Secret-Store, und der Quellcode-Spiegel als Cluster-Job. Jeder Schritt ist
als Aufgabe im Auslieferungsrepository geführt.

## Barrierefreiheit

- Die Seite wird per Tastatur bedient: `Tab` und `Enter` dienen der Navigation.
- Verlieren Sie die Orientierung, drücken Sie `Strg+Pos1`, um zum Seitenanfang zurückzukehren.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“ oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene Bedienung gilt weiterhin.
