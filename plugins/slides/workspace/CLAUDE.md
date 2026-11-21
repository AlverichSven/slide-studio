# Slide Studio

Dieser Ordner ist ein **Slide-Studio-Arbeitsordner**. Hier entstehen hochwertige HTML-Folien, Decks und
Onepager mit Claude Code. Die Regeln, Vorlagen und die Designbibliothek kommen aus dem Slide-Studio-Kit
(Skills `/slides:neu`, `/slides:pptx`, `/slides:bearbeiten`, `/slides:final`, `/slides:protokoll`, `/slides:leave-behind`, `/slides:aktualisieren`, `/slides:designs`, `/slides:design-erfassen`, `/slides:einrichten`).

**Ablauf für alle:** Material in `input/` → Claude sagen, was entstehen soll → Ergebnis aus `output/`.

**Für Claude:** Bei jedem Auftrag zu Folien, Präsentationen, Decks, Onepagern oder „HTML im Design von …“
nutzt du die Slide-Studio-Skills. Die Vorgaben in diesem Dokument gehen den Standards des Kits vor.

## Ordner

| Ordner | Zweck |
|---|---|
| `input/` | Material für Aufträge: PowerPoint, PDF, Notizen, Screenshots, Logos |
| `output/` | Fertige HTML-Dateien, immer neu und datiert (`<thema>__YYYY-MM-DD_HHMM.html`), nichts wird überschrieben. Bei `Ablage: neben Original` landen sie stattdessen neben der Quelldatei |
| `SO-GEHTS.html` | Spickzettel für den Nutzer (Doppelklick) |
| `ANLEITUNG-FUER-CLAUDE.md` | Installation und Update für Claude (bei Updates ersetzt) |
| `meine-designs/` | Eigene Designvorlagen, je Design ein Unterordner mit `DESIGN.md` (siehe `meine-designs/LIESMICH.md`) |

## Meine Vorgaben

<!-- Hier tragen Sie ein, was Claude IMMER berücksichtigen soll. Einfach Text ändern oder ergänzen. -->
- **Standard-Design:** noch nicht festgelegt <!-- Claude fragt beim Einrichten: Firmenwebseite oder Design aus der Bibliothek -->
- **Absender-Logo:** keins <!-- Logo-Datei aus meine-designs/<id>/assets/, wird beim Einrichten aus der Firmenwebseite übernommen -->
- **Sprache:** wie der Nutzer schreibt <!-- Deutsch | English | … gilt für Folien und Antworten -->
- **Ablage:** Arbeitsordner <!-- Arbeitsordner (input → output) | neben Original (Ergebnis neben die Quelldatei) -->
- **Bearbeiten-Modus:** fragen (Standard ja) <!-- immer | fragen | nie -->
- **Musterfolie:** bei neuem Design <!-- bei neuem Design | immer | nie: erst eine Folie zur Abstimmung zeigen, dann das ganze Deck -->
- **Workshop-Modus:** fragen (Claude schlägt ihn vor, wenn es nach einem Workshop oder Termin klingt) <!-- immer | fragen | nie -->
- **Python:** noch nicht geprüft <!-- python3 | py -3 | nicht vorhanden – Claude trägt das beim Einrichten ein -->
- **Immer berücksichtigen:** –

## Meine Designs

<!-- Eigene Designs aus meine-designs/. Claude trägt neue Designs hier automatisch ein. -->
| ID | Ordner | Wofür |
|---|---|---|
| – | – | – |

## Meine Kunden

<!-- Kunden mit Kundenfarbe. Fehlt ein Kunde in der Bibliothek, Farbe hier eintragen: Name | Primär-Hex | Verlaufs-Hex -->
| Kunde | Primärfarbe | Verlaufsspitze |
|---|---|---|
| – | – | – |
