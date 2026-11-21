#!/usr/bin/env python3
"""Erzeugt plugins/slides/designs/KATALOG.md und katalog.json aus allen DESIGN.md-Dateien.

    python3 tools/build-katalog.py

Nach jeder Änderung an der Designbibliothek ausführen (auch nach sync-awesome-design-md.sh).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGNS = ROOT / "plugins" / "slides" / "designs"

KATEGORIEN = [
    ("slide-studio", "Slide Studio (Hausdesign)", "Neutrales Hausdesign von Slide Studio, für jedes Thema ohne Firmenbezug."),
    ("msg", "msg (Hausdesign und Gesellschaften)", "Standard für Pitches, Präsentationen und Onepager."),
    ("kunden", "Kunden", "Kundenfarben für „Für [KUNDE]“-Pills und Splitbalken oder als Basis-Look."),
    ("marken-ergaenzt", "Marken & Medien (ergänzt)", "Im Slide Studio ergänzte Profile, inspiriert von Marken und Medien."),
    ("marken", "Marken (Inspiration, awesome-design-md)", "Öffentlich sichtbare Website-Gestaltung bekannter Marken – nur als Inspiration (siehe regeln.md §4)."),
]


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    fm = {}
    if not m:
        return fm
    for line in m.group(1).splitlines():
        mm = re.match(r"^(name|description|standard):\s*(.+)$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"')
    return fm


NAMEN = {"theverge": "The Verge", "runwayml": "Runway ML", "bmw-m": "BMW M", "x.ai": "xAI", "mistral.ai": "Mistral AI",
         "together.ai": "Together AI", "opencode.ai": "OpenCode", "linear.app": "Linear", "1win": "1win", "mydealz": "mydealz",
         "playstation": "PlayStation", "elevenlabs": "ElevenLabs", "posthog": "PostHog", "hashicorp": "HashiCorp",
         "mongodb": "MongoDB", "clickhouse": "ClickHouse", "spacex": "SpaceX", "nerdwallet": "NerdWallet", "dell-1996": "Dell (1996)",
         "nintendo-2001": "Nintendo (2001)", "aljazeera": "Al Jazeera", "jobright": "Jobright", "voltagent": "VoltAgent"}


def erster_absatz(text: str) -> str:
    body = re.sub(r"^---\n.*?\n---", "", text, flags=re.S)
    for block in re.split(r"\n\s*\n", body):
        b = block.strip()
        if b and not b.startswith(("#", "|", "-", "*", "`", ">", "<")):
            return b
    return ""


def kurz(s: str, n: int = 170) -> str:
    s = re.sub(r"\s+", " ", s).replace("|", "/")
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + " …"


def main() -> None:
    eintraege = []
    for kat, _, _ in KATEGORIEN:
        for f in sorted((DESIGNS / kat).glob("*/DESIGN.md")):
            text = f.read_text(encoding="utf-8")
            fm = frontmatter(text)
            if not fm.get("description"):
                fm["description"] = erster_absatz(text)
            did = f.parent.name
            name = fm.get("name", did)
            if kat == "marken":
                name = NAMEN.get(did) or did.replace("-", " ").title().replace("Bmw", "BMW").replace("Ibm", "IBM").replace("Hp", "HP").replace("Sap", "SAP").replace("Dji", "DJI")
            eintraege.append({
                "id": f"{kat}/{did}",
                "kategorie": kat,
                "name": name,
                "standard": fm.get("standard") == "true",
                "beschreibung": kurz(fm.get("description", "")),
                "pfad": f"designs/{kat}/{did}/DESIGN.md",
            })

    zeilen = [
        "# Design-Katalog",
        "",
        "Automatisch erzeugt mit `tools/build-katalog.py`, bitte nicht von Hand bearbeiten.",
        f"**{len(eintraege)} Designs.** Eigene Designs des Nutzers liegen im Arbeitsordner unter `meine-designs/` und haben Vorrang.",
        "",
        "Auswahl: Nutzer nennt Marke/Kunde/Stil → hier die ID suchen → `DESIGN.md` lesen → `references/design-uebersetzung.md` anwenden.",
        "",
    ]
    for kat, titel, text in KATEGORIEN:
        teil = [e for e in eintraege if e["kategorie"] == kat]
        if not teil:
            continue
        zeilen += [f"## {titel}", "", text, "", "| ID | Name | Beschreibung |", "|---|---|---|"]
        for e in teil:
            std = " **(Standard)**" if e["standard"] else ""
            zeilen.append(f"| `{e['id']}` | {e['name']}{std} | {e['beschreibung']} |")
        zeilen.append("")

    (DESIGNS / "KATALOG.md").write_text("\n".join(zeilen), encoding="utf-8")
    (DESIGNS / "katalog.json").write_text(json.dumps(eintraege, ensure_ascii=False, indent=1), encoding="utf-8")
    # Für START-HIER.html (funktioniert auch per Doppelklick, wo fetch() auf file:// blockiert ist)
    (DESIGNS / "katalog.js").write_text("window.SLIDE_KATALOG = " + json.dumps(eintraege, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"OK: {len(eintraege)} Designs → designs/KATALOG.md, katalog.json, katalog.js")


if __name__ == "__main__":
    main()
