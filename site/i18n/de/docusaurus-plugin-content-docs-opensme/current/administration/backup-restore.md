---
title: "Sichern und wiederherstellen in openSME-compose"
sidebar_label: "Sichern & Wiederherstellen"
sidebar_position: 5
description: "Backups sichern, wiederherstellen, verschlüsseln und extern versenden"
---

# Sichern und wiederherstellen

Backups werden verschlüsselt und können extern versendet werden. Die genauen
Befehle stehen in der `backup-restore.md` des Quell-Repositories.

## Was gesichert wird

- Datenvolumes der Dienste (Datenbanken, Dateien, Mail).
- Konfiguration und Geheimnisse (verschlüsselt).
- Der Zustand des Identity Providers.

## Grundablauf

1. Das mit dem Stack gelieferte Backup-Skript ausführen.
2. Backup-Archiv und Prüfsumme verifizieren.
3. Archiv und Verschlüsselungsschlüssel an getrennten Orten aufbewahren.

## Wiederherstellung

1. Den Stack auf dem Zielhost installieren.
2. Volumes und Konfiguration aus dem Archiv wiederherstellen.
3. DNS umstellen und jeden Dienst prüfen.

## Barrierefreiheit

- Backup-Befehle sind als Klartext in Code-Blöcken angegeben.
- Fortschritt wird als Text im Terminal ausgegeben.
- Wenn Sie die Orientierung verlieren, bringt Sie `Strg+Pos1` zurück an den
  Anfang der Seite.

---

**Hoher Kontrast und Dunkelmodus:** Kontrast und dunkle Themen kommen vom
Betriebssystem oder Browser.