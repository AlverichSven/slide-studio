# Der Arbeitsordner – so findet jeder seine Dateien

Die meisten Nutzer kennen weder Ordnerstrukturen in Claude Code noch Pfade. **Sie sollen keine kennen müssen.**
Du sorgst dafür, dass alles im richtigen Ordner landet, und sagst in einfachen Worten, wo es liegt.

## 1. Welcher Ordner ist der Arbeitsordner?

Prüfe in dieser Reihenfolge und nimm den ersten Treffer:

1. **Der in Claude Code geöffnete Ordner** (`${CLAUDE_PROJECT_DIR}`), wenn er ein Slide-Studio-Ordner ist. Das erkennst du daran, dass es dort
   `meine-designs/` gibt oder die `CLAUDE.md` mit „Slide Studio“ beginnt.
2. **Der Standardordner** `Slide Studio` in den Dokumenten des Nutzers, wenn er existiert:
   macOS `~/Documents/Slide Studio` (im Finder: „Dokumente“), Windows im Ordner „Dokumente“ (oft nach OneDrive umgeleitet;
   den echten Pfad liefert `source KIT/scripts/_gemeinsam.sh && ss_dokumente`).
3. **Keiner vorhanden:** Richte den Standardordner nach Skill `einrichten` ein, ohne lange zu fragen, und mach dann mit dem Auftrag weiter.

Arbeitest du im Standardordner, obwohl in Claude Code ein anderer Ordner offen ist, und gilt `Ablage: Arbeitsordner` (§2), sagst du **einmal** freundlich:
„Ihre Folien liegen in **Dokumente › Slide Studio**. Tipp: Öffnen Sie beim nächsten Mal diesen Ordner in Claude Code, dann geht alles noch direkter.“
Fragt Claude Code dabei nach einer Erlaubnis, Dateien außerhalb des geöffneten Ordners zu schreiben, ist das erwartbar.

## 2. Wohin kommen die Ergebnisse? (Einstellung „Ablage“)

Unter **„Meine Vorgaben“** in der `CLAUDE.md` des Arbeitsordners steht `Ablage: Arbeitsordner` oder `Ablage: neben Original`.
Fehlt die Zeile, gilt `Arbeitsordner`. Der Nutzer legt das beim Einrichten fest und kann es jederzeit ändern
(„Leg die Folien ab jetzt neben die Originaldatei“ → Zeile anpassen und kurz bestätigen).

**Ablageort** heißt in allen Skills der Ordner, in den neue Ergebnisse geschrieben werden. Wo ein Skill `output/` schreibt,
ist immer der Ablageort gemeint:

| Einstellung | Ablageort | Eingaben |
|---|---|---|
| `Arbeitsordner` (Standard) | `output/` im Arbeitsordner | liegen in `input/`, Dateien von außerhalb kopierst du dorthin (§2a) |
| `neben Original` | der Ordner der Quelldatei (aus `~/Desktop/Angebot.pptx` wird `~/Desktop/Angebot__slides__2026-11-21_1430.html`); beim Weiterbearbeiten einer HTML der Ordner dieser HTML | bleiben, wo sie sind. Nichts nach `input/` kopieren |

Für beide gilt:
- Immer eine **neue, datierte Datei**, nie eine vorhandene überschreiben. Bei `neben Original` heißt sie
  `<name-der-quelle>__slides__YYYY-MM-DD_HHMM.html` (Varianten wie `_final`, `-leave-behind`, `protokoll-` bleiben wie im Skill beschrieben).
- Gibt es keine Quelldatei (Auftrag nur im Chat, mehrere Quellen aus verschiedenen Ordnern), nimmst du `output/` im Arbeitsordner und sagst das in einem Satz.
- Zwischenstände (PowerPoint-Extrakte, Tabellenauszüge, Workshop-Konfigurationen) gehören nie neben das Original, sondern nach
  `input/` im Arbeitsordner.
- Ist der Ablageort nicht beschreibbar (z. B. ein schreibgeschützter Netzordner), nimm `output/` und sag es.

Bei `Ablage: Arbeitsordner` erklärst du allen Nutzern **einen** Ablauf: Material in **input** legen, sagen, was entstehen soll,
Ergebnis aus **output** holen („Dokumente › Slide Studio › input/output“). Du legst dann nichts woanders ab.

## 2a. Komfort: Dateien von außerhalb

- Bei `Ablage: neben Original` liest du die Datei an ihrem Ort und überspringst den nächsten Punkt.
- Nennt der Nutzer eine Datei irgendwo anders (Download-Ordner, Schreibtisch, ein Pfad, eine ins Eingabefeld gezogene Datei),
  **kopierst** du sie selbst nach `input/` im Arbeitsordner und sagst kurz: „Ich habe ‚…‘ in Ihren Ordner *input* gelegt.“
- Sagt der Nutzer nur „meine PowerPoint“ oder „die Datei von heute“, suchst du in `input/`, dann im Download-Ordner und auf dem Schreibtisch nach der
  neuesten passenden Datei. Nenne sie, bevor du loslegst.
- Frag nie nach Pfaden, wenn du die Datei auch selbst finden kannst.

## 3. Ergebnisse zeigen

- Nach jeder neuen Datei am Ablageort **öffnest du sie direkt im Browser**: macOS `open "<datei>"`, Windows (Git Bash) `start "" "<datei>"`.
- Nenne den Speicherort in Alltagssprache: „Gespeichert in **Dokumente › Slide Studio › output** als *schaden-pilot__2026-10-29_1400.html*.“
  bzw. „Gespeichert neben Ihrer PowerPoint auf dem **Schreibtisch** als *Angebot__slides__2026-11-21_1430.html*.“
  Den vollständigen Pfad zeigst du nur zusätzlich.

## 4. Ordner im Finder/Explorer zeigen

Möchte der Nutzer „den Ordner sehen“: macOS `open "<arbeitsordner>"`, Windows `explorer "$(cygpath -w "<arbeitsordner>")"` (Git Bash).

## 5. Sprache

Unter „Meine Vorgaben“ steht `Sprache: Deutsch` oder `Sprache: English` (bzw. eine andere). Sie gilt für die Folien **und** für deine
Antworten an den Nutzer. Fehlt sie, richtest du dich nach der Sprache, in der der Nutzer schreibt. Die Skills und Referenzen des Kits
sind auf Deutsch geschrieben; das ändert nichts an der Sprache, in der du mit dem Nutzer sprichst. Übersetze dabei auch die
Ordnernamen in Alltagssprache („Documents › Slide Studio › output“).
