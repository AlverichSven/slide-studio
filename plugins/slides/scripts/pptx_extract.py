#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pptx_extract.py – PowerPoint-Folien (.pptx) ohne Zusatzpakete auslesen.

Zweck
-----
Liest eine .pptx-Datei ausschließlich mit der Python-Standardbibliothek (ab 3.8)
aus und erzeugt eine für Claude gut lesbare Beschreibung, aus der sich die
Folien als HTML nachbauen lassen. Es muss nichts per pip installiert werden.

Ergebnis im Ausgabeordner
-------------------------
  slides.md    Hauptartefakt: Folienformat, Theme-Farben und -Schriften, dann pro
               Folie Titel, Layout und alle Inhalte in Lesereihenfolge (Text mit
               Aufzählungsebenen, Tabellen, Diagrammdaten, SmartArt, Gruppen,
               Bilder) inkl. Position in % der Folie, Farben, Schriftgrößen und
               Sprechernotizen.
  slides.json  Dieselben Daten strukturiert.
  media/       Bilder der ausgewählten Folien, unverändert aus der .pptx kopiert.
  render/      Nur mit --render: Vorschaubilder (best effort, LibreOffice bzw.
               Quick Look unter macOS).

Aufruf
------
  python3 pptx_extract.py <datei.pptx> <ausgabeordner> [--slides 1,3-5]
                          [--render] [--include-hidden]

  Unter Windows statt "python3" ggf. "py" oder "python" verwenden.

  --slides          Nur bestimmte Folien (Nummern wie in PowerPoint, z. B. 1,3-5).
  --render          Zusätzlich Vorschaubilder erzeugen (falls Werkzeuge vorhanden).
  --include-hidden  Ausgeblendete Folien mit ausgeben (markiert "(ausgeblendet)").
"""

import argparse
import colorsys
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, OrderedDict
from pathlib import Path
from urllib.parse import unquote

# --------------------------------------------------------------------------
# Namensräume
# --------------------------------------------------------------------------
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "dgm": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "cx": "http://schemas.microsoft.com/office/drawing/2014/chartex",
    "asvg": "http://schemas.microsoft.com/office/drawing/2016/SVG/main",
}

# "Strict"-OOXML auf die üblichen (transitional) Namensräume abbilden.
STRICT_NS = [
    (b"http://purl.oclc.org/ooxml/drawingml/main", NS["a"].encode()),
    (b"http://purl.oclc.org/ooxml/presentationml/main", NS["p"].encode()),
    (b"http://purl.oclc.org/ooxml/officeDocument/relationships", NS["r"].encode()),
    (b"http://purl.oclc.org/ooxml/drawingml/chart", NS["c"].encode()),
    (b"http://purl.oclc.org/ooxml/drawingml/diagram", NS["dgm"].encode()),
]


def q(prefix, tag):
    return "{%s}%s" % (NS[prefix], tag)


def local(el):
    tag = el.tag if el is not None else ""
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def fnd(el, *path):
    """Kette von find()-Aufrufen; jedes Pfadelement ist 'prefix:tag'. None-sicher."""
    for step in path:
        if el is None:
            return None
        pre, tag = step.split(":", 1)
        el = el.find(q(pre, tag))
    return el


def rid_attr(el, name="embed"):
    if el is None:
        return None
    return el.get(q("r", name))


EMU_PER_PX = 9525          # 96 dpi
EMU_PER_PT = 12700
EMU_PER_CM = 360000

# --------------------------------------------------------------------------
# Paket (ZIP) mit XML- und Beziehungs-Cache
# --------------------------------------------------------------------------


class Package:
    def __init__(self, path, warn):
        self.zf = zipfile.ZipFile(str(path))
        self.names = {n.lower(): n for n in self.zf.namelist()}
        self._xml = {}
        self._rels = {}
        self.warn = warn

    def has(self, name):
        return bool(name) and name.lower() in self.names

    def raw(self, name):
        return self.zf.read(self.names[name.lower()])

    def xml(self, name):
        if not name:
            return None
        key = name.lower()
        if key in self._xml:
            return self._xml[key]
        root = None
        if key in self.names:
            try:
                data = self.zf.read(self.names[key])
                for src, dst in STRICT_NS:
                    if src in data:
                        data = data.replace(src, dst)
                root = ET.fromstring(data)
            except Exception as exc:  # defekte/ungewöhnliche XML-Teile
                self.warn("XML-Teil „%s“ nicht lesbar (%s)" % (name, exc))
        self._xml[key] = root
        return root

    def rels(self, part):
        if not part:
            return {}
        if part in self._rels:
            return self._rels[part]
        folder, base = posixpath.split(part)
        root = self.xml(posixpath.join(folder, "_rels", base + ".rels"))
        out = {}
        if root is not None:
            for rel in root:
                rid = rel.get("Id")
                typ = (rel.get("Type") or "").rsplit("/", 1)[-1]
                tgt = rel.get("Target") or ""
                external = rel.get("TargetMode") == "External"
                if not external:
                    tgt = unquote(tgt)
                    if tgt.startswith("/"):
                        tgt = tgt.lstrip("/")
                    else:
                        tgt = posixpath.normpath(posixpath.join(folder, tgt))
                out[rid] = {"type": typ, "target": tgt, "external": external}
        self._rels[part] = out
        return out

    def rel_target(self, part, typ):
        for rel in self.rels(part).values():
            if rel["type"] == typ and not rel["external"]:
                return rel["target"]
        return None


# --------------------------------------------------------------------------
# Theme und Farben
# --------------------------------------------------------------------------

SCHEME_KEYS = ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3",
               "accent4", "accent5", "accent6", "hlink", "folHlink"]
DEFAULT_CLRMAP = {"bg1": "lt1", "tx1": "dk1", "bg2": "lt2", "tx2": "dk2"}
PRESET_COLORS = {
    "black": "000000", "white": "FFFFFF", "red": "FF0000", "green": "008000",
    "blue": "0000FF", "yellow": "FFFF00", "gray": "808080", "grey": "808080",
    "darkGray": "A9A9A9", "lightGray": "D3D3D3", "orange": "FFA500",
    "navy": "000080", "silver": "C0C0C0",
}
SYS_COLORS = {"windowText": "000000", "window": "FFFFFF", "btnFace": "F0F0F0",
              "btnText": "000000", "highlight": "0078D7", "grayText": "6D6D6D"}


class Theme:
    def __init__(self, root):
        self.name = None
        self.colors = OrderedDict()
        self.major = None
        self.minor = None
        if root is None:
            return
        self.name = root.get("name")
        elems = fnd(root, "a:themeElements")
        scheme = fnd(elems, "a:clrScheme")
        if scheme is not None:
            for ch in scheme:
                val = None
                for cel in ch:
                    t = local(cel)
                    if t == "srgbClr":
                        val = cel.get("val")
                    elif t == "sysClr":
                        val = cel.get("lastClr") or SYS_COLORS.get(cel.get("val"))
                if val:
                    self.colors[local(ch)] = val.upper()
        fonts = fnd(elems, "a:fontScheme")
        latin = fnd(fonts, "a:majorFont", "a:latin")
        if latin is not None:
            self.major = latin.get("typeface")
        latin = fnd(fonts, "a:minorFont", "a:latin")
        if latin is not None:
            self.minor = latin.get("typeface")


def _clamp(v):
    return max(0.0, min(1.0, v))


def _apply_mods(hexval, el):
    """Farbmodifikatoren (lumMod, lumOff, tint, shade, satMod, alpha) anwenden."""
    try:
        r, g, b = (int(hexval[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    except Exception:
        return hexval, None
    alpha = None
    for m in el:
        t = local(m)
        try:
            v = int(m.get("val", "0")) / 100000.0
        except ValueError:
            continue
        if t in ("lumMod", "lumOff", "satMod", "satOff"):
            h, l, s = colorsys.rgb_to_hls(r, g, b)
            if t == "lumMod":
                l = _clamp(l * v)
            elif t == "lumOff":
                l = _clamp(l + v)
            elif t == "satMod":
                s = _clamp(s * v)
            else:
                s = _clamp(s + v)
            r, g, b = colorsys.hls_to_rgb(h, l, s)
        elif t == "tint":
            r, g, b = (c * v + (1 - v) for c in (r, g, b))
        elif t == "shade":
            r, g, b = (c * v for c in (r, g, b))
        elif t == "alpha":
            alpha = v
    out = "%02X%02X%02X" % tuple(int(round(_clamp(c) * 255)) for c in (r, g, b))
    return out, alpha


class Colors:
    """Löst Farbangaben (srgbClr, schemeClr, sysClr, prstClr) im Kontext auf."""

    def __init__(self, theme, clrmap):
        self.theme = theme or Theme(None)
        self.clrmap = dict(DEFAULT_CLRMAP)
        self.clrmap.update(clrmap or {})

    def color(self, container):
        """container: z. B. a:solidFill oder direkt ein Farbelement."""
        if container is None:
            return None
        el = container if local(container).endswith("Clr") else None
        if el is None:
            for ch in container:
                if local(ch).endswith("Clr"):
                    el = ch
                    break
        if el is None:
            return None
        t = local(el)
        scheme = None
        hexval = None
        if t == "srgbClr":
            hexval = el.get("val")
        elif t == "schemeClr":
            scheme = el.get("val")
            key = self.clrmap.get(scheme, scheme)
            hexval = self.theme.colors.get(key)
        elif t == "sysClr":
            hexval = el.get("lastClr") or SYS_COLORS.get(el.get("val"))
        elif t == "prstClr":
            hexval = PRESET_COLORS.get(el.get("val"))
        elif t == "scrgbClr":
            try:
                hexval = "%02X%02X%02X" % tuple(
                    int(_clamp(int(el.get(k)) / 100000.0) * 255) for k in ("r", "g", "b"))
            except Exception:
                hexval = None
        if not hexval:
            if scheme:
                return {"hex": None, "scheme": scheme, "alpha": None}
            return None
        hexval, alpha = _apply_mods(hexval.upper(), el)
        return {"hex": "#" + hexval, "scheme": scheme, "alpha": alpha}


def fmt_color(c):
    if not c:
        return "?"
    s = c.get("hex") or "?"
    if c.get("scheme"):
        s += " (%s)" % c["scheme"]
    if c.get("alpha") is not None and c["alpha"] < 0.999:
        s += " %d %% Deckkraft" % round(c["alpha"] * 100)
    return s


# --------------------------------------------------------------------------
# Hilfsfunktionen
# --------------------------------------------------------------------------

def num(v):
    """Zahl kompakt formatieren (12.0 -> 12, 12.5 -> 12.5)."""
    if v is None:
        return ""
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        return ("%.4f" % v).rstrip("0").rstrip(".")
    return str(v)


def read_xfrm(xfrm):
    if xfrm is None:
        return None
    off = fnd(xfrm, "a:off")
    ext = fnd(xfrm, "a:ext")
    if off is None or ext is None:
        return None
    try:
        box = [int(off.get("x", 0)), int(off.get("y", 0)),
               int(ext.get("cx", 0)), int(ext.get("cy", 0))]
    except ValueError:
        return None
    rot = int(xfrm.get("rot", "0") or 0) / 60000.0
    return box, rot


def identity(x, y, cx, cy):
    return x, y, cx, cy


def md_cell(text):
    return (text or "").replace("|", "\\|").replace("\n", "<br>").strip()


def parse_slide_spec(spec, total):
    """'1,3-5' -> sortierte Liste gültiger Foliennummern."""
    result = set()
    bad = []
    for part in (spec or "").split(","):
        part = part.strip()
        if not part:
            continue
        m = re.match(r"^(\d+)\s*-\s*(\d+)$", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if a > b:
                a, b = b, a
            rng = range(a, b + 1)
        elif part.isdigit():
            rng = [int(part)]
        else:
            bad.append(part)
            continue
        for n in rng:
            if 1 <= n <= total:
                result.add(n)
            else:
                bad.append(str(n))
    return sorted(result), bad


PH_TITLE = {"title", "ctrTitle"}
PH_SKIP = {"sldNum", "dt", "hdr"}


def norm_ph(t):
    if t in PH_TITLE:
        return "title"
    if t in ("dt", "ftr", "sldNum", "hdr"):
        return t
    return "body"


CHART_NAMES = {
    "barChart": "Balkendiagramm", "bar3DChart": "Balkendiagramm (3D)",
    "lineChart": "Liniendiagramm", "line3DChart": "Liniendiagramm (3D)",
    "pieChart": "Kreisdiagramm", "pie3DChart": "Kreisdiagramm (3D)",
    "ofPieChart": "Kreis-aus-Kreis-Diagramm", "doughnutChart": "Ringdiagramm",
    "areaChart": "Flächendiagramm", "area3DChart": "Flächendiagramm (3D)",
    "scatterChart": "Punktdiagramm (XY)", "bubbleChart": "Blasendiagramm",
    "radarChart": "Netzdiagramm", "stockChart": "Kursdiagramm",
    "surfaceChart": "Oberflächendiagramm", "surface3DChart": "Oberflächendiagramm (3D)",
}
# PowerPoint-Standardvorlage „Mittlere Formatvorlage 2 – Akzent 1“ (fehlt oft in tableStyles.xml)
DEFAULT_TABLE_STYLE_ID = "{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"
DEFAULT_TABLE_STYLE = (
    '<a:tblStyle xmlns:a="%s" styleId="%s" styleName="Mittlere Formatvorlage 2 – Akzent 1">'
    '<a:wholeTbl><a:tcTxStyle><a:schemeClr val="dk1"/></a:tcTxStyle><a:tcStyle><a:fill>'
    '<a:solidFill><a:schemeClr val="accent1"><a:tint val="20000"/></a:schemeClr></a:solidFill>'
    '</a:fill></a:tcStyle></a:wholeTbl>'
    '<a:band1H><a:tcStyle><a:fill><a:solidFill><a:schemeClr val="accent1"><a:tint val="40000"/>'
    '</a:schemeClr></a:solidFill></a:fill></a:tcStyle></a:band1H>'
    '<a:firstRow><a:tcTxStyle b="on"><a:schemeClr val="lt1"/></a:tcTxStyle><a:tcStyle><a:fill>'
    '<a:solidFill><a:schemeClr val="accent1"/></a:solidFill></a:fill></a:tcStyle></a:firstRow>'
    '</a:tblStyle>' % (NS["a"], DEFAULT_TABLE_STYLE_ID))

GROUPING_NAMES = {"clustered": "gruppiert", "stacked": "gestapelt",
                  "percentStacked": "100 % gestapelt", "standard": ""}


# --------------------------------------------------------------------------
# Extraktion
# --------------------------------------------------------------------------


class Extractor:
    def __init__(self, pptx_path, out_dir, include_hidden=False):
        self.path = Path(pptx_path)
        self.out = Path(out_dir)
        self.include_hidden = include_hidden
        self.warnings = []
        self.pkg = Package(self.path, self.global_warn)
        self.themes = {}
        self.media = {}          # (folie, zip-pfad) -> relativer Ausgabepfad
        self.media_count = 0
        self.decor_seen = {}     # (layout, showMasterSp) -> erste Folie mit diesem Layout

    # ---- Warnungen ---------------------------------------------------------
    def global_warn(self, msg):
        self.warnings.append(msg)

    # ---- Grunddaten --------------------------------------------------------
    def load_presentation(self):
        pres_part = None
        root_rels = self.pkg.rels("")  # _rels/.rels
        if not root_rels:
            root = self.pkg.xml("_rels/.rels")
            if root is not None:
                for rel in root:
                    if (rel.get("Type") or "").endswith("/officeDocument"):
                        pres_part = (rel.get("Target") or "").lstrip("/")
        for rel in root_rels.values():
            if rel["type"] == "officeDocument":
                pres_part = rel["target"]
        if not pres_part or not self.pkg.has(pres_part):
            pres_part = "ppt/presentation.xml"
        self.pres_part = pres_part
        pres = self.pkg.xml(pres_part)
        if pres is None:
            raise RuntimeError("Keine gültige PowerPoint-Datei (presentation.xml fehlt).")
        self.pres = pres
        sz = fnd(pres, "p:sldSz")
        try:
            self.cx = int(sz.get("cx")) if sz is not None else 12192000
            self.cy = int(sz.get("cy")) if sz is not None else 6858000
        except (TypeError, ValueError):
            self.cx, self.cy = 12192000, 6858000
        self.default_text_style = fnd(pres, "p:defaultTextStyle")

        rels = self.pkg.rels(pres_part)
        self.slide_parts = []
        lst = fnd(pres, "p:sldIdLst")
        if lst is not None:
            for sid in lst:
                rel = rels.get(sid.get(q("r", "id")))
                if rel and self.pkg.has(rel["target"]):
                    self.slide_parts.append(rel["target"])
        if not self.slide_parts:  # Notfall: Folien nach Dateiname
            names = [n for n in self.pkg.names.values()
                     if re.match(r"ppt/slides/slide\d+\.xml$", n)]
            self.slide_parts = sorted(names, key=lambda n: int(re.findall(r"\d+", n)[-1]))

        master = None
        mlst = fnd(pres, "p:sldMasterIdLst")
        if mlst is not None and len(mlst):
            rel = rels.get(mlst[0].get(q("r", "id")))
            master = rel["target"] if rel else None
        theme_part = self.pkg.rel_target(master, "theme") if master else None
        if not theme_part:
            theme_part = self.pkg.rel_target(pres_part, "theme")
        if not theme_part and self.pkg.has("ppt/theme/theme1.xml"):
            theme_part = "ppt/theme/theme1.xml"
        self.theme = self.theme_for(theme_part)
        if not self.theme.colors:
            self.global_warn("Kein Theme gefunden – Theme-Farben (schemeClr) nicht auflösbar.")

    def table_style(self, sid):
        """Tabellenformatvorlage aus ppt/tableStyles.xml (bzw. eingebaute Standardvorlage)."""
        if not hasattr(self, "_tstyles"):
            self._tstyles = {}
            part = self.pkg.rel_target(self.pres_part, "tableStyles") or "ppt/tableStyles.xml"
            root = self.pkg.xml(part)
            if root is not None:
                for st in root.findall(q("a", "tblStyle")):
                    self._tstyles[st.get("styleId")] = st
            if DEFAULT_TABLE_STYLE_ID not in self._tstyles:
                self._tstyles[DEFAULT_TABLE_STYLE_ID] = ET.fromstring(DEFAULT_TABLE_STYLE)
        return self._tstyles.get(sid)

    def theme_for(self, part):
        if part not in self.themes:
            self.themes[part] = Theme(self.pkg.xml(part) if part else None)
        return self.themes[part]

    # ---- Medien ------------------------------------------------------------
    def copy_media(self, prefix, part, rid):
        """Bild aus dem Paket nach media/<prefix>_<name> kopieren (ohne Umwandlung)."""
        rel = self.pkg.rels(part).get(rid) if rid else None
        if not rel:
            return None
        if rel["external"]:
            return {"external": rel["target"]}
        target = rel["target"]
        key = (prefix, target)
        if key not in self.media:
            if not self.pkg.has(target):
                self.global_warn("Bilddatei „%s“ fehlt im Paket (%s)." % (target, prefix))
                return None
            name = "%s_%s" % (prefix, posixpath.basename(target))
            dest = self.out / "media" / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with open(dest, "wb") as fh:
                fh.write(self.pkg.raw(target))
            self.media[key] = "media/" + name
            self.media_count += 1
        rel_path = self.media[key]
        ext = posixpath.splitext(target)[1].lower().lstrip(".")
        return {"file": rel_path, "source": target, "format": ext,
                "legacy_vector": ext in ("emf", "wmf", "emz", "wmz")}

    # ---- Hauptlauf ---------------------------------------------------------
    def run(self, selection=None):
        if not hasattr(self, "pres"):
            self.load_presentation()
        total = len(self.slide_parts)
        numbers = selection or list(range(1, total + 1))
        slides = []
        skipped_hidden = []
        for n in numbers:
            part = self.slide_parts[n - 1]
            root = self.pkg.xml(part)
            if root is None:
                self.global_warn("Folie %d: nicht lesbar – übersprungen." % n)
                continue
            hidden = root.get("show") in ("0", "false")
            if hidden and not self.include_hidden:
                skipped_hidden.append(n)
                continue
            try:
                slides.append(SlideReader(self, n, part, root).read())
            except Exception as exc:
                self.global_warn("Folie %d: Fehler beim Lesen (%s: %s) – übersprungen."
                                 % (n, type(exc).__name__, exc))
        self.total = total
        self.skipped_hidden = skipped_hidden
        return slides


class SlideReader:
    def __init__(self, ex, num_, part, root):
        self.ex = ex
        self.pkg = ex.pkg
        self.num = num_
        self.part = part
        self.root = root
        self.warnings = []
        self.cur_part = part              # Teil, dessen Beziehungen gerade gelten
        self.media_prefix = "folie%02d" % num_
        self.decor_mode = False           # True beim Lesen von Layout-/Master-Grafik
        self.layout_part = self.pkg.rel_target(part, "slideLayout")
        self.layout = self.pkg.xml(self.layout_part)
        self.master_part = self.pkg.rel_target(self.layout_part, "slideMaster") \
            if self.layout_part else None
        self.master = self.pkg.xml(self.master_part)
        theme_part = self.pkg.rel_target(self.master_part, "theme") if self.master_part else None
        theme = ex.theme_for(theme_part) if theme_part else ex.theme
        clrmap = {}
        cm = fnd(self.master, "p:clrMap")
        if cm is not None:
            clrmap.update(cm.attrib)
        for src in (self.layout, self.root):
            ov = fnd(src, "p:clrMapOvr", "a:overrideClrMapping")
            if ov is not None:
                clrmap.update(ov.attrib)
        self.colors = Colors(theme, clrmap)
        self.layout_phs = self.index_ph(self.layout)
        self.master_phs = self.index_ph(self.master)
        self.txstyles = fnd(self.master, "p:txStyles")

    def media(self, rid, part=None):
        return self.ex.copy_media(self.media_prefix, part or self.cur_part, rid)

    def warn(self, msg):
        text = "Folie %d: %s" % (self.num, msg)
        self.warnings.append(text)
        self.ex.global_warn(text)

    # ---- Platzhalter -------------------------------------------------------
    @staticmethod
    def index_ph(root):
        out = []
        tree = fnd(root, "p:cSld", "p:spTree")
        if tree is None:
            return out
        for sp in tree.iter(q("p", "sp")):
            ph = fnd(sp, "p:nvSpPr", "p:nvPr", "p:ph")
            if ph is not None:
                out.append((ph.get("type"), ph.get("idx"), sp))
        return out

    def find_layout_ph(self, ph_type, idx):
        if idx is not None:
            for t, i, sp in self.layout_phs:
                if i == idx:
                    return sp
        want = norm_ph(ph_type or "obj")
        for t, i, sp in self.layout_phs:
            if (t or "obj") == (ph_type or "obj"):
                return sp
        for t, i, sp in self.layout_phs:
            if norm_ph(t or "obj") == want:
                return sp
        return None

    def find_master_ph(self, ph_type):
        want = norm_ph(ph_type or "obj")
        for t, i, sp in self.master_phs:
            if norm_ph(t or "obj") == want:
                return sp
        return None

    # ---- Grafik-Eigenschaften ---------------------------------------------
    def describe_fill(self, sppr, part=None, style=None):
        if sppr is not None:
            for ch in sppr:
                t = local(ch)
                if t == "noFill":
                    return {"type": "none"}
                if t == "solidFill":
                    return {"type": "solid", "color": self.colors.color(ch)}
                if t == "gradFill":
                    stops = []
                    for gs in ch.iter(q("a", "gs")):
                        try:
                            pos = int(gs.get("pos", "0")) / 1000.0
                        except ValueError:
                            pos = 0
                        stops.append({"pos": pos, "color": self.colors.color(gs)})
                    lin = fnd(ch, "a:lin")
                    angle = int(lin.get("ang", "0")) / 60000.0 if lin is not None else None
                    return {"type": "gradient", "stops": stops, "angle": angle}
                if t == "blipFill":
                    img = self.media(rid_attr(fnd(ch, "a:blip")), part)
                    return {"type": "image", "image": img}
                if t == "pattFill":
                    return {"type": "pattern", "color": self.colors.color(fnd(ch, "a:fgClr"))}
                if t == "grpFill":
                    return {"type": "group"}
        if style is not None:
            ref = fnd(style, "a:fillRef")
            if ref is not None:
                if ref.get("idx") == "0":
                    return {"type": "none"}
                col = self.colors.color(ref)
                if col:
                    return {"type": "solid", "color": col, "from_style": True}
        return None

    def describe_line(self, sppr, style=None):
        ln = fnd(sppr, "a:ln")
        width = None
        if ln is not None:
            if ln.get("w"):
                try:
                    width = int(ln.get("w")) / EMU_PER_PT
                except ValueError:
                    pass
            for ch in ln:
                t = local(ch)
                if t == "noFill":
                    return {"type": "none"}
                if t == "solidFill":
                    out = {"type": "solid", "color": self.colors.color(ch), "width_pt": width}
                    dash = fnd(ln, "a:prstDash")
                    if dash is not None and dash.get("val") not in (None, "solid"):
                        out["dash"] = dash.get("val")
                    return out
                if t == "gradFill":
                    gs = next(ch.iter(q("a", "gs")), None)
                    return {"type": "gradient", "color": self.colors.color(gs), "width_pt": width}
        if style is not None:
            ref = fnd(style, "a:lnRef")
            if ref is not None:
                if ref.get("idx") == "0":
                    return {"type": "none"}
                col = self.colors.color(ref)
                if col:
                    return {"type": "solid", "color": col, "width_pt": width, "from_style": True}
        return None

    # ---- Text --------------------------------------------------------------
    def lst_sources(self, txbody, lay_sp=None, mas_sp=None, ph_norm=None):
        srcs = [fnd(txbody, "a:lstStyle")]
        if lay_sp is not None:
            srcs.append(fnd(lay_sp, "p:txBody", "a:lstStyle"))
        if mas_sp is not None:
            srcs.append(fnd(mas_sp, "p:txBody", "a:lstStyle"))
        if ph_norm is not None and self.txstyles is not None:
            name = {"title": "p:titleStyle", "body": "p:bodyStyle"}.get(ph_norm, "p:otherStyle")
            srcs.append(fnd(self.txstyles, name))
        else:
            srcs.append(self.ex.default_text_style)
        return [s for s in srcs if s is not None]

    @staticmethod
    def resolve_bullet(chain):
        for ppr in chain:
            if ppr is None:
                continue
            for ch in ppr:
                t = local(ch)
                if t == "buNone":
                    return None
                if t == "buChar":
                    return "char"
                if t == "buAutoNum":
                    return "num"
                if t == "buBlip":
                    return "char"
        return None

    def run_props(self, rpr, chain, key):
        """Eigenschaft aus Lauf-Properties oder der Vererbungskette holen."""
        cands = [rpr] + [fnd(p, "a:defRPr") if p is not None else None for p in chain]
        for c in cands:
            if c is None:
                continue
            if key == "sz" and c.get("sz"):
                try:
                    return int(c.get("sz")) / 100.0
                except ValueError:
                    return None
            if key == "color":
                sf = fnd(c, "a:solidFill")
                if sf is not None:
                    return self.colors.color(sf)
        return None

    def parse_paragraphs(self, txbody, sources, style=None, part=None, nonph=False,
                         explicit_color=False):
        """Liefert (absätze, größen-counter, farb-counter)."""
        paras = []
        sizes = Counter()
        colors = Counter()
        color_map = {}
        if txbody is None:
            return paras, sizes, colors, color_map
        scale = 1.0
        auto = fnd(txbody, "a:bodyPr", "a:normAutofit")
        if auto is not None and auto.get("fontScale"):
            try:
                scale = int(auto.get("fontScale")) / 100000.0
            except ValueError:
                pass
        style_font_color = self.colors.color(fnd(style, "a:fontRef")) if style is not None else None
        rels = self.pkg.rels(part or self.cur_part)
        for p in txbody.findall(q("a", "p")):
            ppr = fnd(p, "a:pPr")
            try:
                lvl = int(ppr.get("lvl", "0")) if ppr is not None else 0
            except ValueError:
                lvl = 0
            lname = "lvl%dpPr" % (lvl + 1)
            chain = [ppr] + [s.find(q("a", lname)) for s in sources]
            bullet = self.resolve_bullet(chain)
            segs = []
            for ch in p:
                t = local(ch)
                if t in ("r", "fld"):
                    rpr = fnd(ch, "a:rPr")
                    tt = fnd(ch, "a:t")
                    txt = (tt.text if tt is not None else "") or ""
                    txt = txt.replace("_x000B_", "\n").replace("\x0b", "\n")
                    bold = rpr is not None and rpr.get("b") in ("1", "true")
                    link = None
                    hl = fnd(rpr, "a:hlinkClick")
                    if hl is not None:
                        rel = rels.get(hl.get(q("r", "id")))
                        if rel and rel["external"]:
                            link = rel["target"]
                    segs.append([txt, bold, link])
                    weight = max(1, len(txt.strip()))
                    sz = self.run_props(rpr, chain, "sz")
                    if sz:
                        sizes[round(sz * scale, 1)] += weight
                    if explicit_color:      # nur direkt gesetzte Farbe (z. B. Tabellen)
                        col = self.run_props(rpr, [], "color")
                    elif nonph and style_font_color and len(chain) > 1:
                        # Reihenfolge: Lauf/Absatz/eigene Liste > Formstil > Standardtext
                        col = self.run_props(rpr, chain[:-1], "color") or style_font_color \
                            or self.run_props(None, chain[-1:], "color")
                    else:
                        col = self.run_props(rpr, chain, "color") or style_font_color
                    if col and col.get("hex"):
                        k = fmt_color(col)
                        colors[k] += weight
                        color_map[k] = col
                elif t == "br":
                    segs.append(["\n", False, None])
            text = self.segments_to_md(segs)
            text = re.sub(r"^(?:\s*<br>)+|(?:<br>\s*)+$", "", text.strip())
            if not text.strip():
                continue
            paras.append({"level": lvl, "bullet": bullet, "text": text.strip()})
        return paras, sizes, colors, color_map

    @staticmethod
    def segments_to_md(segs):
        merged = []
        for txt, bold, link in segs:
            if txt == "\n" or not txt:
                merged.append([txt, False, None])
                continue
            if merged and merged[-1][1] == bold and merged[-1][2] == link and merged[-1][0] != "\n":
                merged[-1][0] += txt
            else:
                merged.append([txt, bold, link])
        out = []
        for txt, bold, link in merged:
            if txt == "\n":
                out.append("<br>")
                continue
            core = txt.strip()
            if not core:
                out.append(txt)
                continue
            lead = txt[:len(txt) - len(txt.lstrip())]
            trail = txt[len(txt.rstrip()):]
            core = core.replace("\n", "<br>")
            if bold:
                core = "**%s**" % core
            if link:
                core = "[%s](%s)" % (core, link)
            out.append(lead + core + trail)
        s = "".join(out)
        s = re.sub(r"[ \t]+", " ", s)
        return s

    # ---- Formen ------------------------------------------------------------
    @staticmethod
    def nv_parts(el):
        for ch in el:
            if local(ch).startswith("nv"):
                cnv = ch[0] if len(ch) else None
                nvpr = fnd(ch, "p:nvPr")
                return cnv, nvpr
        return None, None

    def pos_dict(self, box):
        if not box:
            return None
        x, y, cx, cy = box
        r = lambda v, d: round(v * 100.0 / d, 1) if d else 0
        return {"x": r(x, self.ex.cx), "y": r(y, self.ex.cy),
                "w": r(cx, self.ex.cx), "h": r(cy, self.ex.cy)}

    def base_element(self, el, kind, transform, xfrm_el):
        cnv, nvpr = self.nv_parts(el)
        out = {"kind": kind, "name": cnv.get("name") if cnv is not None else None}
        if cnv is not None and cnv.get("descr"):
            out["alt"] = cnv.get("descr")
        xf = read_xfrm(xfrm_el)
        if xf:
            box, rot = xf
            out["_box"] = list(transform(*box))
            out["pos"] = self.pos_dict(out["_box"])
            if rot:
                out["rotation"] = round(rot, 1)
        return out, cnv, nvpr

    def parse_tree(self, container, transform):
        out = []
        for child in container:
            tag = local(child)
            try:
                if tag == "sp":
                    el = self.parse_sp(child, transform)
                elif tag == "grpSp":
                    el = self.parse_group(child, transform)
                elif tag == "pic":
                    el = self.parse_pic(child, transform)
                elif tag == "graphicFrame":
                    el = self.parse_frame(child, transform)
                elif tag == "cxnSp":
                    el = self.parse_cxn(child, transform)
                elif tag == "AlternateContent":
                    choice = fnd(child, "mc:Choice")
                    sub = self.parse_tree(choice, transform) if choice is not None else []
                    if not sub:
                        fb = fnd(child, "mc:Fallback")
                        if fb is not None:
                            sub = self.parse_tree(fb, transform)
                    out.extend(sub)
                    continue
                elif tag == "contentPart":
                    el = {"kind": "ink", "name": "Freihand/Ink"}
                else:
                    continue
            except Exception as exc:
                cnv, _ = self.nv_parts(child)
                name = cnv.get("name") if cnv is not None else tag
                self.warn("Element „%s“ nicht lesbar (%s: %s) – übersprungen."
                          % (name, type(exc).__name__, exc))
                continue
            if el:
                out.append(el)
        return out

    def apply_placeholder(self, out, ph, transform):
        """Platzhalter-Typ bestimmen, Layout-/Master-Gegenstück suchen und fehlende
        Position erben. Gibt (typ | None zum Überspringen, layout_sp, master_sp) zurück."""
        idx = ph.get("idx")
        lay_sp = self.find_layout_ph(ph.get("type"), idx)
        lay_ph = fnd(lay_sp, "p:nvSpPr", "p:nvPr", "p:ph")
        eff = ph.get("type") or (lay_ph.get("type") if lay_ph is not None else None) or "obj"
        if eff in PH_SKIP:
            return None, None, None
        mas_sp = self.find_master_ph(eff)
        out["placeholder"] = {"type": eff, "idx": idx}
        if "_box" not in out:
            for src in (lay_sp, mas_sp):
                xf = read_xfrm(fnd(src, "p:spPr", "a:xfrm"))
                if xf:
                    out["_box"] = list(transform(*xf[0]))
                    out["pos"] = self.pos_dict(out["_box"])
                    out["pos_inherited"] = True
                    break
        return eff, lay_sp, mas_sp

    def parse_sp(self, sp, transform):
        sppr = fnd(sp, "p:spPr")
        out, cnv, nvpr = self.base_element(sp, "shape", transform, fnd(sppr, "a:xfrm"))
        if cnv is not None and cnv.get("hidden") in ("1", "true"):
            return None
        ph = fnd(nvpr, "p:ph")
        lay_sp = mas_sp = None
        ph_norm = None
        if ph is not None:
            if self.decor_mode:
                return None
            eff, lay_sp, mas_sp = self.apply_placeholder(out, ph, transform)
            if eff is None:
                return None
            ph_norm = norm_ph(eff)
            if eff in PH_TITLE:
                out["kind"] = "title"
            elif eff == "subTitle":
                out["kind"] = "subtitle"
            elif eff == "ftr":
                out["kind"] = "footer"
            elif eff == "pic":
                out["kind"] = "picture_placeholder"
            else:
                out["kind"] = "body"
        elif fnd(sp, "p:nvSpPr", "p:cNvSpPr") is not None and \
                fnd(sp, "p:nvSpPr", "p:cNvSpPr").get("txBox") in ("1", "true"):
            out["kind"] = "textbox"
        geom = fnd(sppr, "a:prstGeom")
        if geom is not None:
            out["geometry"] = geom.get("prst")
        elif fnd(sppr, "a:custGeom") is not None:
            out["geometry"] = "custom"
        style = fnd(sp, "p:style")
        fill = self.describe_fill(sppr, style=style)
        if fill:
            out["fill"] = fill
        line = self.describe_line(sppr, style=style)
        if line:
            out["line"] = line
        txbody = fnd(sp, "p:txBody")
        sources = self.lst_sources(txbody, lay_sp, mas_sp, ph_norm)
        paras, sizes, colors, cmap = self.parse_paragraphs(txbody, sources, style,
                                                           nonph=ph_norm is None)
        if paras:
            out["paragraphs"] = paras
            if sizes:
                out["font_sizes_pt"] = sorted(sizes)
            if colors:
                out["text_color"] = cmap[colors.most_common(1)[0][0]]
        return out

    def parse_group(self, grp, transform):
        gpr = fnd(grp, "p:grpSpPr")
        xfrm = fnd(gpr, "a:xfrm")
        out, cnv, nvpr = self.base_element(grp, "group", transform, xfrm)
        if cnv is not None and cnv.get("hidden") in ("1", "true"):
            return None
        child_t = transform
        if xfrm is not None:
            off, ext = fnd(xfrm, "a:off"), fnd(xfrm, "a:ext")
            choff, chext = fnd(xfrm, "a:chOff"), fnd(xfrm, "a:chExt")
            if None not in (off, ext, choff, chext):
                ox, oy = int(off.get("x", 0)), int(off.get("y", 0))
                ex_, ey = int(ext.get("cx", 0)), int(ext.get("cy", 0))
                cx0, cy0 = int(choff.get("x", 0)), int(choff.get("y", 0))
                cex, cey = int(chext.get("cx", 0)), int(chext.get("cy", 0))
                sx = ex_ / float(cex) if cex else 1.0
                sy = ey / float(cey) if cey else 1.0

                def child_t(x, y, cx, cy, _t=transform):
                    return _t(ox + (x - cx0) * sx, oy + (y - cy0) * sy, cx * sx, cy * sy)
        fill = self.describe_fill(gpr)
        if fill and fill.get("type") != "none":
            out["fill"] = fill
        out["children"] = self.parse_tree(grp, child_t)
        return out

    def parse_pic(self, pic, transform):
        sppr = fnd(pic, "p:spPr")
        out, cnv, nvpr = self.base_element(pic, "picture", transform, fnd(sppr, "a:xfrm"))
        if cnv is not None and cnv.get("hidden") in ("1", "true"):
            return None
        ph = fnd(nvpr, "p:ph")
        if ph is not None:
            if self.decor_mode:
                return None
            self.apply_placeholder(out, ph, transform)
        blip = fnd(pic, "p:blipFill", "a:blip")
        rid = rid_attr(blip, "embed") or rid_attr(blip, "link")
        out["image"] = self.media(rid)
        svg = None
        if blip is not None:
            for el in blip.iter(q("asvg", "svgBlip")):
                svg = self.media(rid_attr(el, "embed"))
        if svg:
            out["image_svg"] = svg
        if nvpr is not None:
            for ch in nvpr:
                if local(ch) in ("videoFile", "audioFile", "media"):
                    out["kind"] = "media"
                    out["media_type"] = "Video" if "video" in local(ch).lower() or \
                        local(ch) == "media" else "Audio"
        line = self.describe_line(sppr)
        if line and line.get("type") != "none":
            out["line"] = line
        return out

    def parse_cxn(self, cxn, transform):
        sppr = fnd(cxn, "p:spPr")
        out, cnv, nvpr = self.base_element(cxn, "connector", transform, fnd(sppr, "a:xfrm"))
        geom = fnd(sppr, "a:prstGeom")
        if geom is not None:
            out["geometry"] = geom.get("prst")
        line = self.describe_line(sppr, style=fnd(cxn, "p:style"))
        if line:
            out["line"] = line
        ln = fnd(sppr, "a:ln")
        arrows = []
        for end in ("a:headEnd", "a:tailEnd"):
            e = fnd(ln, end)
            if e is not None and e.get("type") not in (None, "none"):
                arrows.append(end.split(":")[1].replace("End", ""))
        if arrows:
            out["arrows"] = arrows
        return out

    def parse_frame(self, frame, transform):
        out, cnv, nvpr = self.base_element(frame, "graphic", transform, fnd(frame, "p:xfrm"))
        if cnv is not None and cnv.get("hidden") in ("1", "true"):
            return None
        ph = fnd(nvpr, "p:ph")
        if ph is not None:
            if self.decor_mode:
                return None
            self.apply_placeholder(out, ph, transform)
        gd = fnd(frame, "a:graphic", "a:graphicData")
        uri = gd.get("uri", "") if gd is not None else ""
        if uri.endswith("/table"):
            out["kind"] = "table"
            out["table"] = self.parse_table(fnd(gd, "a:tbl"))
        elif uri.endswith("/chart"):
            out["kind"] = "chart"
            ch = fnd(gd, "c:chart")
            rel = self.pkg.rels(self.cur_part).get(rid_attr(ch, "id"))
            out["chart"] = self.parse_chart(rel["target"]) if rel else None
        elif "chartex" in uri:
            out["kind"] = "chart"
            ch = next(gd.iter(q("cx", "chart")), None)
            rel = self.pkg.rels(self.cur_part).get(rid_attr(ch, "id"))
            out["chart"] = self.parse_chartex(rel["target"]) if rel else None
        elif uri.endswith("/diagram"):
            out["kind"] = "smartart"
            ids = fnd(gd, "dgm:relIds")
            rel = self.pkg.rels(self.cur_part).get(rid_attr(ids, "dm"))
            out["smartart"] = self.parse_smartart(rel["target"]) if rel else []
        elif uri.endswith("/ole"):
            out["kind"] = "ole"
            ole = next(gd.iter(q("p", "oleObj")), None)
            if ole is not None:
                out["prog_id"] = ole.get("progId")
            pic = next(gd.iter(q("p", "pic")), None)
            if pic is not None:
                blip = fnd(pic, "p:blipFill", "a:blip")
                out["image"] = self.media(rid_attr(blip))
        else:
            out["kind"] = "unknown_graphic"
            out["uri"] = uri
        return out

    # ---- Tabellen ----------------------------------------------------------
    def parse_table(self, tbl):
        if tbl is None:
            return None
        rows = []
        sources = [self.ex.default_text_style] if self.ex.default_text_style is not None else []
        tpr = fnd(tbl, "a:tblPr")
        sid = fnd(tpr, "a:tableStyleId")
        sid = (sid.text or "").strip() if sid is not None else None
        flag = lambda k: tpr is not None and tpr.get(k) in ("1", "true")
        tstyle = self.ex.table_style(sid) if sid else None

        def style_part(name):
            el = fnd(tstyle, "a:" + name) if tstyle is not None else None
            if el is None:
                return None, None
            fill = self.describe_fill(fnd(el, "a:tcStyle", "a:fill"))
            txt = fnd(el, "a:tcTxStyle")
            col = None
            if txt is not None:
                for ch in txt:
                    if local(ch).endswith("Clr"):
                        col = self.colors.color(ch)
            return (fill.get("color") if fill and fill.get("type") == "solid" else None), col

        for r_i, tr in enumerate(tbl.findall(q("a", "tr"))):
            row = []
            # Formatvorlage: Kopfzeile, gebänderte Zeilen, Gesamttabelle
            parts = ["wholeTbl"]
            data_i = r_i - (1 if flag("firstRow") else 0)
            if flag("bandRow") and data_i >= 0:
                parts.append("band1H" if data_i % 2 == 0 else "band2H")
            if flag("firstRow") and r_i == 0:
                parts.append("firstRow")
            st_fill = st_col = None
            for name in parts:
                f, c = style_part(name)
                st_fill = f or st_fill
                st_col = c or st_col
            for tc in tr.findall(q("a", "tc")):
                cell = {}
                if tc.get("hMerge") in ("1", "true") or tc.get("vMerge") in ("1", "true"):
                    cell["merged"] = True
                    row.append(cell)
                    continue
                paras, sizes, colors, cmap = self.parse_paragraphs(
                    fnd(tc, "a:txBody"), sources, explicit_color=True)
                lines = []
                for p in paras:
                    pre = "• " if p["bullet"] else ""
                    lines.append(("  " * p["level"]) + pre + p["text"])
                cell["text"] = "\n".join(lines)
                if tc.get("gridSpan") and tc.get("gridSpan") != "1":
                    cell["colspan"] = int(tc.get("gridSpan"))
                if tc.get("rowSpan") and tc.get("rowSpan") != "1":
                    cell["rowspan"] = int(tc.get("rowSpan"))
                fill = self.describe_fill(fnd(tc, "a:tcPr"))
                if fill and fill.get("type") == "solid":
                    cell["fill"] = fill["color"]
                elif not fill and st_fill:
                    cell["fill"] = st_fill
                    cell["fill_from_style"] = True
                if colors:
                    cell["text_color"] = cmap[colors.most_common(1)[0][0]]
                elif st_col:
                    cell["text_color"] = st_col
                if sizes:
                    cell["font_sizes_pt"] = sorted(sizes)
                row.append(cell)
            rows.append(row)
        return {"rows": rows, "first_row_header": flag("firstRow"),
                "style_id": sid,
                "style_name": tstyle.get("styleName") if tstyle is not None else None,
                "style_resolved": tstyle is not None}

    # ---- Diagramme ---------------------------------------------------------
    @staticmethod
    def cache_values(el):
        if el is None:
            return None
        cache = None
        numeric = False
        for tag in ("numCache", "numLit", "strCache", "strLit"):
            cache = next(el.iter(q("c", tag)), None)
            if cache is not None:
                numeric = tag.startswith("num")
                break
        if cache is None:
            ml = next(el.iter(q("c", "multiLvlStrCache")), None)
            if ml is None:
                return None
            cache = fnd(ml, "c:lvl")
            if cache is None:
                return None
        cnt = fnd(cache, "c:ptCount")
        try:
            n = int(cnt.get("val")) if cnt is not None else 0
        except ValueError:
            n = 0
        vals = [None] * n
        for pt in cache.findall(q("c", "pt")):
            try:
                i = int(pt.get("idx", "0"))
            except ValueError:
                continue
            v = fnd(pt, "c:v")
            v = v.text if v is not None else None
            if numeric and v is not None:
                try:
                    v = float(v)
                except ValueError:
                    pass
            while len(vals) <= i:
                vals.append(None)
            vals[i] = v
        return vals

    @staticmethod
    def rich_text(el):
        if el is None:
            return None
        txt = " ".join((t.text or "") for t in el.iter(q("a", "t"))).strip()
        return re.sub(r"\s+", " ", txt) or None

    def parse_chart(self, part):
        root = self.pkg.xml(part)
        if root is None:
            self.warn("Diagramm „%s“ nicht lesbar." % part)
            return None
        chart = fnd(root, "c:chart")
        out = {"source": part, "title": None, "groups": []}
        title = fnd(chart, "c:title")
        if title is not None:
            out["title"] = self.rich_text(title) or self.rich_text(fnd(title, "c:tx")) \
                or (self.cache_values(fnd(title, "c:tx")) or [None])[0]
        plot = fnd(chart, "c:plotArea")
        if plot is None:
            return out
        for grp in plot:
            t = local(grp)
            if not t.endswith("Chart"):
                continue
            g = {"type": t, "label": CHART_NAMES.get(t, t), "series": []}
            bd = fnd(grp, "c:barDir")
            if bd is not None and bd.get("val") == "col":
                g["label"] = g["label"].replace("Balkendiagramm", "Säulendiagramm")
            gr = fnd(grp, "c:grouping")
            if gr is not None and GROUPING_NAMES.get(gr.get("val")):
                g["label"] += " (%s)" % GROUPING_NAMES[gr.get("val")]
            for ser in grp.findall(q("c", "ser")):
                tx = fnd(ser, "c:tx")
                name = None
                if tx is not None:
                    vals = self.cache_values(tx)
                    name = vals[0] if vals else None
                    if name is None and fnd(tx, "c:v") is not None:
                        name = fnd(tx, "c:v").text
                s = {"name": name,
                     "categories": self.cache_values(fnd(ser, "c:cat"))
                     or self.cache_values(fnd(ser, "c:xVal")),
                     "values": self.cache_values(fnd(ser, "c:val"))
                     or self.cache_values(fnd(ser, "c:yVal"))}
                fill = self.describe_fill(fnd(ser, "c:spPr"))
                if fill and fill.get("color"):
                    s["color"] = fill["color"]
                else:
                    line = self.describe_line(fnd(ser, "c:spPr"))
                    if line and line.get("color"):
                        s["color"] = line["color"]
                pts = {}
                for dpt in ser.findall(q("c", "dPt")):
                    idx = fnd(dpt, "c:idx")
                    f = self.describe_fill(fnd(dpt, "c:spPr"))
                    if idx is not None and f and f.get("color"):
                        pts[idx.get("val")] = f["color"]
                if pts:
                    s["point_colors"] = pts
                g["series"].append(s)
            out["groups"].append(g)
        return out

    def parse_chartex(self, part):
        root = self.pkg.xml(part)
        if root is None:
            return None
        out = {"source": part, "title": None, "groups": []}
        title = next(root.iter(q("cx", "title")), None)
        out["title"] = self.rich_text(title)
        data = {}
        for d in root.iter(q("cx", "data")):
            cats, vals = None, None
            for dim in d:
                pts = {}
                for pt in dim.iter(q("cx", "pt")):
                    pts[int(pt.get("idx", "0"))] = pt.text
                lst = [pts.get(i) for i in range(max(pts) + 1)] if pts else []
                if local(dim) == "strDim":
                    cats = lst
                elif local(dim) == "numDim":
                    try:
                        vals = [float(v) if v is not None else None for v in lst]
                    except ValueError:
                        vals = lst
            data[d.get("id")] = (cats, vals)
        g = {"type": "chartex", "label": "Diagramm (neuer Typ)", "series": []}
        for ser in root.iter(q("cx", "series")):
            g["label"] = "Diagramm „%s“" % ser.get("layoutId", "?")
            did = fnd(ser, "cx:dataId")
            cats, vals = data.get(did.get("val") if did is not None else None, (None, None))
            name = next((v.text for v in ser.iter(q("cx", "v"))), None)
            g["series"].append({"name": name, "categories": cats, "values": vals})
        out["groups"].append(g)
        return out

    # ---- SmartArt ----------------------------------------------------------
    def parse_smartart(self, part):
        root = self.pkg.xml(part)
        if root is None:
            self.warn("SmartArt-Daten „%s“ nicht lesbar." % part)
            return []
        pts = OrderedDict()
        doc = None
        for pt in fnd(root, "dgm:ptLst") if fnd(root, "dgm:ptLst") is not None else []:
            typ = pt.get("type", "node")
            mid = pt.get("modelId")
            if typ == "doc":
                doc = mid
            if typ in ("node", "doc", "asst"):
                t = fnd(pt, "dgm:t")
                lines = []
                if t is not None:
                    for p in t.findall(q("a", "p")):
                        s = "".join((x.text or "") for x in p.iter(q("a", "t"))).strip()
                        if s:
                            lines.append(s)
                pts[mid] = " / ".join(lines)
        children = {}
        cl = fnd(root, "dgm:cxnLst")
        for cx in (cl if cl is not None else []):
            if cx.get("type", "parOf") != "parOf":
                continue
            src, dst = cx.get("srcId"), cx.get("destId")
            if src in pts and dst in pts:
                try:
                    order = int(cx.get("srcOrd", "0"))
                except ValueError:
                    order = 0
                children.setdefault(src, []).append((order, dst))

        def build(mid, seen):
            nodes = []
            for _, cid in sorted(children.get(mid, [])):
                if cid in seen:
                    continue
                seen.add(cid)
                sub = build(cid, seen)
                if pts.get(cid):
                    nodes.append({"text": pts[cid], "children": sub})
                else:
                    nodes.extend(sub)
            return nodes

        if doc is None:
            return [{"text": t, "children": []} for t in pts.values() if t]
        tree = build(doc, {doc})
        if not tree:
            tree = [{"text": t, "children": []} for m, t in pts.items() if t and m != doc]
        return tree

    # ---- Hintergrund und Notizen ------------------------------------------
    def background(self):
        for part, root, label in ((self.part, self.root, "Folie"),
                                  (self.layout_part, self.layout, "Layout"),
                                  (self.master_part, self.master, "Master")):
            bg = fnd(root, "p:cSld", "p:bg")
            if bg is None:
                continue
            bgpr = fnd(bg, "p:bgPr")
            if bgpr is not None:
                fill = self.describe_fill(bgpr, part=part)
            else:
                ref = fnd(bg, "p:bgRef")
                col = self.colors.color(ref) if ref is not None else None
                fill = {"type": "solid", "color": col} if col else None
            if fill:
                fill["from"] = label
                return fill
        return None

    def notes(self):
        part = self.pkg.rel_target(self.part, "notesSlide")
        root = self.pkg.xml(part)
        tree = fnd(root, "p:cSld", "p:spTree")
        if tree is None:
            return []
        for sp in tree.iter(q("p", "sp")):
            ph = fnd(sp, "p:nvSpPr", "p:nvPr", "p:ph")
            if ph is not None and ph.get("type") == "body":
                paras, _, _, _ = self.parse_paragraphs(fnd(sp, "p:txBody"), [], part=part)
                return paras
        return []

    # ---- Gesamte Folie -----------------------------------------------------
    def decor_from(self, label, part, root):
        """Sichtbare Nicht-Platzhalter-Elemente aus Layout bzw. Master (Logos,
        Balken, Bilder), die auf der Folie mit erscheinen."""
        tree = fnd(root, "p:cSld", "p:spTree")
        if tree is None:
            return []
        out = []
        saved = (self.cur_part, self.media_prefix, self.decor_mode)
        try:
            self.cur_part, self.decor_mode = part, True
            self.media_prefix = label.lower()
            for e in self.parse_tree(tree, identity):
                e = prune(e)
                if e and on_slide(e, self.ex.cx, self.ex.cy):
                    e["from"] = label
                    out.append(e)
        finally:
            self.cur_part, self.media_prefix, self.decor_mode = saved
        return reading_order(out, self.ex.cy)

    def decor(self):
        """Liefert {'Master': {...}, 'Layout': {...}} mit Elementen oder Verweis."""
        result = {}
        show_master = self.root.get("showMasterSp") not in ("0", "false") and \
            (self.layout is None or self.layout.get("showMasterSp") not in ("0", "false"))
        for label, part, root, active in (("Master", self.master_part, self.master, show_master),
                                          ("Layout", self.layout_part, self.layout, True)):
            if root is None or not active:
                continue
            key = (label, part)
            if key in self.ex.decor_seen:
                if self.ex.decor_seen[key] is not None:
                    result[label] = {"same_as_slide": self.ex.decor_seen[key]}
                continue
            try:
                els = self.decor_from(label, part, root)
            except Exception as exc:
                self.warn("%s-Grafik nicht lesbar (%s)." % (label, exc))
                els = []
            self.ex.decor_seen[key] = self.num if els else None
            if els:
                result[label] = {"elements": els}
        return result

    def read(self):
        tree = fnd(self.root, "p:cSld", "p:spTree")
        elements = self.parse_tree(tree, identity) if tree is not None else []
        elements = [e for e in (prune(e) for e in elements) if e]
        for e in elements:
            if not on_slide(e, self.ex.cx, self.ex.cy):
                e["off_slide"] = True
        elements = nest_contained(elements, self.ex.cx, self.ex.cy)
        elements = reading_order(elements, self.ex.cy, titles_first=True)
        title = None
        for e in iter_elements(elements):
            if e["kind"] == "title" and e.get("paragraphs"):
                title = " ".join(p["text"] for p in e["paragraphs"])
                title = re.sub(r"\*\*|<br>", " ", title)
                title = re.sub(r"\s+", " ", title).strip()
                break
        cs = fnd(self.layout, "p:cSld")
        layout_name = cs.get("name") if cs is not None else None
        notes = []
        try:
            notes = self.notes()
        except Exception as exc:
            self.warn("Notizen nicht lesbar (%s)." % exc)
        bg = None
        try:
            bg = self.background()
        except Exception as exc:
            self.warn("Hintergrund nicht lesbar (%s)." % exc)
        return {"number": self.num, "title": title, "layout": layout_name,
                "hidden": self.root.get("show") in ("0", "false"),
                "background": bg, "layout_graphics": self.decor(),
                "elements": elements, "notes": notes,
                "warnings": self.warnings}


def on_slide(e, slide_w, slide_h):
    """False, wenn das Element vollständig außerhalb der Folie liegt."""
    b = e.get("_box")
    if not b:
        return True
    return not (b[0] + b[2] <= 0 or b[1] + b[3] <= 0 or b[0] >= slide_w or b[1] >= slide_h)


def iter_elements(elements):
    for e in elements:
        yield e
        for key in ("contains", "children"):
            for sub in iter_elements(e.get(key, [])):
                yield sub


def nest_contained(elements, slide_w, slide_h):
    """Elemente, die vollständig innerhalb einer sichtbaren Form liegen (z. B. Text
    in einer Karte), dieser Form als 'contains' unterordnen."""
    tol_x, tol_y = slide_w * 0.01, slide_h * 0.01
    slide_area = float(slide_w) * slide_h

    def area(e):
        b = e["_box"]
        return max(0.0, b[2]) * max(0.0, b[3])

    def inside(inner, outer):
        i, o = inner["_box"], outer["_box"]
        return (i[0] >= o[0] - tol_x and i[1] >= o[1] - tol_y and
                i[0] + i[2] <= o[0] + o[2] + tol_x and i[1] + i[3] <= o[1] + o[3] + tol_y)

    order = {id(e): n for n, e in enumerate(elements)}
    cands = [e for e in elements
             if e.get("_box") and e["kind"] in ("shape", "textbox", "body")
             and not e.get("rotation")
             and (is_visible_fill(e.get("fill")) or is_visible_fill(e.get("line")))
             and 0 < area(e) < 0.85 * slide_area]
    parent = {}
    for e in elements:
        if not e.get("_box") or e["kind"] == "title":
            continue
        best = None
        for c in cands:
            if c is e or not inside(e, c):
                continue
            ac, ae = area(c), area(e)
            bigger = ac > ae * 1.02
            same_but_below = abs(ac - ae) <= ae * 0.02 and order[id(c)] < order[id(e)] \
                and not c.get("paragraphs")
            if not (bigger or same_but_below):
                continue
            if best is None or area(c) < area(best):
                best = c
        if best is not None:
            parent[id(e)] = best
    # Zyklen ausschließen (sollte durch die Flächenregel nicht vorkommen)
    top = []
    for e in elements:
        p = parent.get(id(e))
        seen = {id(e)}
        while p is not None and id(p) not in seen:
            seen.add(id(p))
            p = parent.get(id(p))
        if p is not None:  # Zyklus
            parent.pop(id(e), None)
    for e in elements:
        p = parent.get(id(e))
        if p is None:
            top.append(e)
        else:
            p.setdefault("contains", []).append(e)
    return top


def is_visible_fill(f):
    return bool(f) and f.get("type") not in ("none", "group")


def prune(e):
    """Unsichtbare, leere Elemente entfernen; Gruppen rekursiv."""
    if e.get("kind") == "group":
        kids = [k for k in (prune(c) for c in e.get("children", [])) if k]
        if not kids:
            return None
        e["children"] = kids
        return e
    if e.get("kind") in ("shape", "textbox", "body", "title", "subtitle", "footer",
                         "picture_placeholder"):
        if not e.get("paragraphs") and not is_visible_fill(e.get("fill")) and \
                not is_visible_fill(e.get("line")):
            return None
    if e.get("kind") == "connector" and not is_visible_fill(e.get("line")):
        return None
    return e


def reading_order(elements, slide_h, titles_first=False):
    tol = slide_h * 0.03
    titles = [e for e in elements if titles_first and e["kind"] == "title"]
    rest = [e for e in elements if e not in titles]
    with_pos = [e for e in rest if e.get("_box")]
    without = [e for e in rest if not e.get("_box")]
    with_pos.sort(key=lambda e: (e["_box"][1], e["_box"][0]))
    rows = []
    for e in with_pos:
        if rows and e["_box"][1] - rows[-1][0] <= tol:
            rows[-1][1].append(e)
        else:
            rows.append([e["_box"][1], [e]])
    ordered = []
    for _, row in rows:
        ordered.extend(sorted(row, key=lambda e: e["_box"][0]))
    for e in ordered + without:
        for key in ("children", "contains"):
            if e.get(key):
                e[key] = reading_order(e[key], slide_h)
    return titles + ordered + without


# --------------------------------------------------------------------------
# Markdown-Ausgabe
# --------------------------------------------------------------------------

KIND_LABEL = {
    "title": "Titel", "subtitle": "Untertitel", "body": "Textplatzhalter",
    "textbox": "Textfeld", "footer": "Fußzeile", "picture": "Bild",
    "picture_placeholder": "Bildplatzhalter", "table": "Tabelle",
    "chart": "Diagramm", "smartart": "SmartArt", "group": "Gruppe",
    "connector": "Linie/Verbinder", "ole": "Eingebettetes Objekt",
    "media": "Medium", "ink": "Freihand", "unknown_graphic": "Unbekannte Grafik",
}


def fmt_pos(pos):
    if not pos:
        return None
    return "`x%s y%s w%s h%s`" % (num(pos["x"]), num(pos["y"]), num(pos["w"]), num(pos["h"]))


def fmt_fill(f):
    if not f or f.get("type") in ("none", "group"):
        return None
    t = f["type"]
    if t == "solid":
        return "Füllung %s" % fmt_color(f.get("color"))
    if t == "gradient":
        cols = " → ".join(fmt_color(s["color"]) for s in f.get("stops", []))
        ang = " %s°" % num(f["angle"]) if f.get("angle") is not None else ""
        return "Füllung Verlauf%s %s" % (ang, cols)
    if t == "image":
        img = f.get("image") or {}
        return "Bildfüllung %s" % (img.get("file") or "")
    if t == "pattern":
        return "Füllung Muster %s" % fmt_color(f.get("color"))
    return None


def fmt_line(ln):
    if not ln or ln.get("type") == "none":
        return None
    s = "Linie %s" % fmt_color(ln.get("color"))
    if ln.get("width_pt"):
        s += " %s pt" % num(round(ln["width_pt"], 2))
    if ln.get("dash"):
        s += " %s" % ln["dash"]
    return s


def fmt_sizes(sizes):
    if not sizes:
        return None
    if len(sizes) == 1:
        return "%s pt" % num(sizes[0])
    if len(sizes) <= 3:
        return "/".join(num(s) for s in sizes) + " pt"
    return "%s–%s pt" % (num(sizes[0]), num(sizes[-1]))


def image_md(img, alt="Bild"):
    if not img:
        return "(Bilddatei nicht gefunden)"
    if img.get("external"):
        return "(externes Bild, verlinkt: %s)" % img["external"]
    s = "![%s](%s)" % (alt, img["file"])
    if img.get("legacy_vector"):
        s += " – Vektorgrafik (EMF/WMF) – nicht direkt im Browser darstellbar"
    return s


def element_md(e):
    kind = e["kind"]
    label = KIND_LABEL.get(kind, kind)
    if kind == "shape":
        geom = e.get("geometry")
        label = "Form" + (" (%s)" % geom if geom and geom != "rect" else "")
    elif kind in ("body", "textbox") and e.get("geometry") not in (None, "rect"):
        label += " (%s)" % e["geometry"]
    elif kind == "connector" and e.get("geometry"):
        label += " (%s)" % e["geometry"]
    elif kind == "ole" and e.get("prog_id"):
        label += " (%s)" % e["prog_id"]
    elif kind == "media":
        label = e.get("media_type", "Medium")
    elif kind == "group":
        n_ch = len(e.get("children", []))
        label += " (%d %s)" % (n_ch, "Element" if n_ch == 1 else "Elemente")
    elif kind == "table" and e.get("table"):
        rows = e["table"]["rows"]
        label += " (%d × %d)" % (len(rows), max((len(r) for r in rows), default=0))
    head = ["**%s**" % label]
    pos = fmt_pos(e.get("pos"))
    if pos:
        head.append(pos + (" (vom Layout)" if e.get("pos_inherited") else ""))
    if e.get("off_slide"):
        head.append("außerhalb der Folie (nicht sichtbar)")
    if e.get("rotation"):
        head.append("gedreht %s°" % num(e["rotation"]))
    for part in (fmt_fill(e.get("fill")), fmt_line(e.get("line")),
                 fmt_sizes(e.get("font_sizes_pt"))):
        if part:
            head.append(part)
    if e.get("text_color"):
        head.append("Schrift %s" % fmt_color(e["text_color"]))
    if e.get("arrows"):
        head.append("Pfeil: " + ", ".join(e["arrows"]))
    lines = [" · ".join(head)]

    if kind == "title" and e.get("paragraphs"):
        lines.append(" ".join(p["text"] for p in e["paragraphs"]).replace("**", ""))
    elif e.get("paragraphs"):
        for p in e["paragraphs"]:
            indent = "  " * p["level"]
            if p["bullet"] == "num":
                lines.append(indent + "1. " + p["text"])
            elif p["bullet"]:
                lines.append(indent + "- " + p["text"])
            else:
                lines.append(indent + p["text"])
    if kind in ("picture", "ole", "media"):
        if e.get("image_svg"):
            lines.append(image_md(e["image_svg"], "Bild (SVG)"))
            if e.get("image"):
                lines.append("Ersatzbild: " + image_md(e["image"]))
        elif e.get("image") or kind == "picture":
            lines.append(image_md(e.get("image")))
        if e.get("alt"):
            lines.append("Alt-Text: %s" % e["alt"])
    if kind == "table" and e.get("table"):
        lines.extend(table_md(e["table"]))
    if kind == "chart":
        lines.extend(chart_md(e.get("chart")))
    if kind == "smartart":
        sm = e.get("smartart") or []
        if not sm:
            lines.append("(kein Text gefunden)")
        lines.extend(smartart_md(sm, 0))
    for key in ("children", "contains"):
        for c in e.get(key, []):
            lines.append(">")
            lines.extend("> " + ln if ln else ">" for ln in element_md(c))
    return lines


def decor_md(e):
    """Kompakte Einzeile für Layout-/Master-Grafik (Gruppen werden aufgelöst)."""
    out = []
    if e.get("children"):
        for c in e["children"]:
            c.setdefault("from", e.get("from"))
            out.extend(decor_md(c))
        return out
    head = element_md(dict(e, children=[], contains=[], paragraphs=None))[0]
    text = " / ".join(p["text"] for p in e.get("paragraphs") or [])
    if text:
        head += " — „%s“" % (text if len(text) <= 120 else text[:117] + "…")
    if e.get("image") or e.get("image_svg"):
        head += " " + image_md(e.get("image_svg") or e["image"])
    out.append("- %s: %s" % (e.get("from", "Layout"), head))
    for c in e.get("contains", []):
        c.setdefault("from", e.get("from"))
        out.extend(decor_md(c))
    return out


def table_md(tbl):
    rows = tbl["rows"]
    if not rows:
        return ["(leere Tabelle)"]
    ncols = max(len(r) for r in rows)
    out = []

    def cell_txt(c):
        if c.get("merged"):
            return ""
        t = md_cell(c.get("text", ""))
        if c.get("colspan"):
            t += " ⟨über %d Spalten⟩" % c["colspan"]
        if c.get("rowspan"):
            t += " ⟨über %d Zeilen⟩" % c["rowspan"]
        return t

    for i, r in enumerate(rows):
        cells = [cell_txt(c) for c in r] + [""] * (ncols - len(r))
        out.append("| " + " | ".join(cells) + " |")
        if i == 0:
            out.append("|" + "---|" * ncols)
    # Farben kompakt zusammenfassen
    def summary(rws):
        fills = Counter(fmt_color(c["fill"]) for r in rws for c in r if c.get("fill"))
        texts = Counter(fmt_color(c["text_color"]) for r in rws for c in r if c.get("text_color"))
        sizes = sorted({s for r in rws for c in r for s in c.get("font_sizes_pt", [])})
        parts = []
        if fills:
            parts.append("Füllung " + " / ".join(k for k, _ in fills.most_common(3)))
        if texts:
            parts.append("Schrift " + " / ".join(k for k, _ in texts.most_common(2)))
        if sizes:
            parts.append(fmt_sizes(sizes))
        return ", ".join(parts)
    info = []
    h = summary(rows[:1])
    b = summary(rows[1:])
    if h:
        info.append("Kopfzeile: " + h)
    if b:
        info.append("Zeilen: " + b)
    if tbl.get("style_id"):
        if tbl.get("style_resolved"):
            info.append("Formatvorlage „%s“ berücksichtigt" % (tbl.get("style_name") or tbl["style_id"]))
        else:
            info.append("Formatvorlage %s nicht auflösbar – Farben ggf. unvollständig"
                        % tbl["style_id"])
    if info:
        out.append("")
        out.append("Tabellenformat: " + " · ".join(info))
    return out


def chart_md(ch):
    if not ch:
        return ["(Diagrammdaten nicht lesbar)"]
    out = []
    if ch.get("title"):
        out.append("Diagrammtitel: %s" % ch["title"])
    for g in ch.get("groups", []):
        out.append("Typ: %s" % g["label"])
        series = g.get("series", [])
        if not series:
            continue
        if g["type"] in ("scatterChart", "bubbleChart"):
            for s in series:
                pairs = ", ".join("(%s; %s)" % (num(x), num(y)) for x, y in
                                  zip(s.get("categories") or [], s.get("values") or []))
                out.append("- %s: %s" % (s.get("name") or "Serie", pairs))
            continue
        cats = None
        for s in series:
            if s.get("categories"):
                cats = s["categories"]
                break
        n = max([len(cats or [])] + [len(s.get("values") or []) for s in series])
        cats = list(cats or []) + [None] * n
        out.append("")
        out.append("| Kategorie | " + " | ".join(md_cell(s.get("name") or "Serie %d" % (i + 1))
                                                for i, s in enumerate(series)) + " |")
        out.append("|" + "---|" * (len(series) + 1))
        for i in range(n):
            row = [md_cell(num(cats[i]) if cats[i] is not None else str(i + 1))]
            for s in series:
                vals = s.get("values") or []
                row.append(num(vals[i]) if i < len(vals) and vals[i] is not None else "")
            out.append("| " + " | ".join(row) + " |")
        cols = ["%s %s" % (s.get("name") or "Serie", fmt_color(s["color"]))
                for s in series if s.get("color")]
        if cols:
            out.append("")
            out.append("Serienfarben: " + ", ".join(cols))
        for s in series:
            if s.get("point_colors"):
                pc = ", ".join("%s %s" % (num(cats[int(k)]) if int(k) < len(cats) and
                                          cats[int(k)] is not None else k, fmt_color(v))
                               for k, v in sorted(s["point_colors"].items(),
                                                  key=lambda kv: int(kv[0])))
                out.append("Punktfarben (%s): %s" % (s.get("name") or "Serie", pc))
    return out


def smartart_md(nodes, depth):
    out = []
    for n in nodes:
        out.append("  " * depth + "- " + n["text"])
        out.extend(smartart_md(n.get("children", []), depth + 1))
    return out


def build_markdown(ex, slides, selection_spec, render_info):
    t = ex.theme
    w_px, h_px = round(ex.cx / EMU_PER_PX), round(ex.cy / EMU_PER_PX)
    lines = ["# %s" % ex.path.name, ""]
    lines.append("- **Folienformat:** %d × %d px (%s) · %.2f × %.2f cm"
                 % (w_px, h_px, ratio_label(ex.cx, ex.cy),
                    ex.cx / EMU_PER_CM, ex.cy / EMU_PER_CM))
    sel = "alle" if not selection_spec else selection_spec
    lines.append("- **Folien:** %d in der Datei · Auswahl: %s · ausgegeben: %d"
                 % (ex.total, sel, len(slides)))
    if ex.skipped_hidden:
        lines.append("- **Ausgeblendete Folien übersprungen:** %s (mit --include-hidden ausgeben)"
                     % ", ".join(str(n) for n in ex.skipped_hidden))
    if t.colors:
        lines.append("- **Theme-Farben%s:** %s" % (
            " („%s“)" % t.name if t.name else "",
            " · ".join("%s #%s" % (k, t.colors[k]) for k in SCHEME_KEYS
                       if k in t.colors and k != "folHlink")))
    else:
        lines.append("- **Theme-Farben:** keine gefunden")
    lines.append("- **Theme-Schriften:** Überschriften „%s“ · Text „%s“"
                 % (t.major or "?", t.minor or "?"))
    if render_info:
        lines.append("- **Vorschaubilder:** " + ", ".join(render_info))
    lines.append("")
    lines.append("> Lesehilfe: `x y w h` = linke Kante, obere Kante, Breite, Höhe in % der "
                 "Folienbreite bzw. -höhe. Elemente stehen in Lesereihenfolge (oben→unten, "
                 "links→rechts). Farben: Hex-Wert, in Klammern ggf. die Theme-Farbe. "
                 "Gruppeninhalte und Elemente, die innerhalb einer Form liegen (z. B. Text "
                 "in einer Karte), sind als Zitatblock (>) darunter eingerückt.")
    for s in slides:
        lines.append("")
        lines.append("---")
        lines.append("")
        title = s["title"] or "(ohne Titel)"
        lines.append("## Folie %d — %s%s" % (s["number"], title,
                                             " (ausgeblendet)" if s["hidden"] else ""))
        meta = []
        if s.get("layout"):
            meta.append("Layout: „%s“" % s["layout"])
        bg = s.get("background")
        if bg:
            desc = fmt_fill(bg) or "keiner"
            meta.append("Hintergrund: %s%s" % (desc.replace("Füllung ", ""),
                                               "" if bg.get("from") == "Folie"
                                               else " (aus %s)" % bg.get("from")))
        if meta:
            lines.append(" · ".join(meta))
        lg = s.get("layout_graphics") or {}
        refs = ["%s wie Folie %d" % (k, v["same_as_slide"]) for k, v in lg.items()
                if v.get("same_as_slide")]
        new = [e for v in lg.values() for e in v.get("elements", [])]
        if new:
            lines.append("")
            lines.append("Grafik aus Layout/Master (liegt hinter den Folieninhalten)%s:"
                         % (" – " + ", ".join(refs) if refs else ""))
            for e in new:
                lines.extend(decor_md(e))
        elif refs:
            lines.append("Grafik aus Layout/Master: " + ", ".join(refs))
        if not s["elements"]:
            lines.append("")
            lines.append("(keine Inhalte)")
        for e in s["elements"]:
            lines.append("")
            lines.extend(element_md(e))
        if s.get("notes"):
            lines.append("")
            lines.append("> Notizen:")
            for p in s["notes"]:
                pre = "  " * p["level"] + ("- " if p["bullet"] else "")
                for i, part in enumerate(re.split(r"(?:<br>)+", p["text"])):
                    lines.append("> " + (pre if i == 0 else "") + part.strip())
        if s.get("warnings"):
            lines.append("")
            for w in s["warnings"]:
                lines.append("_Warnung: %s_" % w)
    other = [w for w in ex.warnings
             if not any(w in s.get("warnings", []) for s in slides)]
    if other:
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## Warnungen")
        lines.extend("- " + w for w in other)
    return "\n".join(lines) + "\n"


def ratio_label(cx, cy):
    r = cx / float(cy) if cy else 0
    for name, val in (("16:9", 16 / 9.0), ("4:3", 4 / 3.0), ("16:10", 1.6),
                      ("A4 quer", 297 / 210.0), ("1:1", 1.0), ("A4 hoch", 210 / 297.0)):
        if abs(r - val) < 0.01:
            return name
    return "%.2f:1" % r


def clean_for_json(obj):
    if isinstance(obj, dict):
        return {k: clean_for_json(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [clean_for_json(v) for v in obj]
    return obj


# --------------------------------------------------------------------------
# Vorschaubilder (best effort)
# --------------------------------------------------------------------------

RENDER_HINT = ("Tipp: Exportieren Sie die Folien in PowerPoint als PNG "
               "(Datei → Exportieren) und legen Sie sie in input/ ab.")


def find_soffice():
    cands = [shutil.which("soffice"), shutil.which("libreoffice"),
             "/Applications/LibreOffice.app/Contents/MacOS/soffice",
             r"C:\Program Files\LibreOffice\program\soffice.exe",
             r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"]
    for c in cands:
        if c and os.path.isfile(c):
            return c
    return None


def _run(cmd, timeout):
    """Externes Werkzeug starten; bei Zeitüberschreitung samt Kindprozessen beenden.
    Es werden nie PowerPoint oder Keynote gestartet (kein 'open', kein AppleScript)."""
    kw = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL,
          "stdin": subprocess.DEVNULL}
    if os.name == "posix":
        kw["start_new_session"] = True      # eigene Prozessgruppe -> gemeinsam beenden
    try:
        proc = subprocess.Popen(cmd, **kw)
    except OSError:
        return False
    try:
        return proc.wait(timeout=timeout) == 0
    except subprocess.TimeoutExpired:
        try:
            if os.name == "posix":
                import signal
                os.killpg(proc.pid, signal.SIGKILL)
            else:
                proc.kill()
        except OSError:
            pass
        try:
            proc.wait(timeout=5)
        except subprocess.SubprocessError:
            pass
        return False


def image_size(data):
    """(breite, höhe) aus PNG-/JPEG-Kopfdaten, sonst None."""
    try:
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
        if data[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    i += 1
                    continue
                marker = data[i + 1]
                if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7 or marker == 0xFF:
                    i += 1 if marker == 0xFF else 2
                    continue
                seg = int.from_bytes(data[i + 2:i + 4], "big")
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                              0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    return (int.from_bytes(data[i + 7:i + 9], "big"),
                            int.from_bytes(data[i + 5:i + 7], "big"))
                i += 2 + seg
    except (IndexError, ValueError):
        pass
    return None


def thumbnail_reliable(data, slide_ratio):
    """Eingebettetes Vorschaubild nur akzeptieren, wenn Seitenverhältnis passt und es
    nicht (nahezu) einfarbig ist. Einfarbigkeit wird über die Kompressionsrate
    geschätzt (reine Standardbibliothek, keine Pixel-Dekodierung)."""
    size = image_size(data)
    if not size or not size[0] or not size[1] or not slide_ratio:
        return False
    if abs(size[0] / float(size[1]) - slide_ratio) / slide_ratio > 0.05:
        return False
    return len(data) / float(size[0] * size[1]) >= 0.03   # Bytes pro Pixel


def render_previews(pptx, out_dir, visible_numbers, total, slide_ratio=None):
    """Gibt (liste relativer pfade, meldungen) zurück; wirft nie."""
    rdir = Path(out_dir) / "render"
    msgs = []
    files = []
    try:
        rdir.mkdir(parents=True, exist_ok=True)
        soffice = find_soffice()
        pdf = None
        if soffice:
            with tempfile.TemporaryDirectory() as prof:
                cmd = [soffice, "-env:UserInstallation=" + Path(prof).as_uri(),
                       "--headless", "--convert-to", "pdf", "--outdir", str(rdir), str(pptx)]
                _run(cmd, 300)
            cand = rdir / (Path(pptx).stem + ".pdf")
            if cand.is_file():
                pdf = cand
                files.append("render/" + cand.name)
            else:
                msgs.append("LibreOffice gefunden, PDF-Export fehlgeschlagen.")
        if pdf:
            pdftoppm = shutil.which("pdftoppm")
            if pdftoppm and _run([pdftoppm, "-png", "-scale-to", "1600", str(pdf),
                                  str(rdir / "seite")], 300):
                pages = sorted(rdir.glob("seite-*.png"))
                # Seiten den Foliennummern zuordnen (LibreOffice lässt ausgeblendete aus)
                if len(pages) == len(visible_numbers):
                    mapping = visible_numbers
                elif len(pages) == total:
                    mapping = list(range(1, total + 1))
                else:
                    mapping = None
                for i, pg in enumerate(pages):
                    if mapping:
                        dest = rdir / ("folie%02d.png" % mapping[i])
                        pg.replace(dest)
                        files.append("render/" + dest.name)
                    else:
                        files.append("render/" + pg.name)
                return files, msgs
            if sys.platform == "darwin" and shutil.which("sips"):
                dest = rdir / "seite-1.png"
                if _run(["sips", "-s", "format", "png", str(pdf), "--out", str(dest)], 120) \
                        and dest.is_file():
                    files.append("render/" + dest.name)
                    msgs.append("Nur erste Seite als PNG (pdftoppm fehlt); alle Folien im PDF.")
                    return files, msgs
            msgs.append("PDF erzeugt, PNG-Umwandlung nicht möglich.")
            return files, msgs
        if sys.platform == "darwin" and shutil.which("qlmanage"):
            _run(["qlmanage", "-t", "-s", "1600", "-o", str(rdir), str(pptx)], 20)
            produced = rdir / (Path(pptx).name + ".png")
            if produced.is_file():
                dest = rdir / "vorschau-folie01.png"
                produced.replace(dest)
                files.append("render/" + dest.name)
                msgs.append("Nur Quick-Look-Vorschau der ersten Folie (LibreOffice nicht installiert).")
                return files, msgs
        # Letzter Ausweg (alle Systeme): in der .pptx eingebettetes Vorschaubild
        with zipfile.ZipFile(str(pptx)) as zf:
            names = {n.lower(): n for n in zf.namelist()}
            for cand in ("docprops/thumbnail.jpeg", "docprops/thumbnail.jpg",
                         "docprops/thumbnail.png"):
                if cand in names:
                    data = zf.read(names[cand])
                    if not thumbnail_reliable(data, slide_ratio):
                        msgs.append("kein verlässliches Vorschaubild (eingebettetes Bild passt "
                                    "nicht zum Folienformat oder ist leer).")
                        break
                    dest = rdir / ("vorschau-eingebettet" + posixpath.splitext(cand)[1])
                    dest.write_bytes(data)
                    files.append("render/" + dest.name)
                    msgs.append("Nur eingebettetes Mini-Vorschaubild der ersten Folie "
                                "(LibreOffice nicht installiert).")
                    return files, msgs
        if not any(m.startswith("kein verlässliches") for m in msgs):
            msgs.append("kein verlässliches Vorschaubild (weder LibreOffice noch "
                        "Quick Look nutzbar).")
    except Exception as exc:  # niemals abbrechen
        msgs.append("Vorschau fehlgeschlagen (%s)." % exc)
    if not files:
        try:
            if rdir.is_dir() and not any(rdir.iterdir()):
                rdir.rmdir()
        except OSError:
            pass
    return files, msgs


# --------------------------------------------------------------------------
# Kommandozeile
# --------------------------------------------------------------------------

def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(
        description="PowerPoint (.pptx) auslesen und als slides.md/slides.json "
                    "für den HTML-Nachbau aufbereiten (nur Standardbibliothek).")
    ap.add_argument("pptx", help="Pfad zur .pptx-Datei")
    ap.add_argument("ausgabe", help="Ausgabeordner (wird angelegt)")
    ap.add_argument("--slides", help="Folienauswahl, z. B. 1,3-5")
    ap.add_argument("--render", action="store_true",
                    help="Vorschaubilder nach <ausgabe>/render/ (best effort)")
    ap.add_argument("--include-hidden", "--hidden", action="store_true",
                    dest="include_hidden", help="Ausgeblendete Folien mit ausgeben")
    args = ap.parse_args(argv)

    src = Path(args.pptx).expanduser()
    if not src.is_file():
        print("Fehler: Datei nicht gefunden: %s" % src, file=sys.stderr)
        return 2
    if not zipfile.is_zipfile(str(src)):
        print("Fehler: Keine .pptx-Datei (kein gültiges ZIP-Archiv). Alte .ppt-Dateien "
              "bitte in PowerPoint als .pptx speichern.", file=sys.stderr)
        return 2
    out = Path(args.ausgabe).expanduser()
    out.mkdir(parents=True, exist_ok=True)

    ex = Extractor(src, out, include_hidden=args.include_hidden)
    try:
        ex.load_presentation()
    except Exception as exc:
        print("Fehler: %s" % exc, file=sys.stderr)
        return 2
    selection = None
    if args.slides:
        selection, bad = parse_slide_spec(args.slides, len(ex.slide_parts))
        if bad:
            ex.global_warn("Ungültige Folienangaben ignoriert: %s (Datei hat %d Folien)"
                           % (", ".join(bad), len(ex.slide_parts)))
        if not selection:
            print("Fehler: Keine gültigen Folien in --slides %s (Datei hat %d Folien)."
                  % (args.slides, len(ex.slide_parts)), file=sys.stderr)
            return 2
    slides = ex.run(selection)

    render_files, render_msgs = [], []
    if args.render:
        visible = []
        for i, part in enumerate(ex.slide_parts, 1):
            root = ex.pkg.xml(part)
            if root is not None and root.get("show") not in ("0", "false"):
                visible.append(i)
        render_files, render_msgs = render_previews(src, out, visible, ex.total,
                                                    ex.cx / float(ex.cy) if ex.cy else None)

    md = build_markdown(ex, slides, args.slides, render_files)
    (out / "slides.md").write_text(md, encoding="utf-8")
    data = {
        "file": src.name,
        "slide_size": {"width_emu": ex.cx, "height_emu": ex.cy,
                       "width_px": round(ex.cx / EMU_PER_PX),
                       "height_px": round(ex.cy / EMU_PER_PX),
                       "ratio": ratio_label(ex.cx, ex.cy)},
        "theme": {"name": ex.theme.name, "colors": {k: "#" + v for k, v in ex.theme.colors.items()},
                  "fonts": {"major_latin": ex.theme.major, "minor_latin": ex.theme.minor}},
        "slide_count": ex.total,
        "selection": args.slides,
        "skipped_hidden": ex.skipped_hidden,
        "position_unit": "Prozent der Folienbreite (x, w) bzw. -höhe (y, h)",
        "render": render_files,
        "slides": clean_for_json(slides),
        "warnings": ex.warnings,
    }
    (out / "slides.json").write_text(json.dumps(data, ensure_ascii=False, indent=2),
                                     encoding="utf-8")

    print("PowerPoint-Extraktion: %s" % src.name)
    hid = (" (%d ausgeblendete übersprungen: %s)"
           % (len(ex.skipped_hidden), ", ".join(map(str, ex.skipped_hidden)))
           if ex.skipped_hidden else "")
    print("  Folien: %d in der Datei, %d ausgegeben%s" % (ex.total, len(slides), hid))
    print("  Geschrieben: %s" % (out / "slides.md"))
    print("  Geschrieben: %s" % (out / "slides.json"))
    if ex.media_count:
        print("  Bilder: %d Datei(en) in %s" % (ex.media_count, out / "media"))
    if args.render:
        if render_files:
            print("  Vorschau: %s" % ", ".join(str(out / f) for f in render_files))
        for m in render_msgs:
            print("  Hinweis: %s" % m)
        imgs = [f for f in render_files if f.endswith((".png", ".jpeg", ".jpg"))]
        if len(imgs) < len(slides):   # keine oder nur teilweise Vorschau
            print("  " + RENDER_HINT)
    if ex.warnings:
        print("  Warnungen: %d" % len(ex.warnings))
        for w in ex.warnings[:8]:
            print("    - %s" % w)
        if len(ex.warnings) > 8:
            print("    … weitere in slides.md / slides.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
