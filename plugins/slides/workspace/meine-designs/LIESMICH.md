# meine-designs/

Ihre **eigenen Designvorlagen**, die Claude bei jeder Folie berücksichtigen kann – z. B. das Design Ihres
Bereichs, eines Kunden oder einer Kampagne.

## So kommt ein Design hierher

**Sie haben schon Folien oder HTMLs in Ihrem Design?** Legen Sie sie in `meine-designs/_eingang/` und sagen Sie:
„Analysiere meine Designs im Eingang.“ Claude legt daraus fertige Design-Profile an.

**Einzelne Quelle:** Legen Sie die Quelle in `input/` (PowerPoint-Master, Styleguide-PDF, Screenshots) oder nennen
Sie eine Website, und sagen Sie:

> „Nimm das Design aus input/Bereichsvorlage.pptx als ‚mein-bereich‘ auf und mach es zu meinem Standard.“

Claude legt dann `meine-designs/mein-bereich/DESIGN.md` an und trägt es in `CLAUDE.md` unter „Meine Designs“ ein.

**Von Hand:** Ordner `meine-designs/<id>/` anlegen mit
- `DESIGN.md` – Farben, Schriften, Wirkung, Do's & Don'ts (Vorlage: siehe Skill `design-erfassen`),
- optional `tokens.css`, `assets/` (Logos, Schriften), `beispiele/` (gelungene HTML-Folien als Vorlage),
und die Zeile in `CLAUDE.md` → „Meine Designs“ ergänzen.

Eigene Designs haben **Vorrang** vor der Bibliothek des Kits. Soll ein Design allen zur Verfügung stehen,
schlagen Sie es als Issue auf https://github.com/AlverichSven/slide-studio/issues vor.


**Updates:** Dieser Ordner gehört Ihnen. Neue Versionen von Slide Studio ändern hier nichts.
