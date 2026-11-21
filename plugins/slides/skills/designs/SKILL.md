---
name: designs
description: Zeigt, welche Designs für HTML-Folien verfügbar sind (Hausdesign, msg-Gesellschaften, Kundenfarben, rund 85 Marken-Designs wie Apple, BMW, Ferrari, SAP, Vodafone, Wired, eigene Designs) und hilft bei der Auswahl oder Mischung. Verwenden bei Fragen wie „welche Designs gibt es?“, „was passt für einen Kundenpitch?“, „zeig mir die Designs“.
argument-hint: "[Suchbegriff oder Anlass]"
---

# Designs anzeigen und auswählen

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

Anfrage: $ARGUMENTS

1. Lies `KIT/designs/KATALOG.md` und den Ordner `meine-designs/` im Arbeitsordner
   (sowie den Abschnitt „Meine Designs“ in dessen `CLAUDE.md`).
2. **Ohne Suchbegriff:** Gib eine kompakte Übersicht nach Kategorie:
   - **Eigene Designs** (aus `meine-designs/`) zuerst, das Standard-Design aus „Meine Vorgaben“ markiert,
   - **msg** (*nexinsure* Premium Dark, *m3*),
   - **Kunden** (Kundenfarben, falls vorhanden),
   - **Marken** (Inspiration): nur 10–15 markante Beispiele nennen und auf `KATALOG.md` für alle verweisen.
3. **Mit Suchbegriff oder Anlass:** Empfiehl 2–3 passende Designs mit je einem Satz Begründung.
   Faustregeln: Pitch/Bühne → das Standard-Design, *nexinsure* oder ein ruhiges Luxus-/Automotive-Design.
   Arbeitsunterlage/Druck → hell (z. B. *apple*, *sap*, *notion*). Thought Leadership → Editorial (*wired*, *theverge*, Wirtschaftspresse).
4. Nenne gern eine sinnvolle **Mischung** („Struktur von A, Farbe von B“, siehe `KIT/references/design-uebersetzung.md` §4).
5. Weise darauf hin:
   - `START-HIER.html` im Kit zeigt Beispiele in verschiedenen Designs.
   - Fehlt ein Design, kann man es mit `/slides:design-erfassen` aus einer URL, einer PowerPoint-Vorlage oder Screenshots aufnehmen.
