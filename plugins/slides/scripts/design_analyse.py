#!/usr/bin/env python3
"""Liest Gestaltungs-Fakten aus vorhandenen HTML-/CSS-Dateien und PowerPoints (für Skill design-erfassen).

    python3 design_analyse.py <datei-oder-ordner> [...]

Gibt eine Markdown-Übersicht aus: CSS-Variablen (:root), häufigste Farben, Schriftfamilien,
Google-Fonts-Links, Radien, Schatten. Bei .pptx/.potx die Theme-Farben und -Schriften.
Ändert keine Dateien. Nur Standardbibliothek.
"""
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RGBA = re.compile(r"rgba?\(\s*\d+\s*,\s*\d+\s*,\s*\d+(?:\s*,\s*[\d.]+)?\s*\)")


def norm(h: str) -> str:
    h = h.lower()
    return "#" + "".join(c * 2 for c in h[1:]) if len(h) == 4 else h


def css_aus_html(text: str) -> str:
    teile = re.findall(r"<style[^>]*>(.*?)</style>", text, re.S | re.I)
    teile += re.findall(r'style="([^"]*)"', text)
    return "\n".join(teile)


def analyse_css(name: str, text: str, css: str) -> list:
    out = [f"## {name}"]
    root = re.findall(r":root\s*\{(.*?)\}", css, re.S)
    vars_ = re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", "\n".join(root))
    if vars_:
        out.append("**CSS-Variablen (:root):** " + ", ".join(f"`{k}: {v.strip()[:40]}`" for k, v in vars_[:40]))
    farben = Counter(norm(h) for h in HEX.findall(css))
    if farben:
        out.append("**Häufigste Farben:** " + ", ".join(f"`{c}` ×{n}" for c, n in farben.most_common(14)))
    rgba = Counter(re.sub(r"\s+", "", c) for c in RGBA.findall(css))
    if rgba:
        out.append("**Transparente Farben:** " + ", ".join(f"`{c}` ×{n}" for c, n in rgba.most_common(6)))
    fonts = Counter(f.strip().strip("'\"") for fam in re.findall(r"font-family\s*:\s*([^;}\"]+)", css) for f in fam.split(",")[:1])
    if fonts:
        out.append("**Schriftfamilien:** " + ", ".join(f"`{f}` ×{n}" for f, n in fonts.most_common(8)))
    gf = re.findall(r"https://fonts\.googleapis\.com/css2?\?[^\"'\s>]+", text)
    if gf:
        out.append("**Google Fonts:** " + " · ".join(sorted(set(gf))[:3]))
    radien = Counter(r.strip() for r in re.findall(r"border-radius\s*:\s*([^;}]+)", css))
    if radien:
        out.append("**Radien:** " + ", ".join(f"`{r}` ×{n}" for r, n in radien.most_common(6)))
    schatten = Counter(s.strip()[:60] for s in re.findall(r"box-shadow\s*:\s*([^;}]+)", css))
    if schatten:
        out.append("**Schatten:** " + ", ".join(f"`{s}`" for s, _ in schatten.most_common(3)))
    einheiten = Counter(re.findall(r"\d(cqw|vw|rem|em|px)\b", css))
    if einheiten:
        out.append("**Maßeinheiten:** " + ", ".join(f"{u} ×{n}" for u, n in einheiten.most_common()))
    titel = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    if titel:
        out.append(f"**Titel:** {titel.group(1).strip()[:100]}")
    bilder = len(re.findall(r"data:image/", text))
    if bilder:
        out.append(f"**Eingebettete Bilder:** {bilder} (mögliche Logos – nur übernehmen, wenn offiziell und freigegeben)")
    return out


def analyse_pptx(p: Path) -> list:
    out = [f"## {p.name} (PowerPoint)"]
    try:
        with zipfile.ZipFile(p) as z:
            theme = next((n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml", n)), None)
            if not theme:
                return out + ["Kein Theme gefunden."]
            x = z.read(theme).decode("utf-8", "replace")
            farben = re.findall(r"<a:(dk1|lt1|dk2|lt2|accent\d|hlink)>.*?(?:srgbClr val|lastClr)=\"([0-9A-Fa-f]{6})\"", x, re.S)
            out.append("**Theme-Farben:** " + ", ".join(f"{k} `#{v.upper()}`" for k, v in farben))
            fonts = re.findall(r"<a:(majorFont|minorFont)>\s*<a:latin typeface=\"([^\"]*)\"", x)
            out.append("**Theme-Schriften:** " + ", ".join(f"{'Überschrift' if k == 'majorFont' else 'Text'}: `{v}`" for k, v in fonts))
            media = [n for n in z.namelist() if n.startswith("ppt/media/")]
            out.append(f"**Medien:** {len(media)} Dateien (Logos im Master prüfen; Details mit pptx_extract.py)")
    except zipfile.BadZipFile:
        out.append("Keine gültige PowerPoint-Datei.")
    return out


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    dateien = []
    for a in sys.argv[1:]:
        p = Path(a)
        dateien += sorted(x for x in p.rglob("*") if x.is_file()) if p.is_dir() else [p]
    zeilen = ["# Design-Analyse", ""]
    for f in dateien:
        endung = f.suffix.lower()
        if endung in (".html", ".htm"):
            t = f.read_text(encoding="utf-8", errors="replace")
            zeilen += analyse_css(f.name, t, css_aus_html(t)) + [""]
        elif endung == ".css":
            t = f.read_text(encoding="utf-8", errors="replace")
            zeilen += analyse_css(f.name, t, t) + [""]
        elif endung in (".pptx", ".potx"):
            zeilen += analyse_pptx(f) + [""]
        elif endung in (".png", ".jpg", ".jpeg", ".webp", ".svg", ".pdf"):
            zeilen += [f"## {f.name}", "Bild/PDF: bitte ansehen (Farben, Schrift-Charakter, Layout, Logo-Regeln).", ""]
    print("\n".join(zeilen))
    return 0


if __name__ == "__main__":
    sys.exit(main())
