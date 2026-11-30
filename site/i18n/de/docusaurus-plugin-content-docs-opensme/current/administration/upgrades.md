---
title: "openSME-compose aktualisieren"
sidebar_label: "Aktualisierungen"
sidebar_position: 6
description: "Eine bestehende openSME-compose-Installation aktualisieren"
---

# Aktualisierungen

Bei einem Upgrade werden die Container-Images ersetzt und erforderliche
Migrationen angewendet. Folgen Sie der `UPGRADE.md` im Quell-Repository für die
genauen Schritte.

## Allgemeines Vorgehen

1. Release-Hinweise auf Breaking Changes lesen.
2. Den Stack sichern (siehe [Sichern und wiederherstellen](./backup-restore.md)).
3. Die neuen Images herunterladen.
4. Die betroffenen Dienste neu starten.
5. Jeden Dienst prüfen und den SSO-Check ausführen.

## Rollback

Wenn ein Dienst nach dem Upgrade fehlschlägt, aus dem vor dem Upgrade
erstellten Backup wiederherstellen und bei Bedarf DNS zurücksetzen.

## Barrierefreiheit

- Befehle sind als Klartext in Code-Blöcken angegeben.
- Der Status wird als Text im Terminal ausgegeben.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

---

**Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
Betriebssystem oder Browser.