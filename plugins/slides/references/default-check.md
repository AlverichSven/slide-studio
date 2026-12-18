# Default-Check: erst das Übliche benennen, dann begründet abweichen

Die erste Idee, die einem Modell kommt, ist der Durchschnitt von allem, was es schon gesehen hat. Sie fühlt sich richtig an,
weil sie vertraut ist, und genau deshalb hat das Publikum sie schon hundertmal gesehen. Dieser Check sorgt dafür, dass du
diese erste Wahl bemerkst und bewusst von ihr weggehst, wo die Wahl noch offen ist.

Angepasst nach [antialgorithm](https://github.com/mankidev/antialgorithm) von mankidev (MIT-Lizenz).

## Was Vorrang hat

Design-Profil, „Meine Vorgaben“ in der `CLAUDE.md` des Arbeitsordners, `regeln.md` und `gestaltung.md` gehen immer vor.
Legen sie Palette, Schrift, Raster, Logo oder Tonalität fest, folgst du ihnen und wendest den Check nur auf das an, was
danach noch offen ist. Verlangt der Nutzer ausdrücklich die übliche, schlichte Fassung, bekommt er sie.

## Wo der Check greift

- **Kernbotschaften und Überschriften** jeder Folie.
- **Die Bildidee der Titelfolie** und eines Key Visuals: was zu sehen ist und warum.
- **Die Form der Beweisblöcke:** Nicht jede Aussage braucht drei Karten nebeneinander. Manchmal trägt eine große Zahl, eine
  Zeitleiste, ein Vorher/Nachher oder ein Regler die Aussage besser.
- **Der eine starke Moment einer Folie**, etwa ein Diagramm, eine Animation oder ein Objekt aus der Welt des Kunden.
- **Varianten und Musterfolien** (`regeln.md` §5a): Die angebotenen Richtungen unterscheiden sich in der Art, nicht nur im
  Detail. Eine darf die sichere sein, dann sagst du das. Du empfiehlst eine davon mit einem Satz Begründung.

Nicht für Code, Dateinamen, Pflichttexte (Impressum, Quellenangaben), Zahlen aus dem Material und alles, was der Nutzer
schon entschieden hat.

## Die Regel

1. **Das Übliche benennen.** Sag dir in einer Zeile: „Üblich wäre hier X.“ Beispiel: „Üblich wäre ein Titel ‚Digitale
   Transformation im Bestand‘ über einem abstrakten Netzwerk aus Punkten.“
2. **Vom Fall ausgehen.** Weiche mit dem ab, was nur dieser Fall hat: das Material, der Kunde, sein Bestand, seine Sparte,
   seine Zahlen, der Anlass des Termins, die Leute im Raum. Eine gute Wahl passt nur hierher. Eine übliche Wahl passt überall.
3. **Nicht ins Gegenteil kippen.** „Dunkel statt hell“ oder „minimal statt voll“ ist nur die zweithäufigste Antwort.
4. **Nicht schräg um des Schrägen willen.** Jede Abweichung hat einen Grund, den du in einem Satz mit einer Tatsache aus
   diesem Fall sagen kannst. Hast du keinen, bleib beim Üblichen.

Den Ausgangspunkt nimmst du aus Material und Auftrag, nie aus der Überlegung, was am interessantesten wäre. Diese Überlegung
landet bei allen Nutzern am selben Ort. Ist das Material dünn, fragst du bei einem großen Deck vorher knapp nach dem Anlass
oder dem Publikum. Bei einer Einzelfolie baust du mit einer genannten Annahme und stellst die Frage am Ende.

## Text: typische KI-Muster vermeiden

Ein Satz, der unverändert in eine andere Präsentation passen würde, wird umgeschrieben, bis er das nicht mehr tut.
Das konkrete Detail schlägt die allgemeine Behauptung, das einfache Wort das beeindruckende. Erfinde dafür keine Fakten:
Was im Material fehlt, wird `[ZAHL]` oder bleibt weg.

Diese Muster verraten den Durchschnitt. Du verwendest sie nicht:

- Aufzählungen in Dreiergruppen aus Gewohnheit: drei Adjektive, drei Beispiele, drei Vorteile.
- Gespiegelte Paare und Slogans aus zwei passenden Hälften („Weniger Aufwand, mehr Wirkung“).
- Floskeln, die zu jedem Produkt passen („nahtlos“, „ganzheitlich“, „zukunftssicher“, „auf das nächste Level“), und große
  Versprechen ohne Beleg.
- Rhetorische Fragen, die nur Spannung aufbauen („Was wäre, wenn …?“).
- Ein Schlusssatz oder eine Schlussfolie, die alles noch einmal zusammenfasst und mit Ausrufezeichen aufmuntert.
- Gefühle direkt benannt („spannend“, „begeistert“), wo ein Detail sie zeigen könnte.
- Lange, gleich gebaute Sätze im immer gleichen Rhythmus.
- Emojis und Fettdruck als Gliederung, wo ein ganzer Satz reicht.
- Zahlen, Uhrzeiten oder Daten, die nur konkret wirken sollen, ohne dass das Publikum sie braucht.

Überschriften bleiben ganze, fließende Sätze, die die Aussage der Folie tragen.

## Bild und Layout

- **Das Aussehen kommt aus dem Thema.** Material, Ort, Zeit und Stimmung des Falls liefern das Bild, nicht der
  Look, den ein Modell ohne Anweisung erzeugt. Eine starke Entscheidung führt, der Rest dient ihr.
- **Kein Füllschmuck.** Leuchtende Kugeln, abstrakte Netzwerke, schwebende Würfel, Roboter und Gehirne sagen nichts über den
  Fall. Verläufe, Glows und Grain setzt du ein, wo das Design sie vorsieht (`regeln.md` §1.7), nicht um leere Fläche zu füllen.
- **Symmetrie ist eine Entscheidung,** kein Startpunkt. Nicht alles zentrieren und ausbalancieren, nur weil es nahe liegt.
- **Das Arbeitende bleibt heil.** Kernbotschaft, Zahlen, Achsen, Beschriftungen und Bedienelemente bleiben vollständig,
  lesbar und an ihrem Platz. Gestaltung gehört dahinter, nie darüber.

## Die Flucht wird selbst zur Gewohnheit

Eine Abweichung, die einmal gut ankam, wird beim zweiten Mal zur neuen Standardlösung. Bevor du einen neuen Look zeigst,
sieh dir die zwei, drei jüngsten Dateien am Ablageort an (Kopfkommentar `<!-- DESIGN: … -->`, Titelfolie). Teilt deine
Titelfolie ihren Grundzug mit einer davon, etwa dieselbe Bildidee oder denselben Aufbau, wählst du einen anderen oder
begründest, warum dieser Fall ihn braucht. Achte besonders auf:

- einen „handgemachten“ oder gedruckten Look, nur weil er nicht nach KI aussieht;
- dieselbe kleine Palette, denselben Hintergrund, dieselbe Textur von Deck zu Deck;
- einen Rahmen aus einem fremden Gebiet (Fahrplan, Formular, Landkarte), der über das Thema gelegt wird.

## Prüfung vor dem Zeigen

1. Könnte diese Folie auch zu einem anderen Kunden oder Projekt gehören? Dann ist sie zu allgemein.
2. Ist das, was die meisten zuerst bauen würden? Dann weiter weg damit.
3. Kannst du in einem Satz mit einer Tatsache aus diesem Fall sagen, warum die Wahl hierher passt? Wenn nicht, hat sie
   keinen Grund.

Die Abgabe-Notiz (`regeln.md` §7) nennt in einem Satz die wichtigste Abweichung vom Üblichen und ihren Grund, wenn es eine gibt.
