# Workshop-Modus: Mitschrift und Zusammenarbeit im Termin

Der Workshop-Modus macht aus einem Deck einen **Begleiter für den Termin**. Rechts öffnet sich ein Panel (Reiter **Workshop**,
Taste **W**). Dort schreibt jemand live mit, alle sehen es auf dem Beamer:

- **Notiz · Entscheidung · To-do (Wer, Bis wann) · Offene Frage**, jeweils dem Agendapunkt (der aktuellen Folie) zugeordnet.
- **Termine** mit Start und Ende. Ein Deck kann mehrere Termine abdecken (z. B. Arbeitstage mit fünf Blöcken), dazu ein Zeitplan
  mit „Jetzt“-Markierung.
- **Eingabefelder auf den Folien** (z. B. „Was fehlt mir?“). Was dort eingetragen wird, läuft als Eintrag mit.
- **Entscheidungen mit Optionen:** Frage, feste Optionen (z. B. Go · No-Go · Verschieben), Begründung (optional oder Pflicht).
  Offene Entscheidungen werden gezählt und im Panel aufgelistet, getroffene zeigen, wer wann entschieden hat.
- **Nachvollziehbar:** Jeder Eintrag trägt den Namen der schreibenden Person (Feld „Ihr Name“ im Panel, gilt auch für den
  Bearbeiten-Modus). Änderungen, Löschungen, Entscheidungen und Terminzeiten stehen im **Änderungsprotokoll**.
- **Live-Listen auf den Folien** („Festgehalten“: Entscheidungen, To-dos, offene Fragen), die sich während des Termins füllen.
- **Sichern:** automatisch im Browser, **HTML speichern** schreibt eine neue Datei mit allen Einträgen, außerdem Markdown-Export je Termin
  oder gesamt sowie eine JSON-Sicherung mit Import (z. B. für einen zweiten Rechner).
- Danach baut Claude daraus mit **`/slides:protokoll`** ein sauberes Protokoll.

Modul: `KIT/templates/workshop-modul.html`. Einbauen: `bash KIT/scripts/workshop_einbauen.sh <datei.html> [<konfiguration.json>]`.
Er lässt sich mit dem Bearbeiten-Modus kombinieren (Reihenfolge regelt das Skript).

## Wann du ihn vorschlägst

Achte schon beim Auftrag darauf, ob die Folien **in einem Termin mit mehreren Beteiligten benutzt** werden, in dem etwas erarbeitet
oder entschieden wird. Typische Signale:

- Wörter wie **Workshop, Arbeitstage, Klausur, Offsite, Kick-off, Retro, Review, Planning, Steering, Lenkungskreis, Jour fixe,
  Abstimmung, Moderation, Breakout, Gruppenarbeit, Agenda, Protokoll, Mitschrift, To-dos, Entscheidungsvorlage, Go/No-Go**.
- Das Material enthält eine **Agenda mit Uhrzeiten**, Teilnehmerlisten, Leitfragen („Was brauchen wir?“, „Was fehlt?“) oder offene Entscheidungen.
- Der Nutzer sagt, dass **gemeinsam erarbeitet, gesammelt oder festgehalten** werden soll („live mitschreiben“, „Ergebnisse sichern“).

Ebenfalls ein Signal: **Entscheidungsvorlagen und Reviews**, in denen mehrere Punkte mit Optionen entschieden und begründet werden sollen
(„Bitte entscheiden: Variante A oder B“, „Freigabe ja/nein“, offene Punkte aus einem Konzept).

Kein Signal: Pitch, Kundenpräsentation zum Vorführen, Onepager zum Verschicken, Erklär-Animation.

Siehst du Signale, schlägst du den Workshop-Modus **in einem Satz** vor, in derselben Nachricht wie die übrigen Rückfragen, z. B.:

> „Das klingt nach einem Workshop. Soll ich den **Workshop-Modus** einbauen? Dann schreiben Sie im Termin rechts im Panel Notizen,
> Entscheidungen und To-dos live mit, die Folien ‚Festgehalten‘ füllen sich von selbst, und hinterher mache ich Ihnen daraus ein Protokoll.“

Ohne Antwort und bei klaren Signalen (z. B. „Begleiter für unseren Workshop“) baust du ihn ein. Sonst nicht.
Steht in der `CLAUDE.md` unter „Meine Vorgaben“ `Workshop-Modus: immer | fragen | nie`, gilt das.

## Was du dafür baust

1. **Konfiguration** (`ws-config`, JSON). Schreib sie in eine temporäre Datei und gib sie dem Einbau-Skript mit:
   ```json
   {
     "titel": "Strategie-Workshop Schadenprozess",
     "id": "strategie-workshop-schaden",
     "termine": {
       "t1": { "titel": "Ziele und Ausgangslage", "datum": "2026-11-03", "von": "09:00", "bis": "10:30" },
       "t2": { "titel": "Lösungsideen", "datum": "2026-11-03", "von": "11:00", "bis": "12:30" }
     },
     "personen": ["Vorname Nachname", "…"],
     "startHinweis": "Teams-Aufzeichnung gleichzeitig starten"
   }
   ```
   - `id`: stabil und ohne Datum (Thema der Datei). Unter dieser ID merkt sich der Browser die Einträge, auch über neue Dateiversionen hinweg.
   - `termine` (optional): Ohne Termine ist das ganze Deck ein Termin. Mit Terminen ordnest du jede Arbeitsfolie per `data-termin="t1"` zu.
     Folien ohne `data-termin` (Titel, Zeitplan) gehören zu keinem Termin, dort zeigt das Panel die Übersicht.
   - `personen` (optional): Vorschläge für „Wer“ bei To-dos. Nur Namen, die im Material stehen.
   - `startHinweis` (optional): erscheint beim Starten eines Termins.
2. **Agendapunkte** sind die Folien: `data-title` jeder Arbeitsfolie kurz und eindeutig („Ziele“, „Phase 1 · Anforderung“).
3. **Bausteine auf den Folien** (Gestaltung im Design des Decks, das Modul bringt nur zurückhaltende Grundstile mit):

| Baustein | Markup | Wirkung |
|---|---|---|
| Leitfrage mit Antwortfeld | `<textarea data-ws-feld="p1-fehlt" data-ws-label="Phase 1 · Was fehlt?" data-ws-typ="Offene Frage" placeholder="…"></textarea>` | Eingabe wird ein Eintrag des Typs; `input` für einzeilige Werte |
| **Entscheidung mit Optionen** (bevorzugt) | `<div data-ws-entscheidung="pilot" data-ws-frage="Pilot im ersten Quartal starten?" data-ws-optionen="Go\|No-Go\|Verschieben" data-ws-begruendung="pflicht" data-no-edit></div>` | Das Modul baut Options-Knöpfe, Begründungsfeld und „Entscheidung festhalten“ hinein. Gewählte Option `.ws-gewaehlt`, vorgemerkte `.ws-vorgemerkt`, Block `.ws-entschieden`. Die Entscheidung läuft mit Begründung und Namen als Eintrag mit; Ändern und Zurücksetzen landen im Änderungsprotokoll. Ohne `data-ws-begruendung="pflicht"` ist die Begründung optional |
| Offene Entscheidungen | `<span data-ws-offen></span>` | Zahl der offenen Entscheidungen (Bereich wie bei Listen), `.ws-keine` bei null |
| Einfache Auswahl ohne Begründung | `<button data-ws-feld="gng" data-ws-wert="Go" data-ws-typ="Entscheidung" data-ws-text="Go: Pilot startet im Januar">Go</button>` (+ weiterer Knopf) | Gewählter Knopf bekommt `.ws-gewaehlt`, der Wert läuft als Eintrag mit |
| Wert anzeigen | `<span data-ws-anzeige="termin-z2" data-ws-leer="wird festgelegt"></span>` | Zeigt den Wert eines Feldes an anderer Stelle (`.ws-offen`, solange leer) |
| Festgehalten | `<ol data-ws-liste="Entscheidung" data-no-edit></ol>` · `To-do` · `Offene Frage` · `Notiz` · mehrere: `Entscheidung\|To-do` | Füllt sich live. Bereich: Termin der eigenen Folie; `data-ws-termin="*"` alle, `data-ws-agenda="Ziele"` nur ein Agendapunkt. Ab 7 bzw. 13 Einträgen wird die Schrift kleiner bzw. zweispaltig (`data-dichte`) |
| Anzahl | `<span data-ws-anzahl="To-do"></span>` | Zahl der Einträge, gleicher Bereich wie Listen |
| Zeitplan | `<div data-ws-zeitplan data-no-edit></div>` | Termine nach Tagen, „läuft · noch 12 Min.“, Klick springt zum Termin |

   Listen, Anzahlen und Zeitplan markierst du mit `data-no-edit`, damit der Bearbeiten-Modus sie nicht anbietet.
4. **Bewährter Aufbau je Termin:** Einstiegsfolie (Ziel, erwartetes Ergebnis) → Arbeitsfolien mit Leitfragen-Feldern → ggf. Entscheidungsfolie
   → Folie **„Festgehalten“** mit drei gleich großen Karten (Entscheidungen, To-dos, offene Fragen). Für mehrtägige Formate eine
   Zeitplan-Folie am Anfang. Vorlage: `KIT/examples/beispiel-workshop-begleiter.html`.
5. Das Deck nutzt `KIT/templates/deck.html` (es meldet dem Modul die aktuelle Folie über `window.SlideStudioDeck`). Bei eigenen Decks:
   `window.SlideStudioDeck = { go: n => show(n), current: () => i }` setzen, Klicks in `textarea`/`input` dürfen nicht blättern.
6. **Einbauen als letzter Bauschritt**: erst Bearbeiten-Modus (falls gewünscht), dann
   `bash KIT/scripts/workshop_einbauen.sh output/<datei>.html <konfiguration.json>`. Reihenfolge egal, das Skript ordnet beides.

## Erklären bei der Abgabe (zwei, drei Zeilen)

Rechts **Workshop** (oder Taste **W**) öffnet das Panel. Unten einmal den eigenen Namen eintragen. Typ wählen (Tasten 1–4), schreiben, Enter.
Entscheidungen auf den Folien: Option wählen, begründen, **Entscheidung festhalten**. Mit **Termin starten/beenden** werden
die Zeiten festgehalten. **Am Ende „HTML speichern“** (sichert alle Einträge in einer neuen Datei), danach in Claude Code
**„Mach mir aus <Datei> ein Protokoll“** bzw. `/slides:protokoll`.
Hinweis: Die Einträge liegen bis zum Speichern nur in diesem Browser. Wer auf einem zweiten Rechner weiterschreiben will, nutzt
„Sicherung (JSON) exportieren/importieren“.

## Beim Weiterbearbeiten und Finalisieren

- Enthält eine Datei `id="ws-data"`, stecken darin **erfasste Einträge des Nutzers**. Sie bleiben bei jeder Änderung unverändert erhalten.
- `finalisieren.sh` lässt den Workshop-Modus drin. Nur auf ausdrücklichen Wunsch („ohne Workshop-Panel“) mit `--ohne-workshop` entfernen.
