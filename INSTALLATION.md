# Installation

> Slide Studio ist ein **privates Projekt von Sven Friederichs, kein offizielles msg-Produkt** (siehe [NOTICE.md](NOTICE.md)).
> English: see [README.md](README.md) and [INSTALL-FOR-CLAUDE.md](INSTALL-FOR-CLAUDE.md).

**Voraussetzung:** nur **Claude Code** (Desktop-App, Terminal oder VS Code). Weder Python noch Programmierkenntnisse.

## Am einfachsten: Claude machen lassen

In Claude Code schreiben:

> Installiere mir Slide Studio von https://github.com/AlverichSven/slide-studio

Claude installiert Slide Studio als **Plugin** (wenn die Claude-Kommandozeile vorhanden ist) oder als **Ordner** Dokumente › Slide Studio
und richtet es mit Ihnen ein: Standard-Design (Ihre Firmenwebseite oder ein Design aus der Bibliothek), Ablageort, Sprache,
Bearbeiten-Modus. Die Anleitung, nach der Claude vorgeht, steht in [INSTALL-FOR-CLAUDE.md](INSTALL-FOR-CLAUDE.md).

| | Plugin | Ordner (ZIP) |
|---|---|---|
| Befehle | `/slides:neu` … in **jedem** Ordner | `/slides-neu` … im Ordner Slide Studio |
| Ablage „neben Original“ | aus jedem Ordner | wenn Claude im Ordner Slide Studio läuft und Sie den Pfad nennen |
| Updates | „Aktualisiere Slide Studio“ (`claude plugin update`) | „Aktualisiere Slide Studio“ (lädt die neueste ZIP von GitHub) |

## Von Hand

**Plugin** (Terminal):
```
claude plugin marketplace add AlverichSven/slide-studio
claude plugin install slides@slide-studio
```
Claude Code neu starten, dann `/slides:einrichten`.

**Ordner:** [Slide-Studio.zip](https://github.com/AlverichSven/slide-studio/releases/latest/download/Slide-Studio.zip) herunterladen und
**wirklich entpacken** (Windows: Rechtsklick → „Alle extrahieren…“ → Ziel „Dokumente“; Mac: Doppelklick, dann den Ordner **Slide Studio**
nach „Dokumente“ ziehen). Ordner in Claude Code öffnen und „Richte Slide Studio ein“ sagen.

## Ihre Inhalte bei Updates

Updates ersetzen nur das Kit. **Nie angetastet:** Ihre `CLAUDE.md` mit den Vorgaben, `input`, `output` und `meine-designs`.

## Deinstallieren

- **Plugin:** `claude plugin uninstall slides@slide-studio`, optional `claude plugin marketplace remove slide-studio`.
- **Ordner:** Ordner `slide-studio` und `.claude/skills/slides-*` im Ordner Slide Studio löschen. Ihre Inhalte behalten Sie.

## Probleme?

| Problem | Lösung |
|---|---|
| Startseite zeigt keine Bilder | ZIP wurde nicht entpackt, sondern direkt geöffnet. Entpacken und `START-HIER.html` im Ordner öffnen |
| Befehle `/slides:…` fehlen | `/reload-plugins` oder Claude Code neu starten, mit `/plugin` prüfen, ob `slides` aktiviert ist |
| Claude fragt um Erlaubnis | Normal, z. B. beim Anlegen von Dateien: „Erlauben“ wählen |
| Folie zeigt Standardschriften | Keine Verbindung zu Google Fonts. Die Folie funktioniert trotzdem |
| „bash nicht gefunden“ (Windows) | Claude Code unter Windows mit Git for Windows einrichten |

Fragen und Ideen: [GitHub Issues](https://github.com/AlverichSven/slide-studio/issues).
