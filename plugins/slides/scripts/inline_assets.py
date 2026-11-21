#!/usr/bin/env python3
"""Bettet lokale Bilder, Schriften und Stylesheets als data:-URI in eine HTML-Datei ein.

Damit läuft die Folie per Doppelklick überall, auch ohne die Asset-Ordner.

    python3 inline_assets.py <eingabe.html> [<ausgabe.html>]

Ohne Ausgabepfad entsteht <eingabe>__inline.html daneben (nichts wird überschrieben).
Ersetzt werden relative Verweise in src="…", href="…" (nur Stylesheets und Icons) und url(…).
http(s)-, data:- und #-Verweise bleiben unverändert. Nur Standardbibliothek.
"""
import base64
import mimetypes
import re
import sys
from pathlib import Path

EXTRA_TYPES = {
    ".otf": "font/otf", ".ttf": "font/ttf", ".woff": "font/woff", ".woff2": "font/woff2",
    ".svg": "image/svg+xml", ".webp": "image/webp", ".avif": "image/avif",
}


def mime_of(path: Path) -> str:
    return EXTRA_TYPES.get(path.suffix.lower()) or mimetypes.guess_type(path.name)[0] or "application/octet-stream"


def is_local(ref: str) -> bool:
    return not re.match(r"^(?:[a-z]+:|//|#)", ref.strip(), re.I)


def data_uri(path: Path) -> str:
    return f"data:{mime_of(path)};base64,{base64.b64encode(path.read_bytes()).decode()}"


def inline_css_urls(css: str, base: Path, stats: dict) -> str:
    def repl(m):
        ref = m.group(2)
        if not is_local(ref):
            return m.group(0)
        p = (base / ref.split("?")[0].split("#")[0]).resolve()
        if not p.is_file():
            stats["fehlend"].append(ref)
            return m.group(0)
        stats["eingebettet"] += 1
        return f"url('{data_uri(p)}')"
    return re.sub(r"url\(\s*(['\"]?)([^'\")]+)\1\s*\)", repl, css)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    src = Path(sys.argv[1]).resolve()
    dst = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else src.with_name(src.stem + "__inline.html")
    if dst.exists():
        print(f"Abbruch: {dst} existiert bereits. Nichts wird überschrieben.")
        return 1
    base = src.parent
    html = src.read_text(encoding="utf-8")
    stats = {"eingebettet": 0, "fehlend": []}

    # <link rel="stylesheet" href="lokal.css"> → <style>…</style> (inkl. url()-Verweise relativ zur CSS-Datei)
    def link_repl(m):
        tag = m.group(0)
        href = re.search(r'href\s*=\s*["\']([^"\']+)["\']', tag)
        if not href or not is_local(href.group(1)) or "stylesheet" not in tag:
            return tag
        p = (base / href.group(1)).resolve()
        if not p.is_file():
            stats["fehlend"].append(href.group(1))
            return tag
        stats["eingebettet"] += 1
        return "<style>\n" + inline_css_urls(p.read_text(encoding="utf-8"), p.parent, stats) + "\n</style>"
    html = re.sub(r"<link\b[^>]*>", link_repl, html, flags=re.I)

    # src="…" und Icons
    def attr_repl(m):
        attr, q, ref = m.group(1), m.group(2), m.group(3)
        if not is_local(ref):
            return m.group(0)
        p = (base / ref.split("?")[0].split("#")[0]).resolve()
        if not p.is_file():
            stats["fehlend"].append(ref)
            return m.group(0)
        stats["eingebettet"] += 1
        return f"{attr}={q}{data_uri(p)}{q}"
    html = re.sub(r"\b(src|xlink:href)\s*=\s*([\"'])([^\"']+)\2", attr_repl, html, flags=re.I)

    html = inline_css_urls(html, base, stats)

    dst.write_text(html, encoding="utf-8")
    kb = dst.stat().st_size / 1024
    print(f"Fertig: {dst} ({kb:.0f} KB), {stats['eingebettet']} Verweise eingebettet.")
    for ref in sorted(set(stats["fehlend"])):
        print(f"  Warnung: nicht gefunden: {ref}")
    if kb > 8000:
        print("  Hinweis: Datei ist sehr groß, prüfen Sie, ob alle Schriftschnitte nötig sind.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
