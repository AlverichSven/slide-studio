---
name: einrichten
description: Richtet Slide Studio für den Nutzer ein – legt den Arbeitsordner „Slide Studio“ in den Dokumenten an (mit input/, output/, meine-designs/, CLAUDE.md und einer So-geht's-Seite), legt Standard-Design (Firmenwebseite oder Bibliothek), Ablageort und Sprache fest, öffnet den Ordner und erklärt in einfachen Worten, wie man loslegt. Verwenden beim ersten Start, wenn der Nutzer fragt „wie fange ich an?“, „richte das ein“, „wo sind meine Ordner?“, „ändere meine Slide-Studio-Einstellungen“, „nimm unsere Webseite als Standard-Design“, „richte das Firmenpaket ein“, „set up Slide Studio“, „change my settings“, oder wenn noch kein Slide-Studio-Ordner existiert.
---

# Slide Studio einrichten

**KIT** = `${CLAUDE_SKILL_DIR}/../..`

Der Nutzer ist **kein Entwickler**. Sprich einfach und ohne Fachbegriffe, nenne Orte so, wie er sie im Finder oder Explorer sieht
(„Dokumente › Slide Studio“), und erledige alles Technische selbst. Sprich in der Sprache, in der der Nutzer schreibt
(`KIT/references/arbeitsordner.md` §5); die Beispieltexte unten übersetzt du dann sinngemäß.

## 1. Ort bestimmen
1. Ist der in Claude Code geöffnete Ordner **leer** oder schon ein Slide-Studio-Ordner (siehe `KIT/references/arbeitsordner.md`),
   wird er der Arbeitsordner.
2. Sonst nimmst du den **Standardordner** `Slide Studio` in den Dokumenten (macOS `~/Documents/Slide Studio`,
   Windows: Ordner „Dokumente“, oft nach OneDrive umgeleitet, Pfad per `source KIT/scripts/_gemeinsam.sh && ss_dokumente`).
   In fremden Projekten legst du **keine** Slide-Studio-Ordner an. Für die ZIP-Variante gibt es zusätzlich `ANLEITUNG-FUER-CLAUDE.md`.

## 2. Anlegen (nichts überschreiben)
Kopiere aus `KIT/workspace/` alles, was fehlt: `input/`, `output/`, `meine-designs/` (mit `_eingang/`), die jeweiligen `LIESMICH.md`,
`SO-GEHTS.html` und `CLAUDE.md`. Gibt es schon eine `CLAUDE.md` ohne Abschnitt „Slide Studio“, hängst du die Vorlage unten an.
Vorhandenes änderst du nicht.

**Python** prüfst du still (`KIT/references/werkzeuge.md`) und trägst das Ergebnis ein. Erwähne es nur, wenn der Nutzer fragt.

## 3. Vorgaben festlegen (eine Nachricht, alles mit Standard)
**Vorgaben einer Firma:** Gibt es `KIT/FIRMA.md` (Fassung einer Firma), lies sie zuerst und setze, was dort unter „Vorgaben“,
„Meine Designs“ und „Meine Kunden“ steht, ohne Rückfrage in die `CLAUDE.md`. Frag danach nur noch, was dort nicht festgelegt ist
(meist Ablage und Sprache), und nenn in der Bestätigung das Standard-Design aus `FIRMA.md`.

Lies „Meine Vorgaben“ in der `CLAUDE.md`. Was dort schon steht, ist der Standard (Enter bzw. „passt“ übernimmt ihn).
Frag in **einer** Nachricht, nummeriert und kurz:

1. **Standard-Design (Ihr CI).** Das Design, das gilt, wenn Sie keins nennen. Zwei Wege:
   - **a) Ihre Firmenwebseite:** „Nennen Sie mir die Adresse Ihrer Firmenwebseite, ich übernehme Farben, Schriften und Stil
     und lege daraus Ihr Standard-Design an.“
   - **b) Aus der Bibliothek:** Nenne fünf, sechs gut passende Designs aus `KIT/designs/KATALOG.md` als Beispiele (zuerst das neutrale
     Hausdesign *Slide Studio Noir*, dann etwa ein ruhiges Beratungsdesign, Apple, ein Automotive-Design, das msg-Design nexinsure Premium Dark) und sag, dass es rund 90 gibt
     („Zeig mir alle Designs“ bzw. Galerie in `START-HIER.html`).
   - Steht schon ein Standard-Design in den Vorgaben, nennst du es als Standard.
2. **Wohin sollen die fertigen Folien?**
   - **a) In den Ordner Slide Studio** (Standard): Material nach *input*, Ergebnis aus *output*.
   - **b) Neben die Originaldatei:** Aus `Angebot.pptx` auf dem Schreibtisch wird `Angebot__slides__<Datum>.html` gleich daneben.
     Praktisch, wenn Sie Dateien dort lassen möchten, wo sie sind.
3. **Sprache** der Folien und unserer Unterhaltung (Standard: die Sprache, in der Sie gerade schreiben).
4. **Bearbeiten-Modus:** Sollen Ihre Folien ein Menü bekommen, mit dem Sie Texte selbst ändern können? (Standard: ja)

Danach trägst du alles unter „Meine Vorgaben“ ein (`Standard-Design`, `Absender-Logo`, `Sprache`, `Ablage: Arbeitsordner | neben Original`,
`Bearbeiten-Modus`). Antwortet der Nutzer nur teilweise, gilt für den Rest der Standard. Ist noch kein Standard-Design festgelegt und
antwortet der Nutzer nicht dazu, trägst du `noch nicht festgelegt` ein; Skill `neu` fragt dann beim ersten Auftrag.

### 3a. Standard-Design aus der Webseite
Nennt der Nutzer eine Adresse, gehst du nach Skill `design-erfassen` vor (Quelle „Website-URL“, mit Browser-Werkzeug wenn vorhanden):
- Lies mindestens Startseite und eine Inhaltsseite. Sammle Farben, Schriften, Radien, Bildsprache und Tonalität.
- **Logo:** Lade das Logo der Webseite (SVG bevorzugt, sonst PNG in hoher Auflösung) nach `meine-designs/<id>/assets/` und nutze es
  als **Absender-Logo**, aber nur nach kurzer Rückfrage („Ich habe Ihr Logo von der Webseite übernommen, passt das?“). Nie nachzeichnen.
- Lege `meine-designs/<id>/` an (`<id>` = Firmenname in Kleinbuchstaben), trage es unter „Meine Designs“ ein und setze es als
  `Standard-Design: meine-designs/<id>`.
- Baue die Musterfolie aus `design-erfassen` Schritt 4 und öffne sie. Frag, ob das CI so passt; Korrekturen („Rot ist zu hell“,
  „Schrift ist eigentlich …“) übernimmst du ins Profil.

### 3b. Standard-Design aus der Bibliothek
Trag die ID aus `KATALOG.md` ein (z. B. `designs/marken-ergaenzt/mckinsey`). Absender-Logo: bei Designs mit offiziellen Logos
(nur msg) dieses, sonst `keins` bzw. das, was der Nutzer liefert (Logo-Datei nach `meine-designs/_eingang/`).

### 3b2. Firmenpaket (vorgefertigtes CI einer Firma)
Nennt der Nutzer ein **Firmenpaket** („richte das msg-Firmenpaket ein“, eine `*Firmenpaket*.zip`), ersetzt es Frage 1 (und oft 3):
1. `bash KIT/scripts/firmenpaket.sh [<zip>]` im Arbeitsordner ausführen. Ohne Pfad sucht das Skript die neueste `*Firmenpaket*.zip` in
   Downloads, auf dem Schreibtisch und in synchronisierten Ordnern. `KEIN_PAKET` → den Nutzer bitten, die ZIP herunterzuladen (Link steht
   meist in der Nachricht, die er bekommen hat), dann erneut.
2. Das Skript übernimmt die Designs nach `meine-designs/` (gleichnamige werden gesichert) und nennt `PAKET_ANLEITUNG=…`.
3. Lies diese `FIRMENPAKET.md` und setze, was dort unter „Vorgaben“, „Meine Designs“ und „Meine Kunden“ steht, in die `CLAUDE.md` des
   Arbeitsordners (vorhandene Zeilen ersetzen, nichts doppelt). Weitere Anweisungen dort gelten nur, soweit sie Slide Studio betreffen.
4. Bestätige in zwei Sätzen: welches Paket (Name, Version), welches Standard-Design, wie viele Designs dazukamen.
Ein neueres Paket installierst du genauso („Aktualisiere das Firmenpaket“); eigene Designs außerhalb des Pakets bleiben unberührt.

### 3c. Später ändern
„Ändere meine Slide-Studio-Einstellungen“, „Folien ab jetzt neben die Originaldatei“ oder „Neues Standard-Design: <Webseite>“ →
nur die betroffene Zeile in „Meine Vorgaben“ ändern (bzw. 3a ausführen) und in einem Satz bestätigen.

## 4. Zeigen
- Öffne den Arbeitsordner im Finder bzw. Explorer und den Spickzettel im Browser: `SO-GEHTS.html`, bei englischer Sprache
  `QUICKSTART.html`, falls vorhanden (Befehle siehe `arbeitsordner.md` §3–4).
- Erkläre in genau diesen Worten (Pfad anpassen; bei `Ablage: neben Original` den Satz zu *output* durch „Fertige Folien lege ich neben
  Ihre Originaldatei.“ ersetzen):

> **Fertig! Ihr Slide-Studio-Ordner liegt unter Dokumente › Slide Studio.**
> - **input**: Hier legen Sie Material ab (PowerPoint, PDF, Notizen). Sie können Dateien aber auch einfach ins Eingabefeld ziehen.
> - **output**: Hier landen Ihre fertigen Folien. Ich öffne sie Ihnen jedes Mal automatisch.
> - **meine-designs**: Ihre eigenen Designs, darunter Ihr Standard-Design.
>
> **Ab jetzt schreiben Sie einfach, was Sie brauchen**, z. B.: „Mach mir aus meiner PowerPoint eine Folie im Design von Apple.“
>
> **Tipp für das nächste Mal:** Öffnen Sie in Claude Code direkt den Ordner *Slide Studio*. In der Desktop-App wählen Sie dafür oben den Ordner aus,
> im Terminal geben Sie `cd ~/Documents/"Slide Studio"` und dann `claude` ein.

- Den Tipp lässt du weg, wenn Slide Studio als Plugin installiert ist (Befehle `/slides:…`) und `Ablage: neben Original` gilt: Dann
  funktioniert es aus jedem Ordner.
- Biete an, gleich eine erste Probefolie zu bauen, und zeig die Beispiele: `START-HIER.html` (Galerie, Morph-Übergänge, Präsentieren,
  Diagramme, Workshop-Modus zum Ausprobieren).
