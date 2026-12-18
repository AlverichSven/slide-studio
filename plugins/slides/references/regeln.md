# Regeln für jedes HTML-Deliverable

Diese Regeln gelten **unabhängig vom Design**. Das Design-Profil bestimmt Farben, Schriften und
Bildsprache. Diese Datei bestimmt Qualität, Struktur und Ablage. Wenn ein Design-Profil
einer Regel widerspricht, gewinnt die Regel. Ausnahme: Der Nutzer will es ausdrücklich anders.

---

## 1. Goldene Regeln

1. **Eine Datei, fertig lauffähig.** Jede Ausgabe ist eine `.html`. Beim Erstellen baut Slide Studio Bausteine per Skript ein;
   die fertige Datei läuft ohne Server, ohne Build und ohne fremde Bibliotheken. Externe Abhängigkeiten sind nur Google Fonts. Bilder und Logos kommen inline als SVG oder `data:`-URI.
   Ein Doppelklick muss reichen, auch offline (dann eben mit Fallback-Schrift).
2. **16:9 und skalierbar über Container Queries.** `.slide` hat `container-type:size` und
   `aspect-ratio:16/9`. Alle Layout-Maße stehen in `cqw` oder `%`, nicht in `px`/`vw`.
   Ausnahmen sind Haarlinien (`1px`) und Schatten.
   Die Folie skaliert vom Laptop bis zum Beamer ohne Verlust.
   (Onepager: Breite in `cqw` eines Containers mit fixem Seitenverhältnis oder fließend mit `clamp()`.)
3. **Nichts wird abgeschnitten.** Jeder Text passt in seine Box.
   - Für feste Labels und Keys (z. B. „COMPOUNDING“): `flex:0 0 auto; white-space:nowrap`.
   - Für umbrechende Titel: `flex:1 1 auto; min-width:0`.
   - Schmale Labels werden sauber ausgeblendet, nie angeschnitten.
   - **Überschriften brechen nur, wenn der Platz wirklich fehlt.** Keine `max-width`, die eine Überschrift
     umbricht, obwohl die Folie breit genug ist. Ausnahme: der große Titel (`h1`) einer Titelfolie mit
     Bildfläche daneben darf bewusst schmal stehen.
   - **Zweifarbige Überschriften und Kernsätze** (Teil in Grundfarbe, Teil in Akzentfarbe) brechen nur
     zwischen den beiden Teilen um: oben der schwarze Teil, unten der farbige, jeder für sich zusammenhängend.
     Nie eine Zeile, die schwarz beginnt und farbig endet. Umsetzung: der farbige `<span>` bekommt
     `display:inline-block`. Passt die Überschrift in eine Zeile, bleibt sie einzeilig.
4. **Genau eine Kernbotschaft pro Folie**, gestützt von höchstens 2–3 Beweis-Blöcken.
5. **Gleich große Karten auf einer Ebene.** Karten nebeneinander in derselben Zeile sind
   **identisch groß**, nämlich so groß wie die größte.
   Umsetzung: `grid-template-columns:repeat(n,1fr)` mit `align-items:stretch`. Die Karte bekommt `height:100%`.
   Der Inhalt variiert, der Rahmen nicht.
6. **Interaktivität nur, wo sie die Botschaft trägt**, z. B. ein stufenloser Regler, den man
   live im Termin zieht, oder eine Animation, die einen Ablauf erklärt. Nie als Selbstzweck.
7. **Tiefe statt Flachheit**, sofern das Design es zulässt: Verläufe, dezente Glows, feines Grain,
   ein maskiertes Raster und gestaffelte Entrance-Animationen.
   Ist ein Design bewusst flach (z. B. Apple, Editorial), wirkt die Folie über Weißraum und Typografie.

## 2. Sprache und Ansprache

- Die Sprache ist **Deutsch**, außer der Nutzer will etwas anderes. Der Ton ist professionell, selbstbewusst,
  klar und nutzenorientiert. Kein Marketing-Geschwurbel, keine Floskeln.
- **Kunden- oder Adressatenname pro inhaltlichem Block genau einmal** nennen. Danach sprichst du
  ihn direkt mit „Sie“ / „Ihr“ an.
  - ✅ „Die Wissensbasis der **Muster Versicherung**: **Ihr** Zukunfts-Asset … sichert **Ihre** Position.“
  - ❌ „… sichert die Position der Muster Versicherung …“ (zweite Nennung im selben Block)
- Ist kein Kunde genannt, schreibst du neutral mit „Sie/Ihr“ oder setzt den Platzhalter `[KUNDE]`.
- Fachbegriffe korrekt verwenden. Zahlen nie erfinden: Fehlende Zahlen als `[ZAHL]` markieren
  und in der Abgabe-Notiz erwähnen.

## 3. Farblogik bei Partner-/Kunden-Gegenüberstellungen

- Die **eigene Seite** (z. B. msg) steht immer in der **Akzentfarbe des Hausdesigns**.
- Die **Kunden-/Partnerseite** steht in der **Kundenfarbe** aus `designs/kunden/`.
  Auf dunklem Grund nimmst du einen leicht aufgehellten Verlauf, damit die Farbe sichtbar bleibt.
- Die Highlight-Farbe (im Standarddesign Gelb `#FFBE0F`) setzt du sparsam ein: nur für „Asset / das Besondere“.

## 4. Logos, Marken und Rechtsgrenzen

- **Offizielle Logos bleiben Original.** Bringt ein Design offizielle Logodateien mit (z. B. `designs/msg/nexinsure/logos.html`
  oder `meine-designs/<id>/assets/`), übernimmst du sie als exakte Kopie, je nach Grund negativ (weiß) oder positiv. Ein Logo wird
  **nie** nachgezeichnet, als Text gesetzt (Firmenname in einer Schrift), umgefärbt oder verzerrt. Beim msg-Design gibt es kein weißes Logo mit rotem Punkt.
- **Absender:** Welches Logo als Absender erscheint, steht unter „Absender-Logo“ in den Vorgaben. Es erscheint auch auf Folien in
  fremden Designs. Fehlt eine offizielle Datei, steht der Absender als Text da und du weist darauf hin.
- Logos anderer msg-Gesellschaften (z. B. m3) nur, wenn die offizielle Datei vorliegt.

- „Im Design von Apple / Porsche / WirtschaftsWoche“ heißt **inspiriert von**: Farbwelt,
  Typografie-Charakter, Raster und Tonalität. Es heißt **nicht**, dass du Logos, Markenzeichen,
  Produktfotos oder geschützte Schriften kopierst. Lizenzierte Schriften (SF Pro, Porsche Next …)
  ersetzt du durch die nächstliegende Google-Font (siehe `design-uebersetzung.md`).
- Keine Folie gibt sich als offizielles Dokument einer fremden Marke aus.
- Kundenlogos nur, wenn der Nutzer sie selbst liefert.

## 5. Ablage und Versionierung

- Ausgaben landen am **Ablageort** (Einstellung „Ablage“, siehe `arbeitsordner.md` §2): `output/` im Arbeitsordner oder neben der Quelldatei.
- **Jede Generierung ist eine neue Datei.** Bestehende Ausgaben werden **nie überschrieben und
  nie umbenannt**. Ältere Stände bleiben als Historie liegen.
- Namenskonvention: `<thema>__YYYY-MM-DD_HHMM.html`, z. B. `schaden-ki-pitch__2026-11-03_1430.html`.
  - `__` (doppelter Unterstrich) trennt Thema und Zeitstempel. 24-Stunden-Zeit.
  - Entstehen mehrere Stände in derselben Minute: `_v2`, `_v3` anhängen.
  - Abgeleitete Varianten (`.pptx`, helle Variante) bekommen einen eigenen, datierten Namen.

## 5a. Erst eine Musterfolie, dann das ganze Deck

Bei einem **neuen Look** baust du zuerst **eine** Musterfolie und erst nach dem Okay des Nutzers den Rest. Ein neuer Look ist:
- ein Design, in dem für diesen Nutzer noch nichts gebaut wurde (keine Datei am Ablageort oder in `output/` mit diesem `<!-- DESIGN: … -->`),
- eine Mischung („Struktur von A, Farbe von B“), ein frisch erfasstes eigenes Design oder ein Designwechsel an einem bestehenden Deck,
- ein Auftrag wie „mach es dunkler / mehr wie Apple / anderes Farbschema“ an mehreren Folien.

So gehst du vor:
1. Wähle die aussagekräftigste Folie (meist Titel oder die Folie mit den meisten Bausteinen) und baue nur sie, als eigene Datei
   `<thema>-muster__YYYY-MM-DD_HHMM.html` am Ablageort. Öffne sie und zeig sie (Screenshot, wenn du ein Browser-Werkzeug hast).
2. Frag knapp: „Passt der Look? Dann baue ich die übrigen [n] Folien so.“ Nenne zwei, drei mögliche Richtungen für Korrekturen
   (z. B. dunkler, weniger Farbe, andere Schrift). Sie unterscheiden sich in der Art, nicht nur im Detail (`references/default-check.md`).
3. Korrekturen setzt du wieder an der Musterfolie um. Erst nach einem Ja baust du das ganze Deck.

Ausnahmen: Einzelfolien, Designs, in denen der Nutzer schon gebaut hat, reine Textänderungen und wenn der Nutzer ausdrücklich
„gleich alles“ sagt. Die Einstellung `Musterfolie: bei neuem Design | immer | nie` unter „Meine Vorgaben“ geht vor (fehlt sie, gilt
„bei neuem Design“).

## 6. Pre-Flight-Checkliste (vor jeder Abgabe abhaken)

- [ ] 16:9, skaliert sauber (Layout nur in `cqw`/`%`).
- [ ] **Kein abgeschnittener Text** in irgendeiner Box (Header, Chips, Karten, Labels).
      Im Browser bei zwei Breiten prüfen, wenn ein Browser-Werkzeug verfügbar ist.
- [ ] **Karten auf einer Ebene gleich groß.**
- [ ] Überschriften einzeilig, wenn sie passen. Zweifarbige brechen nur zwischen den Farbteilen um
      (`scripts/overflow-check.js` prüft beides).
- [ ] Kundenname pro Block nur einmal, danach „Sie/Ihr“.
- [ ] Eigene Farbe und Kundenfarbe korrekt zugeordnet. Highlight-Farbe sparsam.
- [ ] Genau eine Kernbotschaft pro Folie erkennbar.
- [ ] Design-Profil sichtbar umgesetzt (Farben, Schrift-Charakter, Radien, Tonalität).
- [ ] Gestaltungsgrundsätze aus `references/gestaltung.md` eingehalten (z. B. verschachtelte Ecken konzentrisch).
- [ ] Default-Check bestanden (`references/default-check.md`): Keine Folie könnte unverändert zu einem anderen Kunden gehören,
      keine typischen KI-Muster im Text (Dreierreihen, Floskeln, gespiegelte Slogans, Schlussfolie mit Ausrufezeichen).
- [ ] **Onepager und scrollbare Seiten:** `scripts/scrolly-check.js` bei 1280×800 und bei 390×844 ausführen (Fenstergröße per
      Browser-Werkzeug), an den gemeldeten Stationen Screenshots ansehen, alles beheben und erneut prüfen. Keine Seite scrollt waagrecht.
      Ohne Browser-Werkzeug sagst du offen, dass nicht visuell geprüft wurde, und prüfst den Code gegen die Liste im Skript.
- [ ] Datei ist eigenständig lauffähig (Doppelklick), keine Konsolenfehler.
- [ ] Keine fremden Logos und keine erfundenen Zahlen.
- [ ] Neue, datierte Datei am Ablageort, nichts überschrieben.

## 7. Abgabe-Notiz

In 3–5 Sätzen: welche Botschaft wo sitzt, welches Design (und welche Mischung) verwendet wurde,
welche Annahmen und Platzhalter offen sind und welcher Dateipfad entstanden ist. Gibt es eine bewusste Abweichung vom
Üblichen (`references/default-check.md`), nennst du sie in einem Satz mit ihrem Grund.
