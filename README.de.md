<img src="assets/avatar.svg" width="88" align="right" alt="Slide Studio">

# Slide Studio

**Folien im Design der Großen, ohne Vorkenntnisse.** · [English](README.md)

Sie legen eine PowerPoint, ein PDF, eine Excel-Datei oder ein paar Notizen ab und nennen ein Design: Ihr eigenes Corporate Design,
„im Design von Apple“, „wie Mercedes-Benz“, „im Stil von McKinsey“ oder „Mix aus Porsche und Apple“. Claude Code baut daraus eine
eigenständige, animierte 16:9-HTML-Präsentation, die per Doppelklick läuft. Außer Claude Code ist nichts zu installieren.

> **Privates Projekt von Sven Friederichs. Kein offizielles msg-Produkt.** Ich habe Slide Studio für meine eigenen Folien gebaut und
> pflege es allein, in meinem eigenen Tempo. Wer es nützlich findet, darf es gern nutzen; Gewährleistung und Support gibt es nicht.
> Ideen und Fehler: [GitHub Issues](https://github.com/AlverichSven/slide-studio/issues).

## Installation: ein Satz an Claude Code

Claude Code öffnen (Desktop-App, Terminal oder VS Code) und schreiben:

> Installiere mir Slide Studio von https://github.com/AlverichSven/slide-studio

Claude liest [INSTALL-FOR-CLAUDE.md](INSTALL-FOR-CLAUDE.md), installiert Slide Studio (als Plugin oder, wenn das nicht geht, als Ordner
**Dokumente › Slide Studio**) und richtet es mit Ihnen ein:

1. **Zuerst Ihr Corporate Design.** Nennen Sie Ihre Firmenwebseite: Claude übernimmt Farben, Schriften, Logo und Tonalität und
   macht daraus Ihr Standard-Design. Oder Sie wählen eines von rund 90 Designs aus der Bibliothek (Beratungen, Automobil,
   Tech-Marken, Medien, msg …).
2. **Wohin die Ergebnisse kommen.** In einen festen Ordner (`input` → `output`) oder **direkt neben die Originaldatei**:
   aus `~/Schreibtisch/Angebot.pptx` wird `~/Schreibtisch/Angebot__slides__2026-11-21_1430.html`.
3. **Sprache** (Deutsch, Englisch …) und ob Folien ein **Bearbeiten-Menü** bekommen, mit dem Sie Texte im Browser ändern.

Alles lässt sich später ändern: „Ändere meine Slide-Studio-Einstellungen“, „Leg die Folien ab jetzt neben die Originaldatei“,
„Neues Standard-Design: https://example.com“. Updates: „Aktualisiere Slide Studio“.

## Was Sie bekommen

| | |
|---|---|
| **PowerPoint → HTML** | Bestehende Folien werden auf die Kernbotschaft verdichtet und neu gebaut, nicht abgepaust |
| **Jedes Design** | Rund 90 Marken-Profile, Mischungen („Struktur von A, Farben von B“), eigene Designs aus Webseite, PowerPoint-Vorlage, Styleguide oder Screenshots |
| **Präsentieren** | Referentenansicht (P), Laser (L), Spotlight (S), Zeichnen (Z), Schwarzbild (B), Handout (H), **Morph-Übergänge** |
| **Excel → Diagramme** | Linie, Balken, Donut, Wasserfall, animiert und im Design |
| **Leave-behind** | Macht aus einem Deck einen Scrollytelling-Onepager zum Nachschicken |
| **Bearbeiten ohne Programmieren** | Optionales Menü (E) für Texte und Schriftgrößen mit Änderungsprotokoll; `/slides:final` entfernt es |
| **Workshop-Modus** | Panel (W) für Notizen, Entscheidungen, To-dos und offene Fragen je Agendapunkt; `/slides:protokoll` baut das Protokoll |

**Erst anschauen:** [START-HIER.html](START-HIER.html) im Browser öffnen. Dort sehen Sie Beispielfolien in verschiedenen Designs und
können Morph-Übergänge, Referentenansicht, Diagramme und den Workshop-Modus ausprobieren. Ausführlich: [UEBERBLICK.md](UEBERBLICK.md).

## Befehle

Sie brauchen sie nicht, normale Sätze genügen. Im Plugin beginnen sie mit `/slides:`, in der Ordner-Variante mit `/slides-`.

| Befehl | Zweck |
|---|---|
| `/slides:neu` | Neue Folie, neues Deck oder neuer Onepager aus beliebigem Input in jedem Design |
| `/slides:pptx` | PowerPoint auslesen und als HTML neu bauen |
| `/slides:bearbeiten` | Bestehende HTML weiterbearbeiten (Texte, Folien, Design, helle Variante) |
| `/slides:final` | Im Browser bearbeitete Fassung finalisieren |
| `/slides:protokoll` | Protokoll aus dem Workshop-Modus |
| `/slides:leave-behind` | Scrollytelling-Onepager oder Handout aus einem Deck |
| `/slides:designs` | Designs ansehen und auswählen |
| `/slides:design-erfassen` | Eigenes Design aufnehmen (Webseite, PPTX-Vorlage, PDF, Screenshots) |
| `/slides:einrichten` | Einrichten und Einstellungen |
| `/slides:aktualisieren` | Aktualisieren |

## Für Firmen: ein Firmenpaket

Ihr Corporate Design mit Logos, Schriften und Beispielfolien lässt sich intern als **Firmenpaket** verteilen (`*Firmenpaket*.zip` mit
`FIRMENPAKET.md` und Ordnern `meine-designs/<id>/`). Kolleginnen und Kollegen schreiben dann: „Installiere mir Slide Studio von
https://github.com/AlverichSven/slide-studio und richte danach das Firmenpaket aus meinen Downloads ein.“ Alles Vertrauliche bleibt
in Ihrer Firma, das Werkzeug kommt von hier. Aufbau: siehe `plugins/slides/scripts/firmenpaket.sh`.

## Von Hand installieren

Plugin (Terminal): `claude plugin marketplace add AlverichSven/slide-studio`, dann `claude plugin install slides@slide-studio`,
Claude Code neu starten und `/slides:einrichten` eingeben.
Ordner: [Slide-Studio.zip](https://github.com/AlverichSven/slide-studio/releases/latest/download/Slide-Studio.zip) herunterladen, nach
„Dokumente“ entpacken und den Ordner **Slide Studio** in Claude Code öffnen. Mehr in [INSTALLATION.md](INSTALLATION.md).

## Hinweise

- Marken-Designs beschreiben die öffentlich sichtbare Gestaltung bekannter Websites und dienen **nur als Inspiration**. Logos,
  Markenzeichen und lizenzierte Schriften sind nicht enthalten (siehe [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)).
- Folien laden Schriften von Google Fonts; ohne Internet erscheinen Ersatzschriften.
- Was neu ist: [RELEASES.md](RELEASES.md).
