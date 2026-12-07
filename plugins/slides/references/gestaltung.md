# Gestaltungsgrundsätze

Allgemeines Design-Handwerk, das für jedes Ergebnis gilt: Folien, Onepager und auch Web-Oberflächen. Die Regeln sind
unabhängig vom Design-Profil. Das Profil bestimmt Farben, Schriften und Radien, diese Datei bestimmt, wie sie
zusammenspielen. Neue Grundsätze kommen als eigener Abschnitt dazu, jeweils mit Regel, Rechnung, Ausnahme und Quelle.

---

## 1. Konzentrische Eckenradien

Liegt ein abgerundetes Element in einem anderen abgerundeten Element (Knopf in Karte, Bild in Kachel, Feld in Panel,
Auswahl in Segmentleiste), müssen die beiden Ecken denselben Mittelpunkt haben. Sonst ist der Abstand an den Seiten
gleichmäßig, in der Ecke aber größer, und genau das wirkt unsauber. Gleiche Radien innen und außen sind deshalb fast
immer falsch.

**Rechnung:** Der innere Radius ist der äußere Radius minus Rahmenbreite minus Innenabstand.

| Außen | Rahmen | Abstand | Innen |
|---|---|---|---|
| 12 | 0 | 4 | 8 |
| 12 | 1 | 4 | 7 |
| 20 | 1 | 6 | 13 |

Der äußere Radius setzt an der Außenkante an, deshalb zählt alles zwischen den beiden Kanten mit, auch ein 1-px-Rahmen.

**Ausnahme bei großem Abstand:** Die Subtraktion gilt nur für kleine Abstände. Bei viel Luft würde der innere Radius
auf 2, dann auf 0 schrumpfen, und die beiden Ecken wirken nicht mehr als Paar. Deshalb:

1. Den inneren Radius nie kleiner machen als die Hälfte des äußeren Radius.
2. Wächst der Abstand weiter, gleitet der innere Radius zurück zu dem Radius, den das innere Element für sich allein
   hätte. Ab einem Abstand vom doppelten äußeren Radius gilt wieder ganz dieser eigene Radius.

**Umsetzung in CSS** (funktioniert mit `px`, `cqw` und jeder anderen Einheit):

```css
.karte  { --r: 20px; --rand: 1px; --abstand: 6px; border-radius: var(--r); border: var(--rand) solid …; padding: var(--abstand); }
.karte > .innen { border-radius: max(calc(var(--r) - var(--rand) - var(--abstand)), calc(var(--r) / 2)); }
```

Bei großem Abstand (ab etwa dem halben äußeren Radius) den inneren Radius bewusst festlegen, zwischen der Hälfte des
äußeren und dem eigenen Radius des inneren Elements. Pillen (`border-radius: 999px`) in Pillen sind immer konzentrisch
und brauchen keine Rechnung.

**Prüfen:** Ecke eines inneren Elements ansehen. Ist der Abstand in der Ecke sichtbar größer als an den Seiten, stimmt
der Radius nicht.

Quelle: Kurzvideo von ariakitjs (Instagram, 2026) zur „concentric border radius“.

---

## 2. Innenabstand von Knöpfen

Gleiche Zahlen oben und an den Seiten sehen nicht gleich aus. Die Zeilenhöhe legt über und unter den Buchstaben leeren
Raum, deshalb wirkt der Abstand oben größer, als er eingestellt ist. Bei 8 px oben und 16 px seitlich sieht die Schrift
oben eher 14 px Luft. Von Hand nachgeschobene Werte stimmen nur für eine Schriftgröße.

**Drei Schritte:**

1. **Seiten aus der Schrift rechnen:** Seitenabstand = oberer Abstand + (Zeilenhöhe − Versalhöhe) / 2. So wächst die
   Seite mit, wenn sich Schrift oder Zeilenhöhe ändern.
2. **In `em` angeben:** oberer Abstand z. B. `0.5em`. Dann skaliert der ganze Knopf mit der Schriftgröße, ohne neue
   Werte je Größe.
3. **Symbol mit negativem Rand:** Ein Symbol am Rand säße sonst oben 8 px, seitlich aber 14 px vom Rand entfernt.
   Rand des Symbols zur Außenseite = oberer Abstand − Seitenabstand (negativ). Dann hat es ringsum denselben Abstand,
   bei jeder Größe.

**Umsetzung in CSS** (`lh` und `cap` können alle aktuellen Browser):

```css
.knopf {
  --py: .5em;
  --px: calc(var(--py) + (1lh - 1cap) / 2);
  padding: var(--py) var(--px);
}
.knopf > svg:first-child { margin-inline-start: calc(var(--py) - var(--px)); }
.knopf > svg:last-child  { margin-inline-end:   calc(var(--py) - var(--px)); }
```

**Prüfen:** Abstand über den Großbuchstaben und neben der Schrift vergleichen. Wirken sie gleich, stimmt es. Ein Symbol
im Knopf hat oben und seitlich denselben Abstand zum Rand.

Quelle: Kurzvideo von ariakitjs (Instagram, 2026) zum Innenabstand von Knöpfen.
