#!/usr/bin/env python3
"""Baut aus dem internen Stand die öffentliche Fassung für GitHub (AlverichSven/slide-studio).

    python3 tools/build-public.py            → dist/public/  (Inhalt des GitHub-Repos)
    python3 tools/build-public.py --zip      → zusätzlich dist/public-zip/Slide-Studio.zip (Release-Asset)

Ablauf
  1. Alle versionierten und neuen (nicht ignorierten) Dateien kopieren, ohne AUSSCHLUSS (Kundendesigns, Logos,
     lizenzierte Schriften, SharePoint-Release, Confluence-Material).
  2. edition/public/ darüberlegen (README, Installationsanleitung, Hilfeseiten, quelle.conf …).
  3. Umformen: Logo-Blöcke (BEGIN:LOGO-… END:LOGO-…) → neutraler Schriftzug, msg nicht mehr Standard-Design,
     Vorgaben-Vorlage ohne Standard-Design, Blöcke <!-- INTERN:BEGIN --> … <!-- INTERN:END --> entfernen.
  4. Katalog neu bauen, Vorschaubilder einbetten.
  5. Prüfen: Keine internen Begriffe (VERBOTEN) und keine Logo-/Schriftdateien. Bei Funden Abbruch mit Liste.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "dist" / "public"
OVERLAY = ROOT / "edition" / "public"

AUSSCHLUSS = [
    r"^dist/", r"^edition/", r"^tools/release\.sh$", r"^tools/build-firmenpaket\.py$", r"^tools/build-plugin\.py$", r"^releases\.json$", r"^RELEASES\.md$",
    r"^assets/screenshot-",                                  # zeigen das msg-Logo
    r"^plugins/slides/designs/kunden/",
    r"^plugins/slides/examples/showcase-uniqa\.html$", r"^plugins/slides/examples/vorschau/showcase-uniqa\.jpg$",
    r"^plugins/slides/designs/msg/nexinsure/(assets/|logos\.html$|BRAND-EXTRACT\.md$)",
    r"^plugins/slides/designs/msg/m3/fonts/",
    r"(^|/)\.DS_Store$",
]

# Begriffe, die in der öffentlichen Fassung nicht vorkommen dürfen (Groß-/Kleinschreibung egal)
VERBOTEN = [
    r"sharepoint", r"ssh://git@bitbucket", r"bitbucket\.nexinsure", r"nexinsure\.org", r"msggroup", r"msg\.group", r"msg-systems", r"40_Mac",
    r"prj-Tribe", r"pcbest", r"pddp2", r"frieds4", r"uniqa", r"\bR\+V\b", r"kunden/ruv", r"\bgenerali\b", r"signal iduna",
    r"wüstenrot", r"\bW&W\b", r"concordia", r"gothaer", r"confluence\.[a-z]", r"jira\.[a-z]",   # Hostnamen, nicht „… Jira.“ am Satzende
    r"msg\.Insurance-Suite-Brandbook", r"Tribe PM",
]
# Dateien, in denen ein Treffer erlaubt ist (Begründung im Kommentar)
# Interne Namen, die nur im Firmenpaket vorkommen (Befehl, Schlüsselvariable). Nur als SHA-256 der kleingeschriebenen
# Wörter, damit die Namen selbst nicht in der öffentlichen Fassung stehen. Geprüft werden ganze Wörter und Präfixe bis „_“.
VERBOTEN_HASH = {
    "53f840d69a9aca6589a07e9c6d289a0b215c62eb44b63c4d7edb1204787db0db",
    "f11d3232981f01460e4d7f3e7448a6e8ad63ec063e6414fb22734150580baf39",
}
VERBOTEN_ERLAUBT = {
    "tools/build-public.py",                                 # enthält die Liste selbst
    "plugins/slides/examples/beispiel-deck-workshop.html",   # Quellenangabe msg.group (öffentliche Website), Freigabe Sven 2026-11-21
}

LOGO_TEXT = "Slide&nbsp;Studio"


def git_dateien():
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard", "-z"],
                         check=True, capture_output=True).stdout.decode()
    return [p for p in out.split("\0") if p]


def kopieren():
    if ZIEL.exists():
        shutil.rmtree(ZIEL)
    n = 0
    for rel in git_dateien():
        if any(re.search(m, rel) for m in AUSSCHLUSS):
            continue
        quelle = ROOT / rel
        if not quelle.is_file():
            continue                                         # gelöscht, aber noch nicht committet
        ziel = ZIEL / rel
        ziel.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(quelle, ziel)
        n += 1
    for quelle in OVERLAY.rglob("*"):
        if quelle.is_file() and quelle.name != ".DS_Store":
            ziel = ZIEL / quelle.relative_to(OVERLAY)
            ziel.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(quelle, ziel)
    return n


def logo_ersatz(m):
    art = m.group(1)                                         # z. B. NEXINSURE-NEGATIV
    farbe = "#FFFFFF" if art.endswith("NEGATIV") else "#1A1A1A"
    klasse = re.search(r'class="([^"]*)"', m.group(0))
    klasse = klasse.group(1) if klasse else "logo"
    return (f'<!-- BEGIN:LOGO-ABSENDER (Platzhalter: hier gehört das Absender-Logo aus den Vorgaben hin) -->'
            f'<span class="{klasse} logo--platzhalter" role="img" aria-label="Absender-Logo" '
            f'style="display:inline-flex;align-items:center;font:700 1em/1 system-ui,sans-serif;letter-spacing:.02em;'
            f'color:{farbe};white-space:nowrap;width:auto;height:auto">{LOGO_TEXT}</span>'
            f'<!-- END:LOGO-ABSENDER -->')


def logo_css_ersatz(m):
    """Logo als CSS-Variable (:root{--logo-neg:url(data:…)}) → Wortmarke „Slide Studio“ als SVG-Data-URI."""
    from urllib.parse import quote
    art = m.group(1)
    farbe = "#FFFFFF" if art.endswith("NEGATIV") else "#1A1A1A"
    var = re.search(r"--[a-z-]+", m.group(0)).group(0)
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 190 40'><text x='0' y='29' "
           f"font-family='system-ui,Segoe UI,Helvetica,Arial,sans-serif' font-weight='700' font-size='28' fill='{farbe}'>Slide Studio</text></svg>")
    return f'/* BEGIN:LOGO-ABSENDER (Platzhalter) */ :root{{{var}:url("data:image/svg+xml,{quote(svg)}")}} /* END:LOGO-ABSENDER */'


def keyvisual_ersatz(m):
    """msg-Key-Visual (Divided Circle) → neutrale, klar andere Form: gestrichelter Ring mit Akzentpunkt."""
    return (f'<!-- BEGIN:KEYVISUAL-NEUTRAL (Platzhalter, frei verwendbar) -->'
            f'<svg class="{m.group(2)}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 137.3 137.4" aria-hidden="true">'
            f'<circle cx="68.65" cy="68.7" r="60" fill="none" stroke="#C7C7C7" stroke-width="6" stroke-dasharray="6 10"/>'
            f'<circle cx="68.65" cy="68.7" r="34" fill="var(--accent, #6E56CF)"/></svg>'
            f'<!-- END:KEYVISUAL-NEUTRAL -->')


def ersetzen(datei, alt, neu, pflicht=True):
    p = ZIEL / datei
    s = p.read_text(encoding="utf-8")
    if alt not in s:
        if pflicht:
            raise SystemExit(f"Abbruch: Text in {datei} nicht gefunden (Kit geändert?): {alt[:80]!r}")
        return
    p.write_text(s.replace(alt, neu), encoding="utf-8")


def umformen():
    # Logos in allen HTML-Dateien
    zaehler = 0
    for p in ZIEL.rglob("*.html"):
        s = p.read_text(encoding="utf-8")
        neu, n = re.subn(r"<!-- BEGIN:LOGO-([A-Z-]+?)(?: \([^)]*\))? -->.*?<!-- END:LOGO-\1 -->", logo_ersatz, s, flags=re.S)
        neu, n2 = re.subn(r"/\* BEGIN:LOGO-([A-Z-]+?) \*/.*?/\* END:LOGO-\1 \*/", logo_css_ersatz, neu, flags=re.S)
        zaehler += n2
        neu = re.sub(r"<!-- INTERN:BEGIN -->.*?<!-- INTERN:END -->\n?", "", neu, flags=re.S)
        neu = re.sub(r"<!-- BEGIN:KEYVISUAL-[A-Z-]+(?: \([^)]*\))? -->(<svg[^>]*class=\"([^\"]*)\"[^>]*>).*?<!-- END:KEYVISUAL-[A-Z-]+ -->",
                     keyvisual_ersatz, neu, flags=re.S)
        if neu != s:
            p.write_text(neu, encoding="utf-8")
            zaehler += n
    for p in ZIEL.rglob("*.md"):
        s = p.read_text(encoding="utf-8")
        neu = re.sub(r"<!-- INTERN:BEGIN -->.*?<!-- INTERN:END -->\n?", "", s, flags=re.S)
        if neu != s:
            p.write_text(neu, encoding="utf-8")

    # Beispiele und Vorlagen im Hausdesign „Slide Studio Noir“ statt im msg-CI; dazu ein eigenes Showcase
    sys.path.insert(0, str(ROOT / "tools"))
    import noir_umfaerben
    ex = ZIEL / "plugins/slides/examples"
    ziele = sorted(ex.glob("beispiel-*.html")) + [ZIEL / "plugins/slides/templates/deck.html", ZIEL / "plugins/slides/templates/folie-16x9.html"]
    for p in ziele:
        p.write_text(noir_umfaerben.verarbeiten(p.read_text(encoding="utf-8")), encoding="utf-8")
    sc = noir_umfaerben.verarbeiten((ex / "showcase-nexinsure.html").read_text(encoding="utf-8"))
    sc = sc.replace("Showcase nexinsure Premium Dark", "Showcase Slide Studio Noir")
    (ex / "showcase-noir.html").write_text(sc, encoding="utf-8")

    # msg ist eine Bibliotheks-Marke wie alle anderen, nicht mehr Standard
    ersetzen("plugins/slides/designs/msg/nexinsure/DESIGN.md", "standard: true", "standard: false")
    hinweis = ("\n\n> **Öffentliche Fassung:** Logos, Key Visual und lizenzierte Schriften der msg sind hier nicht enthalten. "
               "Wie bei allen Marken-Designs gilt das Profil als Inspiration (Farben, Schriftcharakter, Raster). "
               "Verweise auf `logos.html` oder `assets/` gelten nur für die interne Fassung; der Absender kommt aus den Vorgaben "
               "des Nutzers (`regeln.md` §4).\n")
    for d in ["plugins/slides/designs/msg/nexinsure/DESIGN.md", "plugins/slides/designs/msg/m3/DESIGN.md"]:
        p = ZIEL / d
        s = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n.*?\n---\n", s, re.S)
        p.write_text(s[:m.end()] + hinweis + s[m.end():] if m else hinweis + s, encoding="utf-8")

    # m3: lizenzierte Hausschrift Carnac ist nicht enthalten, also auch nicht einbinden
    css = ZIEL / "plugins/slides/designs/msg/m3/colors_and_type.css"
    s = css.read_text(encoding="utf-8")
    s2 = re.sub(r"@font-face\s*\{[^}]*Carnac[^}]*\}\s*", "", s)
    if s2 == s:
        raise SystemExit("Abbruch: Carnac-@font-face in m3/colors_and_type.css nicht gefunden.")
    css.write_text("/* Öffentliche Fassung: Hausschrift Carnac nicht enthalten, Ersatz siehe DESIGN.md / design-uebersetzung.md */\n" + s2, encoding="utf-8")

    # Eingebettete Schriften (Carnac im m3-Showcase) entfernen, freie Ersatzschrift Outfit von Google Fonts laden
    for p in ZIEL.rglob("*.html"):
        s = p.read_text(encoding="utf-8")
        s2 = re.sub(r"@font-face\s*\{[^}]*data:font[^}]*\}\s*", "", s)
        if s2 != s:
            s2 = s2.replace("'Carnac',", "")
            if "fonts.googleapis.com/css2?family=Outfit" not in s2:
                s2 = s2.replace("</head>", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;700;900&display=swap">\n</head>', 1)
            p.write_text(s2, encoding="utf-8")

    # Vorgaben-Vorlage: kein Standard-Design, kein msg-Absender
    ersetzen("plugins/slides/workspace/CLAUDE.md",
             "- **Standard-Design:** nexinsure Premium Dark (`designs/msg/nexinsure`)",
             "- **Standard-Design:** noch nicht festgelegt <!-- Claude fragt beim Einrichten: Firmenwebseite oder Design aus der Bibliothek -->")
    ersetzen("plugins/slides/workspace/CLAUDE.md",
             "- **Absender-Logo:** msg nexinsure (offiziell, aus `designs/msg/nexinsure/logos.html`; Alternative: nur msg)",
             "- **Absender-Logo:** keins <!-- Logo-Datei aus meine-designs/<id>/assets/, wird beim Einrichten aus der Firmenwebseite übernommen -->")
    ersetzen("plugins/slides/workspace/CLAUDE.md", "- **Sprache:** Deutsch <!--", "- **Sprache:** wie der Nutzer schreibt <!--")
    ersetzen("plugins/slides/workspace/meine-designs/LIESMICH.md",
             "schicken Sie es an Sven Friederichs (Maintainer) zur Aufnahme ins Repository.",
             "schlagen Sie es als Issue auf https://github.com/AlverichSven/slide-studio/issues vor.")

    # Plugin- und Marktplatz-Beschreibung
    pj = ZIEL / "plugins/slides/.claude-plugin/plugin.json"
    d = json.loads(pj.read_text(encoding="utf-8"))
    d["description"] = ("Slide Studio (private project by Sven Friederichs, not an official msg product): self-contained HTML slides (16:9), "
                        "decks and one-pagers from PowerPoint, Excel or any input, in your corporate design or ~150 brand-inspired designs. "
                        "Presenter mode, morph transitions, charts, scrollytelling, edit and workshop mode.")
    d["homepage"] = d["repository"] = "https://github.com/AlverichSven/slide-studio"
    d["keywords"] = sorted(set(d.get("keywords", []) + ["presentation", "powerpoint", "corporate-design"]))
    pj.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    mj = ZIEL / ".claude-plugin/marketplace.json"
    d = json.loads(mj.read_text(encoding="utf-8"))
    d["metadata"]["description"] = "Slide Studio: HTML slides, decks and one-pagers with Claude Code, in your corporate design."
    d["plugins"][0]["description"] = ("PowerPoint → HTML and new HTML presentations from any input, in your own corporate design "
                                      "(e.g. taken from your website) or one of ~150 brand-inspired designs.")
    mj.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return zaehler


def vorschauen_erneuern():
    """Die Vorschaubilder zeigen sonst noch die msg-Logos. Braucht Google Chrome und Pillow; ohne beides bleibt es beim Alten."""
    chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if not chrome.exists():
        print("WARNUNG: Chrome fehlt, Vorschaubilder nicht erneuert (zeigen evtl. alte Logos).")
        return False
    server = subprocess.Popen([sys.executable, "-m", "http.server", "7657", "--directory", str(ZIEL)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        import time
        time.sleep(1)
        env = {**__import__("os").environ, "URL": "http://localhost:7657/plugins/slides/examples"}
        subprocess.run(["bash", str(ZIEL / "tools/vorschau_erzeugen.sh")], check=True, env=env, stdout=subprocess.DEVNULL)
    finally:
        server.terminate()
    return True


def nachbauen():
    if "--ohne-vorschau" not in sys.argv:
        vorschauen_erneuern()
    subprocess.run([sys.executable, "-I", str(ZIEL / "tools/build-katalog.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, "-I", str(ZIEL / "tools/vorschau_einbetten.py")], check=True, stdout=subprocess.DEVNULL)


def pruefen():
    funde = []
    muster = re.compile("|".join(VERBOTEN), re.I)
    for p in sorted(ZIEL.rglob("*")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(ZIEL))
        if rel in VERBOTEN_ERLAUBT:
            continue
        if p.suffix.lower() == ".html" and "data:font" in p.read_text(encoding="utf-8", errors="replace"):
            funde.append(f"{rel}: eingebettete Schrift (data:font)")
        if p.suffix.lower() in {".otf", ".ttf", ".woff", ".woff2"}:
            funde.append(f"{rel}: Schriftdatei")
            continue
        if p.suffix.lower() not in {".md", ".html", ".js", ".json", ".css", ".sh", ".py", ".awk", ".conf", ".txt", ".svg", ".xml"}:
            continue
        s = p.read_text(encoding="utf-8", errors="replace")
        s = re.sub(r"base64,[A-Za-z0-9+/=]+", "base64,", s)
        for m in re.finditer(r"[A-Za-z][A-Za-z0-9_-]{3,}", s):
            wort = m.group(0).lower()
            teile = {wort} | ({wort[:wort.index("_") + 1]} if "_" in wort else set())
            if any(hashlib.sha256(t.encode()).hexdigest() in VERBOTEN_HASH for t in teile):
                z = s.count("\n", 0, m.start()) + 1
                funde.append(f"{rel}:{z}: interner Name (Firmenpaket)")
        for m in muster.finditer(s):
            z = s.count("\n", 0, m.start()) + 1
            ctx = s[max(0, m.start() - 50):m.end() + 50].replace("\n", " ")
            funde.append(f"{rel}:{z}: …{ctx}…")
    alle = "".join(p.read_text(encoding="utf-8", errors="replace") for p in ZIEL.rglob("*.html"))
    if re.search(r"BEGIN:LOGO-(NEXINSURE|MSG|M3)", alle):
        funde.append("msg-Logo-Block (HTML oder CSS) nicht ersetzt")
    if "BEGIN:KEYVISUAL-DIVIDED" in alle:
        funde.append("msg-Key-Visual (Divided Circle) gefunden")
    if "logo--nexinsure\" alt=\"msg" in "".join(p.read_text(encoding="utf-8", errors="replace") for p in ZIEL.rglob("*.html")):
        funde.append("msg-Logo als Bild gefunden")
    return funde


def main():
    n = kopieren()
    logos = umformen()
    nachbauen()
    funde = pruefen()
    print(f"Öffentliche Fassung: {ZIEL}  ({n} Dateien aus dem Repo, {logos} Logo-Blöcke ersetzt)")
    if not (ZIEL / "LICENSE").exists():
        print("WARNUNG: Keine LICENSE-Datei (edition/public/LICENSE anlegen).")
    if funde:
        print(f"\nPRÜFUNG FEHLGESCHLAGEN, {len(funde)} Fund(e):")
        print("\n".join(funde[:200]))
        sys.exit(2)
    print("PRÜFUNG OK: keine internen Begriffe, keine Logo- oder Schriftdateien.")
    if "--zip" in sys.argv:
        subprocess.run(["bash", str(ZIEL / "tools/build-zip.sh")], check=True)
        out = ROOT / "dist" / "public-zip"
        out.mkdir(parents=True, exist_ok=True)
        zips = sorted((ZIEL / "dist").glob("Slide-Studio_*.zip"))
        shutil.copy2(zips[-1], out / "Slide-Studio.zip")
        shutil.rmtree(ZIEL / "dist")
        print(f"ZIP: {out / 'Slide-Studio.zip'}")


if __name__ == "__main__":
    main()
