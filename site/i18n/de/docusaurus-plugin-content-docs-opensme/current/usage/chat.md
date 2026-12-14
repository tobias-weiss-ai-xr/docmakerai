---
title: "Team-Chat (Tuwunel)"
sidebar_label: "Team-Chat"
sidebar_position: 5
description: "Der Chat-Dienst der openSME-Suite: Element Web auf einem Tuwunel-Homeserver — Anmeldung, der geteilte Raum, der KI-Bot und Betriebshinweise zu Registrierungstoken und dem Synapse-Umstieg"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Team-Chat (Tuwunel)" description="openSME-Chat mit Element auf Tuwunel: Anmeldung, geteilter Raum, KI-Bot, Betriebshinweise" keywords={["openSME", "tuwunel", "matrix", "element", "chat"]} />

# Team-Chat (Tuwunel)

Chat in der openSME-Suite ist ein Matrix-Homeserver — seit Dezember 2026
**Tuwunel** (Rust, eingebettetes RocksDB), das die bisherige Synapse-Instanz
ersetzt hat. Für Nutzer ändert sich nichts: Element Web bleibt die Oberfläche.

## Für Nutzer

1. **Anmelden** mit dem Konto der Administration (Benutzername + Passwort).
   Konten entstehen über das *Registrierungstoken* des Mandanten; das erste
   Konto eines frischen Servers wird Admin.
2. **Der geteilte Raum.** Jede Installation startet mit einem öffentlichen
   Raum (`#support`).
3. **Der Assistenten-Bot** bedient den geteilten Raum über das
   Modell-Gateway der Suite: `!ai <frage>`, `!entwurf <text>`, `!brief`.

## Für den Betrieb

Die Verkabelung liegt in `services/tuwunel.yml` der Compose-Kette; der
Service-Key heißt bewusst weiter `synapse` (Broker und Element erreichen
`http://synapse:8008`), der Container heißt `opensme-tuwunel`.

### Die Knöpfe

| Variable | Bedeutung |
|---|---|
| `MATRIX_DOMAIN` | **der einzige Chat-Host-Knopf**: server_name und Router-Regelleitlinien laufen identisch daraus (Default `matrix.home.<apex>`); Tuwunel friert den Servernamen beim Erststart in die Datenbank ein |
| `CHAT_REGISTRATION_TOKEN` | Pflicht für `/register`; `openssl rand -hex 16` |
| `TUWUNEL_APPSERVICE_DIR` | Read-only-Verzeichnis der Appservice-Registrierungen (`services/tuwunel.d/`) |
| `TUWUNEL_RATE_LIMITING__LOGIN__ACCOUNT__*` | Token-Bucket auf **erfolgreiche** Logins; das Overlay hebt ihn an (10 Burst, einer pro ~50 s), sonst hungert sich ein neu startender Bot selbst aus (429) |
| `TUWUNEL_CONFIG` | Identity-Provider-Schicht (`services/tuwunel.config/oidc.toml`, role-gerendert, 0600, `userid_claims=["email","sub"]`); die Auswahl läuft über die Umgebung, nicht über `-c`, weil sonst der Health-Check des Images die Konfiguration nicht sieht |

### Die Broker-Appservice

Der API-Broker meldet sich als **Application Service** an (`_broker*`-virtuelle
Nutzer, ohne Passwörter). Das Registrierungsfile setzt `url: null` — ein
**fehlendes** `url`-Feld bricht den gesamten Appservice-Loader (nur ein
Log-Log), das erfahren am Cutover-Tag. Als Datei liegt es mit Modus `0600`,
das Token ist identisch mit `INTERCOM_BROKER_MATRIX_AS_SECRET`.

### Bootstrap (frischer Server)

Bootstrap: `scripts/chat-bootstrap.py` (stdlib-only) registriert den Bot-Nutzer
und legt `#support` an — idempotent.

### Was der Synapse-Umstieg änderte

PostgreSQL + Python → eine Rust-Binary mit RocksDB (Chat berührt die Suite-DB
nicht mehr); Login-Limits zählen erfolgreiche Logins statt Fehlversuche;
Query-Parameter müssen sauber encoded sein (das `filter`-JSON des Bots);
OIDC-Login wieder vorhanden (`[[global.identity_provider]]`; das statische Callback-Segment `/_tuwunel/sso/callback/zitadel` löst das Henne-Ei-Problem zwischen client_id und Redirect-Liste); Admin-API läuft über den Admin-Raum (`!admin …`). Die
alte `synapse_db` bleibt als Offline-Backup liegen.

### Verifikation

Die Laufzeit-Journey `tests/05-e2e/tuwunel_chat.py` prüft gegen einen live
Server (Discovery, Token-Ablehnung, Wegwerf-Registrierung, Raum, Nachricht →
Sync, Appservice-Kapitel); der Layer-0-Vertrag
`tests/00-static/check_chat_tuwunel.py` bewacht die Umstiegs-Entscheidungen.

## Barrierefreiheit

- Nachrichtenfeld, Raumliste und Senden-Button sind gewöhnliche
  Bedienelemente: `Tab` erreicht sie, `Enter` sendet.
- Verlieren Sie die Orientierung, drücken Sie `Strg+Pos1`, um zum
  Seitenanfang zurückzukehren.
- **Hochkontrast und Dunkelmodus:** Kontrast und dunkle Themes kommen vom
  Betriebssystem oder Browser — Windows `Win+Strg+C`, macOS „Kontrast erhöhen“
  oder eine Browser-Erweiterung wie Dark Reader. Bietet die App ein eigenes
  dunkles Theme, schalten Sie es in den Einstellungen; die oben beschriebene
  Bedienung gilt weiterhin.
