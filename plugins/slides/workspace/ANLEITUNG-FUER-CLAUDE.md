# Slide Studio installieren oder aktualisieren · Anleitung für Claude Code

Diese Datei liegt in der Slide-Studio-ZIP und im Ordner **Dokumente › Slide Studio**. Sie richtet sich an Claude Code.
Slide Studio ist ein privates Projekt von Sven Friederichs, kein offizielles msg-Produkt. Quelle: https://github.com/AlverichSven/slide-studio

**Bittet dich der Nutzer, Slide Studio zu installieren oder zu aktualisieren** („Installiere mir das Slide Studio“, „Aktualisiere Slide
Studio“, „Install/Update Slide Studio“), gehst du so vor. Der Nutzer ist meist kein Entwickler: Erledige alles selbst, sprich einfach,
in seiner Sprache, und nenne Orte so, wie er sie im Finder oder Explorer sieht.

## 1. ZIP besorgen
- Hat der Nutzer eine Datei genannt, nimm sie.
- Sonst lade die neueste Version selbst:
  `curl -fL -o "$HOME/Downloads/Slide-Studio.zip" https://github.com/AlverichSven/slide-studio/releases/latest/download/Slide-Studio.zip`
- Geht das nicht (kein Netz, kein curl), nimm die **neueste** `Slide-Studio*.zip` im Download-Ordner oder öffne
  https://github.com/AlverichSven/slide-studio/releases/latest im Browser und bitte den Nutzer, `Slide-Studio.zip` herunterzuladen.

## 2. Installieren bzw. aktualisieren
```bash
tmp="$(mktemp -d)" && cd "$tmp" && (unzip -q "<pfad-zur-zip>" || tar -xf "<pfad-zur-zip>")
bash "$tmp/Slide Studio/slide-studio/scripts/installieren.sh" "<pfad-zur-zip>"
```
Das Skript legt **Dokumente › Slide Studio** an oder bringt einen vorhandenen Ordner auf die neue Version. Es ändert nie die Inhalte des
Nutzers (`input/`, `output/`, `meine-designs/`, seine Vorgaben in der `CLAUDE.md`) und sichert die alte Version.
Am Ende stehen `ORDNER=…`, `VERSION=…` und `AKTION=neu|update`.

Ohne bash (Windows ohne Git Bash): nur bei einer **Neuinstallation** per PowerShell nach „Dokumente“ entpacken
(`Expand-Archive -LiteralPath "<zip>" -DestinationPath ([Environment]::GetFolderPath('MyDocuments'))`).

## 3. Einrichten (bei `AKTION=neu`)
Lies `<ORDNER>/.claude/skills/slides-einrichten/SKILL.md` und folge ihm gleich in dieser Sitzung (KIT = `<ORDNER>/slide-studio`).
Zuerst kommt das **Standard-Design** (Firmenwebseite oder Bibliothek), dann Ablageort, Sprache und Bearbeiten-Modus.

## 4. Dem Nutzer sagen, wie es weitergeht (kurz)
> **Fertig! Slide Studio [Version] liegt unter Dokumente › Slide Studio.** Öffnen Sie in Claude Code diesen Ordner (Desktop-App: oben
> den Ordner wählen; Terminal: `cd ~/Documents/"Slide Studio"` und dann `claude`) und schreiben Sie einfach, was Sie brauchen.
> Beispiele zum Ausprobieren: `START-HIER.html` (Deutsch) bzw. `START-HERE.html` (English).

Bei einem Update fasst du „Was ist neu“ in zwei, drei Punkten zusammen.

## Updates später
Im Ordner Slide Studio genügt „Aktualisiere Slide Studio“ (Befehl `/slides-aktualisieren`); Claude holt die neueste Version von GitHub.
