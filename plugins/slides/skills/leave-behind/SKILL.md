---
name: leave-behind
description: Macht aus einem fertigen Deck ein Leave-behind zum Nachschicken, entweder einen verdichteten Scrollytelling-Onepager mit Kernbotschaften, Zahlen, Diagrammen und nächsten Schritten oder ein druckbares Handout (Folien mit Notizen, A4/PDF). Verwenden bei „mach mir ein Leave-behind“, „was schicke ich nach dem Termin?“, „Handout zum Deck“, „Zusammenfassung zum Nachschicken“, „Onepager aus der Präsentation“ oder /slides:leave-behind.
argument-hint: "[deck.html] [onepager | handout]"
---

# Leave-behind aus einem Deck

**Ablage:** Gilt unter „Meine Vorgaben“ `Ablage: neben Original`, steht `output/` in diesem Skill für den Ordner der Datei, von der du ausgehst (bzw. für einen im Browser gespeicherten Stand im Download-Ordner: den Ordner der Ursprungsdatei). Dann kopierst du nichts nach `output/` oder `input/`, Zwischenstände ausgenommen (`arbeitsordner.md` §2).

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: siehe `KIT/references/arbeitsordner.md` (lies das zuerst).

Auftrag des Nutzers: $ARGUMENTS

## 1. Deck finden
Wie in Skill `bearbeiten` Schritt 1: genannte Datei, sonst das neueste Deck in `output/`. Sag in einem Satz, welche Datei du nimmst.

## 2. Was soll es werden? (nur fragen, wenn unklar)
- **Onepager zum Nachschicken** (Standard): eigenständige Seite, die ohne Vortrag verständlich ist.
- **Handout**: alle Folien mit Sprechernotizen auf A4. Das braucht keine neue Datei: Im Deck mit Präsentationsmodul druckt die Taste
  **H** das Handout (im Druckdialog „Als PDF sichern“). Fehlt das Modul, rüstest du es nach
  (`bash KIT/scripts/modul_einbauen.sh <neue-datei> praesentation`, als neue Version laut Skill `bearbeiten`) und erklärst die Taste H.
  Fehlen Sprechernotizen (`data-notes`), schlägst du vor, sie zu ergänzen.

## 3. Onepager bauen
1. Lies das Deck vollständig: Kernbotschaften (Überschriften), Zahlen, Diagrammdaten (JSON in `figure[data-diagramm]`), Notizen
   (`data-notes`), Kunde, Design (`<!-- DESIGN: … -->`). Lies `KIT/references/regeln.md`.
2. **Verdichten statt kopieren:** Eine Leitaussage oben, danach 3–5 Abschnitte (je eine Aussage mit Beleg), Zahlen als hochzählende
   Kennzahlen (`data-zaehlen`), Diagramme mit denselben Daten (`KIT/references/diagramme.md`), am Ende **nächste Schritte** und
   Ansprechperson (nur aus dem Material, nichts erfinden). Sprechernotizen liefern oft die Begründungen, die auf den Folien fehlen.
3. **Scrollytelling** nach `KIT/references/bausteine.md` (Abschnitt Scrollytelling): Abschnitte blenden beim Scrollen ein
   (`data-einblenden`), Lesefortschritt oben, Navigation mit den Abschnitten (`data-scrolly-nav`). Benenne vorher den **einen
   Scroll-Moment** in einem Satz: für eine Entwicklung über mehrere Schritte (z. B. Ausgangslage → Lösung → Wirkung) eine stehende Grafik
   mit Schritten (`data-scrolly`), für einen Ablauf oder Weg eine Bühne mit Pfad (`data-buehne`, `data-pfad`). Eine zweite, ruhige Bühne
   (etwa ein Band mit Karten) nur weiter unten. Neue Onepager bekommen sanftes Scrollen (`<html data-sanft>`). Alles bleibt ohne Animation
   lesbar und druckbar.
4. **Design wie das Deck.** Struktur aus `KIT/examples/beispiel-scrolly-onepager.html` (scrollbare Seite, nicht 16:9), Druck als A4 hoch.
5. Speichere als neue Datei `output/<thema>-leave-behind__YYYY-MM-DD_HHMM.html`. Dann Module einbauen:
   `bash KIT/scripts/modul_einbauen.sh <datei> scrolly`, bei Diagrammen zusätzlich `… diagramme`, auf Wunsch `… bearbeiten`.
6. Prüfe wie in Skill `neu` Schritt 5, also auch mit `KIT/scripts/scrolly-check.js` bei 1280×800 und 390×844 (Screenshots an den gemeldeten
   Stationen ansehen, beheben, erneut prüfen), zusätzlich einmal mit gedruckter Ansicht (alles sichtbar, nichts abgeschnitten). Ohne
   Browser-Werkzeug sagst du offen, dass nicht visuell geprüft wurde.

## 4. Abgeben
Öffne die Datei im Browser. Nenne Ort und in 2–3 Sätzen, was verdichtet wurde und was bewusst fehlt. Hinweis: Die Datei funktioniert per
Doppelklick und lässt sich als PDF drucken, falls der Empfänger lieber PDFs bekommt.
