---
name: bearbeiten
description: Bearbeitet eine bestehende HTML-Folie, ein Deck oder einen Onepager weiter, z. B. Texte, Reihenfolge, Folien ergänzen oder löschen, Karten umbauen, Diagramm ergänzen, Kundenfarbe, anderes Design oder helle Variante, und legt das Ergebnis als neue datierte Version ab. Rüstet auf Wunsch auch den Bearbeiten-Modus (✎ Bearbeiten im Browser) nach. Verwenden, wenn der Nutzer eine vorhandene Datei ändern möchte („nimm die Folie von gestern und …“, „mach die Headline kürzer“, „füg eine Folie hinzu“, „mach das in hell“, „mach die Datei im Browser editierbar“).
argument-hint: "[datei.html] [was geändert werden soll]"
---

# Bestehende HTML weiterbearbeiten

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

**Ablage:** Gilt unter „Meine Vorgaben“ `Ablage: neben Original`, steht `output/` in diesem Skill für den Ordner der Datei, von der du ausgehst (bzw. für einen im Browser gespeicherten Stand im Download-Ordner: den Ordner der Ursprungsdatei). Dann kopierst du nichts nach `output/` oder `input/`, Zwischenstände ausgenommen (`arbeitsordner.md` §2).

Auftrag des Nutzers: $ARGUMENTS

**Werkzeuge:** Standard sind die Shell-Skripte (`bash KIT/scripts/…sh`), die ohne Installation auf Mac und Windows laufen. Python ist optional und nur für gründlichere Varianten da (siehe `KIT/references/werkzeuge.md`; den Befehl findest du unter „Python“ in der `CLAUDE.md`).

## 1. Datei finden
1. Nennt der Nutzer einen Namen oder Pfad, suchst du in dieser Reihenfolge: als Pfad, in `output/`, in `input/`, im Download-Ordner
   (`~/Downloads`, unter Windows `%USERPROFILE%\Downloads`).
2. Ohne Angabe nimmst du die **neueste** HTML-Datei in `output/`. Sag in einem Satz, welche Datei du nimmst.
3. **Gibt es Fassungen derselben Folie** (gleiches Thema, verschiedene Zeitstempel, `_final`, im Browser gespeicherte Fassung im
   Download-Ordner), nimmst du die neueste. Hat der Nutzer im Browser bearbeitet und gespeichert, ist das die gespeicherte Fassung.
   Eine `_final`-Datei nimmst du nur, wenn es keine neuere bearbeitbare Fassung gibt.
4. Liegt die Datei außerhalb von `output/`, **kopierst** du sie zuerst nach `output/` (nichts überschreiben, bei gleichem Namen `_v2`).

## 2. Verstehen, was da ist
- Lies die Datei. Halte fest:
  - **Format:** Einzelfolie, Deck (`<section class="slide">`) oder Onepager (`.page`).
  - **Design:** Kommentar `<!-- DESIGN: … -->` bzw. `SLIDE-STUDIO-BEISPIEL`, sonst die `:root`-Tokens.
  - **Bearbeiten-Modus:** vorhanden, wenn `SLIDE-STUDIO-EDITOR:BEGIN` enthalten ist. Ein Block `id="ss-aenderungen"` ist das Änderungsprotokoll
    aus dem Browser (wer hat wann welchen Text geändert). Es bleibt in der neuen Version erhalten.
  - **Workshop-Modus:** vorhanden, wenn `SLIDE-STUDIO-WORKSHOP:BEGIN` enthalten ist. Steckt `id="ws-data"` in der Datei, sind das
    **erfasste Einträge des Nutzers**: Sie bleiben unverändert erhalten.
  - **Interaktive Teile:** Regler, Animationen, `data-var`-Werte.
- Lies `KIT/references/regeln.md`. Bei Design-Änderungen liest du außerdem das Profil aus `meine-designs/` bzw. `KIT/designs/`
  und `KIT/references/design-uebersetzung.md`.
- Stammt die Datei **nicht** aus Slide Studio (kein 16:9-`cqw`-Raster, fremde Struktur), sag das kurz. Biete dann an, sie mit
  Skill `neu` sauber neu aufzubauen. Kleine Änderungen machst du trotzdem direkt.

## 3. Ändern
- **Nur das, worum gebeten wurde.** Look, Raster, Animationen und Interaktion bleiben, wenn nichts anderes gewünscht ist.
- Übliche Aufträge und wie du sie umsetzt:

| Auftrag | Umsetzung |
|---|---|
| Text ändern, kürzen, schärfen | Direkt im Markup. Die Kernbotschaft bleibt eine Aussage. Die Kundenansprache-Regel (§2) gilt weiter |
| Folie ergänzen / löschen / umsortieren | Neue `<section class="slide">` im Stil der Nachbarfolien. Navigation und Zähler passen sich an. Notizen als `data-notes` |
| Inhalt anders darstellen | Bausteine aus `KIT/references/bausteine.md`: Pipeline, Vergleich, große Zahl, Tabelle, SVG-Diagramm |
| Kundenfarbe / anderer Kunde | `--kunde`/`--kunde-light` aus `KIT/designs/kunden/` bzw. „Meine Kunden“ in der `CLAUDE.md`. `data-var="Kunde"`-Stellen anpassen |
| Anderes Design / helle Variante | Erst eine Musterfolie im neuen Look zeigen (`regeln.md` §5a), nach dem Okay alle Folien. Tokens, Schriften, Atmosphäre und Logo-Variante tauschen. Raster und Inhalt bleiben. Logos nur aus den offiziellen Dateien des Designs bzw. dem Absender-Logo (`regeln.md` §4) |
| „Mach sie im Browser editierbar“ | Nur Schritt 4, keine weiteren Änderungen |
| Präsentieren, Diagramme oder Scrollytelling nachrüsten | `bash KIT/scripts/modul_einbauen.sh output/<neue-datei>.html praesentation\|diagramme\|scrolly`; Diagramme nach `KIT/references/diagramme.md`, Sprechernotizen in `data-notes` ergänzen |
| Diagrammwerte ändern | Im JSON des `figure[data-diagramm]` (nicht im SVG, das entsteht zur Laufzeit). Quelle im Folienfuß anpassen |
| Leave-behind oder Handout dazu | Skill `leave-behind` |
| Workshop-Modus nachrüsten, Termine oder Personen ändern, Leitfragen-Felder oder „Festgehalten“-Folien ergänzen | Nach `KIT/references/workshop-modus.md`: Folien mit `data-termin` zuordnen, Bausteine setzen, Konfiguration als JSON-Datei, dann `bash KIT/scripts/workshop_einbauen.sh output/<neue-datei>.html <konfiguration.json>`. Ohne Konfiguration bleibt die vorhandene erhalten |

- Fehlende Zahlen bleiben `[ZAHL]`. Du erfindest nichts.

## 4. Bearbeiten-Modus
- Hatte die Datei den Bearbeiten-Modus, bleibt er drin.
- Hatte sie ihn nicht, fragst du einmal knapp, ob er jetzt dazukommen soll. Ausnahmen: `CLAUDE.md` sagt `Bearbeiten-Modus: immer`
  (dann einbauen) bzw. `nie` (dann nicht einbauen).
- Einbauen bzw. auf die aktuelle Version bringen: `bash KIT/scripts/editor_einbauen.sh output/<neue-datei>.html` (als letzten Bauschritt).
  Bei fremden Dateien müssen `<script>` und `</body>` am Zeilenanfang stehen. Das passt du vorher per Edit an.
- Vorhandene Module (Präsentieren, Diagramme, Scrollytelling) bleiben drin; `modul_einbauen.sh <datei> <modul>` bringt sie auf die aktuelle Version.
- Ein vorhandener Workshop-Modus bleibt ebenfalls drin. Bring ihn mit `bash KIT/scripts/workshop_einbauen.sh output/<neue-datei>.html`
  auf die aktuelle Version (Konfiguration und Einträge bleiben erhalten). Klingt der Auftrag nach einem Termin, schlägst du ihn wie in Skill `neu` vor.

## 5. Speichern und prüfen
1. Speichere als **neue Datei** `output/<thema>__YYYY-MM-DD_HHMM.html` (Thema aus dem alten Namen, Zeit per `date +%Y-%m-%d_%H%M`).
   Die Vorversion bleibt unverändert liegen, nie überschreiben (`regeln.md` §5).
2. Prüfe wie in Skill `neu` Schritt 5 (Browser-Prüfung mit `overflow-check.js`, bei Decks jede Folie). Ohne Browser-Werkzeug
   gehst du die Checkliste im Code durch.

## 6. Abgeben
Öffne die neue Datei direkt im Browser (`arbeitsordner.md` §3). Nenne sie und in 2–4 Stichpunkten, **was sich gegenüber der Vorversion geändert hat**. Weise auf offene Platzhalter hin.
Mit Bearbeiten-Modus folgt der Hinweis: rechts **✎ Bearbeiten** (Taste E), **HTML speichern**, danach **`/slides:final`**.
