#!/usr/bin/env python3
"""Bettet die Vorschaubilder (plugins/slides/examples/vorschau/*.jpg) als data:-URIs in START-HIER.html (und START-HERE.html, falls vorhanden) ein.

    python3 tools/vorschau_einbetten.py

Damit zeigt die Startseite ihre Bilder auch dann, wenn sie ohne Begleitdateien geöffnet wird
(z. B. direkt aus der ZIP heraus). Wird von tools/build-zip.sh automatisch aufgerufen.
Neue Vorschauen erzeugen: tools/vorschau_erzeugen.sh (braucht Google Chrome).
"""
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEITE = ROOT / "START-HIER.html"
ORDNER = ROOT / "plugins" / "slides" / "examples" / "vorschau"

daten = {p.stem: "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode() for p in sorted(ORDNER.glob("*.jpg"))}
for seite in [SEITE] + [p for p in [ROOT / "START-HERE.html"] if p.exists()]:
    html = seite.read_text(encoding="utf-8")
    neu, n = re.subn(r"/\*VORSCHAU-BEGIN\*/.*?/\*VORSCHAU-END\*/",
                     lambda m: "/*VORSCHAU-BEGIN*/" + json.dumps(daten, separators=(",", ":")) + "/*VORSCHAU-END*/", html, flags=re.S)
    if not n:
        raise SystemExit(f"Abbruch: Marker /*VORSCHAU-BEGIN*/ … /*VORSCHAU-END*/ in {seite.name} nicht gefunden.")
    seite.write_text(neu, encoding="utf-8")
    print(f"OK: {len(daten)} Vorschaubilder in {seite.name} eingebettet ({seite.stat().st_size // 1024} KB).")
