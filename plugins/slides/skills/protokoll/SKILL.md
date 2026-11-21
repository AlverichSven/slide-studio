---
name: protokoll
description: Baut aus den im Workshop-Modus erfassten Einträgen (Notizen, Entscheidungen, To-dos mit Wer/Bis, offene Fragen) ein sauberes Protokoll als HTML-Onepager in output/, auf Wunsch zusätzlich als Markdown. Quelle ist die im Browser gespeicherte HTML (Workshop-Modus „HTML speichern“), eine JSON-Sicherung oder ein Markdown-Export. Verwenden, wenn der Nutzer sagt „mach mir ein Protokoll“, „fass den Workshop zusammen“, „was haben wir entschieden?“, „To-do-Liste aus dem Termin“ oder /slides:protokoll aufruft.
argument-hint: "[gespeicherte-datei.html | sicherung.json | notizen.md]"
---

# Protokoll aus dem Workshop-Modus

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

**Ablage:** Gilt unter „Meine Vorgaben“ `Ablage: neben Original`, steht `output/` in diesem Skill für den Ordner der Datei, von der du ausgehst (bzw. für einen im Browser gespeicherten Stand im Download-Ordner: den Ordner der Ursprungsdatei). Dann kopierst du nichts nach `output/` oder `input/`, Zwischenstände ausgenommen (`arbeitsordner.md` §2).

Auftrag des Nutzers: $ARGUMENTS

Hintergrund zum Workshop-Modus: `KIT/references/workshop-modus.md`.

## 1. Quelle finden
1. Nennt der Nutzer eine Datei, suchst du sie als Pfad, in `output/`, in `input/` und im Download-Ordner (`~/Downloads`, Windows `%USERPROFILE%\Downloads`).
2. Ohne Angabe nimmst du die **neueste** passende Datei aus `output/`, `input/` und dem Download-Ordner:
   HTML mit `id="ws-data"`, `Notizen_*_Sicherung__*.json` oder `Notizen_*.md`. Gibt es mehrere Fassungen desselben Workshops,
   gilt die neueste. Sag in einem Satz, welche Datei du nimmst.
3. Dateien außerhalb von `output/` **kopierst** du nach `input/` (nichts überschreiben).
4. Findest du nur das Deck ohne Einträge: Die Einträge liegen dann noch im Browser. Bitte den Nutzer, im Workshop-Panel
   **„HTML speichern (mit allen Einträgen)“** oder **„Sicherung (JSON) exportieren“** zu klicken, und mach danach weiter.

## 2. Einträge lesen
```bash
bash "KIT/scripts/workshop_daten.sh" "<datei.html | sicherung.json>"
```
Die Ausgabe enthält die **Konfiguration** (Titel, Termine mit Datum/Uhrzeit, Personen) und die **Einträge** als JSON:
`entries[]` mit `type` (Notiz · Entscheidung · To-do · Offene Frage), `text`, `wer`, `bis` (JJJJ-MM-TT), `termin`, `agenda` (Agendapunkt = Folientitel),
`time`, `autor` (wer den Eintrag geschrieben hat), `begruendung` (bei Entscheidungen), `del` (gelöscht, **ignorieren**), dazu:
- `termine{}` mit tatsächlichem `start`/`end`,
- `entscheidungen{}` je Entscheidungs-Baustein: `frage`, `optionen`, `wahl` (leer = **offen**), `begruendung`, `von`, `zeit`, `termin`, `agenda`,
- `log[]`: Änderungsprotokoll (`zeit`, `wer`, `aktion`, `ziel`, `detail`).

Mehrere Datenblöcke führst du über `id` zusammen (jüngstes `mod` gewinnt). Markdown-Exporte liest du direkt.

## 3. Protokoll aufbauen
Inhalt (nur, was in den Einträgen steht, nichts erfinden):
1. **Kopf:** Titel des Workshops, Datum bzw. Zeitraum, je Termin geplante und tatsächliche Zeiten. Teilnehmende nur, wenn sie aus `personen`
   oder den Einträgen hervorgehen.
2. **Auf einen Blick:** 3–5 Sätze Zusammenfassung, ausschließlich aus den Einträgen abgeleitet.
3. **Entscheidungen:** nummeriert, mit Termin und Agendapunkt; bei Entscheidungs-Bausteinen Frage, gewählte Option, verworfene Optionen,
   Begründung und wer entschieden hat.
   **Offene Entscheidungen** (`wahl` leer) stehen in einem eigenen, deutlich markierten Block mit ihren Optionen.
4. **To-dos:** Tabelle *Was · Wer · Bis · Termin*, nach Fälligkeit sortiert. Fehlt Wer oder Bis, steht dort **„offen“** (hervorgehoben),
   damit es nachgezogen wird.
5. **Offene Fragen:** Liste, mit Agendapunkt.
6. **Notizen:** je Termin und Agendapunkt in der Reihenfolge der Folien, chronologisch.
7. **Nachvollziehbarkeit** (kurz, am Ende): wer mitgeschrieben hat (`autor`), und aus `log[]` die geänderten oder zurückgesetzten Entscheidungen
   und gelöschten Einträge. Den vollständigen Verlauf nur, wenn der Nutzer ihn möchte.

Regeln:
- Formulierungen der Einträge übernimmst du **sinngemäß unverändert**. Glätten (ganze Sätze, Tippfehler) ist erlaubt, Inhalte ändern nicht.
  Unklare Einträge kennzeichnest du mit „(unklar, bitte prüfen)“.
- Kundenansprache und Sprache nach `KIT/references/regeln.md` und den „Meine Vorgaben“ in der `CLAUDE.md`.
- **Design:** wie das Deck, aus dem die Einträge stammen (Kommentar `<!-- DESIGN: … -->`), sonst das Standard-Design. Format **Onepager**
  (Struktur aus `KIT/examples/beispiel-onepager.html`), gut druckbar (A4 hoch, `@media print`), Tabellen mit gleich breiten Spalten je Ebene.
- Datei: **neu** `output/protokoll-<thema>__YYYY-MM-DD_HHMM.html` (Zeit per `date +%Y-%m-%d_%H%M`), nichts überschreiben.
- Auf Wunsch zusätzlich `output/protokoll-<thema>__YYYY-MM-DD_HHMM.md` (gleicher Inhalt, für Mail, Confluence oder Teams).
  Als Word- oder PowerPoint-Datei nur, wenn der Nutzer das ausdrücklich möchte und ein passender Skill verfügbar ist.

## 4. Prüfen und abgeben
- Prüfe wie in Skill `neu` Schritt 5 (kein abgeschnittener Text, Tabellen passen auf die Seite).
- Öffne das Protokoll direkt im Browser (`arbeitsordner.md` §3). Nenne Ort und Zahlen in einem Satz („7 Entscheidungen, 12 To-dos, davon 3 ohne
  Verantwortliche, 4 offene Fragen“) und weise auf To-dos ohne Wer/Bis hin.
