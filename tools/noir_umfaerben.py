#!/usr/bin/env python3
"""Färbt eine Slide-Studio-HTML aus dem nexinsure-Design in „Slide Studio Noir“ um (Apple-nahes Schwarz, Silber, Graphit).

    python3 tools/noir_umfaerben.py <eingabe.html> [<ausgabe.html>]     (ohne Ausgabe: an Ort und Stelle)

Wird von tools/build-public.py für die Beispiele und Vorlagen der öffentlichen Fassung genutzt.
Regeln (alle Farbangaben als Hex und rgb/rgba):
  - Lila, Magenta, Rot (Farbton 250°–360° und 0°–15°)  → dunkel: Apple-Schwarz; sonst gedeckter Graphit-Stahl
  - Gelb/Orange (Highlight, 30°–60°)                     → helles Silber
  - Blautöne (190°–245°)                                  → Silber bzw. dezenter Stahl
  - Schrift Open Sans → Inter (Ersatz für SF Pro), enges Tracking, Gewicht 700; Körnung aus
"""
import colorsys
import re
import sys
from pathlib import Path

NAVY_HUE = 222 / 360


def umfaerben(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    grad = h * 360
    if s < 0.08:                                    # Grau, Weiß, Schwarz bleiben
        return r, g, b
    if grad >= 250 or grad <= 15:                   # Lila, Magenta, Rot
        if l < 0.16:                                # dunkle Bühnenflächen: Apple-Schwarz
            h2, s2, l2 = NAVY_HUE, .04, l * .55
        else:                                       # Akzentflächen: gedeckter Graphit-Stahl, kaum Blau
            h2, s2, l2 = NAVY_HUE, min(.20, s * .28), l
    elif 30 <= grad <= 60:                          # Gelb → Silber
        h2, s2, l2 = NAVY_HUE, .06, .88
    elif 190 <= grad <= 245 and l > .55:            # helles Blau → Silber
        h2, s2, l2 = NAVY_HUE, min(s, .5) * .14, max(l, .80)
    elif 190 <= grad <= 245:                        # dunkles Blau (Kundenfarbe u. Ä.) → dezenter Stahl
        h2, s2, l2 = NAVY_HUE, min(s, .4) * .45, l
    else:
        return r, g, b
    r2, g2, b2 = colorsys.hls_to_rgb(h2, l2, s2)
    return round(r2 * 255), round(g2 * 255), round(b2 * 255)


APPLE_CSS = """
/* Slide Studio Noir: Apple-nahe Typografie und ruhige Flächen */
h1,h2,h3,.h1,.h2{letter-spacing:-.022em !important;font-weight:700 !important}
body{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;font-feature-settings:"cv11","ss01"}
/* Akzentwörter in Überschriften: metallischer Silberverlauf */
:is(h1,h2,h3) :is(.accent,.grad-text){background:linear-gradient(100deg,#FFFFFF 0%,#C4C9D1 26%,#F2F3F5 48%,#8F96A1 74%,#DADDE2 100%) !important;
  -webkit-background-clip:text !important;background-clip:text !important;color:transparent !important;-webkit-text-fill-color:transparent !important;
  -webkit-box-decoration-break:clone;box-decoration-break:clone}
"""


def hex_ersatz(m):
    t = m.group(1)
    if len(t) == 3:
        t = "".join(c * 2 for c in t)
    r, g, b = (int(t[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = umfaerben(r, g, b)
    return f"#{r:02X}{g:02X}{b:02X}"


def rgb_ersatz(m):
    r, g, b = (int(float(x)) for x in m.group(2, 3, 4))
    r, g, b = umfaerben(r, g, b)
    rest = m.group(5) or ""
    return f"{m.group(1)}({r},{g},{b}{rest})"


def verarbeiten(s: str) -> str:
    # base64-Daten nicht anfassen
    teile = re.split(r"(base64,[A-Za-z0-9+/=]+)", s)
    for i in range(0, len(teile), 2):
        t = teile[i]
        t = re.sub(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b(?![0-9A-Fa-f])", hex_ersatz, t)
        t = re.sub(r"\b(rgba?)\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*((?:,\s*[\d.]+%?)?)\s*\)", rgb_ersatz, t)
        t = t.replace("'Open Sans'", "'Inter'").replace('"Open Sans"', '"Inter"')
        t = re.sub(r"family=Open\+Sans:(ital,)?wght@[0-9;,.]+", "family=Inter:wght@300;400;500;600;700;800", t)
        t = re.sub(r"opacity:\s*\.0[0-9]\s*;(\s*)mix-blend-mode:\s*overlay", r"opacity:0;\1mix-blend-mode:overlay", t)   # Körnung aus
        t = t.replace("msg/nexinsure", "slide-studio/noir")
        teile[i] = t
    s = "".join(teile)
    i = s.rfind("</style>")
    if i != -1 and "Slide Studio Noir: Apple-nahe" not in s:
        s = s[:i] + APPLE_CSS + s[i:]
    return s


if __name__ == "__main__":
    ein = Path(sys.argv[1])
    aus = Path(sys.argv[2]) if len(sys.argv) > 2 else ein
    aus.write_text(verarbeiten(ein.read_text(encoding="utf-8")), encoding="utf-8")
