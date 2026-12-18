---
name: aktualisieren
description: Prüft, ob es eine neue Version von Slide Studio gibt, und installiert sie, ohne Inhalte des Nutzers anzufassen. Holt die neueste Version aus der hinterlegten Quelle (GitHub bzw. synchronisierter Ordner) oder dem Download-Ordner, öffnet sonst die Download-Seite. Verwenden bei „Aktualisiere Slide Studio“, „update Slide Studio“, „gibt es eine neue Version?“, „Update holen“, „installiere die neue ZIP“ oder /slides:aktualisieren.
argument-hint: "[pfad-zur-zip]"
---

# Slide Studio aktualisieren

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · Der Nutzer ist meist kein Entwickler: Erledige alles selbst und sprich einfach.

Auftrag des Nutzers: $ARGUMENTS

## 1. Welche Installation?
- **ZIP-Variante** (es gibt `KIT/scripts/aktualisieren.sh` und der Arbeitsordner hat einen Ordner `slide-studio/`): weiter mit Schritt 2.
- **Plugin-Variante** (Befehle heißen `/slides:…`, kein Ordner `slide-studio/`): Aus welchem Marktplatz Slide Studio kommt, zeigt
  `claude plugin list` (`slides@<marktplatz>`). Steht für diesen Marktplatz `autoUpdate` an (Einstellungen, `extraKnownMarketplaces`),
  kommen neue Versionen ohnehin von selbst, wirksam nach einem Neustart. Sofort aktualisieren:
  Liegt der Marktplatz in einem lokalen Ordner (`~/slide-studio-kit`), zuerst `git -C ~/slide-studio-kit pull`. Dann:
  ```bash
  claude plugin marketplace update <marktplatz> && claude plugin update slides@<marktplatz>
  ```
  Danach Claude Code neu starten bzw. `/reload-plugins`.

## 2. Neue Version suchen und installieren
Hat der Nutzer eine ZIP genannt: `bash KIT/scripts/installieren.sh "<zip>"`. Sonst:
```bash
bash KIT/scripts/aktualisieren.sh
```
Das Skript holt die Quelle aus `KIT/scripts/quelle.conf` (direkter Download, synchronisierter Ordner) und sucht zusätzlich in Downloads,
vergleicht die Versionen und installiert die neueste, wenn sie neuer ist. Inhalte des Nutzers bleiben unverändert, die alte Version wird gesichert.

- **Ausgabe `KEINE_NEUERE_VERSION`** (Code 3): Steht ein Link zum Herunterladen dabei und war der direkte Download nicht möglich, öffne ihn im Browser (macOS `open "<Link>"`, Windows
  `start "" "<Link>"`) und sag: „Ich habe die Download-Seite geöffnet. Klicken Sie auf **Herunterladen** und sagen Sie mir Bescheid.“
  Danach das Skript erneut ausführen. Ist auch dann nichts Neueres da, ist Slide Studio aktuell.
- **Tipp für automatische Updates** (einmal anbieten, nur wenn `quelle.conf` einen `SS_SYNC_LINK` enthält und kein synchronisierter
  Ordner gefunden wurde): Im Browser diesen Ordner öffnen und **„Verknüpfung zu ‚Meine Dateien‘ hinzufügen“** wählen. Dann liegt jede
  neue Version automatisch auf dem Rechner, und „Aktualisiere Slide Studio“ genügt.

## 3. Abschluss
- Nenne alte und neue Version und fasse „Was ist neu“ (Ausgabe des Skripts bzw. `slide-studio/NEU.md`) in zwei, drei Punkten zusammen.
- Sag: „Bitte Claude Code einmal neu starten (oder den Ordner neu öffnen), damit die neuen Befehle geladen werden.“
- Die Sicherung `slide-studio.alt-…` kann der Nutzer löschen, wenn alles läuft.
