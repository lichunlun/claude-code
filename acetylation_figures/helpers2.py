"""v2 primitives for figure 1: everything is placed from reference pixels.

Coordinates are reference pixels (2576 x 1438 frame); inch = px / 192.
Built on helpers.py (same Canvas / grouping / glued connectors) and adds:
    add_freeform     closed Bezier outline through a few points, with its own
                     4 connection sites (top, left, bottom, right)
    add_path         open Bezier curve (DNA wave, arcs)
    add_text_px      text box placed so that the text *ink* lands on the
                     measured ink box of the reference
    add_nucleosome2  rounded rectangle + 2 arcs = 3 lobes, scaled to a box
    add_cross2       two thin crossing lines
    add_tbar         inhibition T: stem + perpendicular bar (two lines)
"""
import csv
import json
import math

from lxml import etree
from PIL import ImageFont
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Pt

import helpers as H
from helpers import E, add_arrow, add_box, add_line, rgb

PPI = 192.0
LINE, TEXT, RED = "404040", "1A1A1A", "9E3B2E"
NUC, NUC_EDGE, NUC_BAND, DNA = "C8BC9E", "6E6456", "6B606B", "5F5870"
FADE = 0.55  # opacity of inactivated elements (= 45 % transparency)
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def inch(px):
    return px / PPI


def load_geometry(path="figure1_geometry.csv"):
    g = {}
    for r in csv.DictReader(open(path)):
        r["px"] = tuple(int(r[k]) for k in ("px_x0", "px_y0", "px_x1", "px_y1"))
        r["fill"] = r["fill_or_style"].split(" ")[0] if r["type"] != "text" else None
        r["pt"] = float(r["pt_use"]) if r["pt_use"] else None
        g[r["id"]] = r
    return g


def load_outlines(path="figure1_outlines.json"):
    return json.load(open(path))


# ------------------------------------------------------------------ shapes
def add_shape_px(cv, kind, box, text=None, *, fill, stroke=LINE, lw=0.75, alpha=None, pt=14, bold=False,
                 italic=False, color=TEXT, text_alpha=None, name=None, adj=None, dash=None, anchor="m"):
    """Preset autoshape drawn into a pixel box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    shp = add_box(cv, inch(x0), inch(y0), inch(x1 - x0), inch(y1 - y0), text, shape=kind, fill=fill, line=stroke,
                  lw=lw, alpha=alpha, line_alpha=alpha if stroke else None, size=pt, bold=bold, italic=italic,
                  color=color, name=name, adj=adj, dash=dash, inset=(0.0, 0.0), anchor=anchor)
    if text_alpha is not None:
        for sf in shp._element.txBody.iter(qn("a:solidFill")):
            H._set_alpha(sf, text_alpha)
    return shp


def _spline(points, closed):
    """Catmull-Rom through *points* -> list of cubic Bezier segments."""
    n = len(points)
    segs = []
    last = n if closed else n - 1
    for i in range(last):
        p0 = points[(i - 1) % n] if (closed or i > 0) else points[i]
        p1, p2 = points[i], points[(i + 1) % n]
        p3 = points[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        segs.append((p1, c1, c2, p2))
    return segs


def _bez(seg, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = seg
    u = 1 - t
    return (u ** 3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t ** 3 * x3,
            u ** 3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t ** 3 * y3)


def _geom(cv, segs, closed, fill, stroke, lw, alpha, name, dash=None, site_hint=None):
    """Create a custom-geometry shape from Bezier segments given in px."""
    samples = [_bez(s, t / 12) for s in segs for t in range(13)]
    xs, ys = [p[0] for p in samples], [p[1] for p in samples]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    w, h = max(x1 - x0, 0.5), max(y1 - y0, 0.5)
    shp = cv.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(inch(x0)), E(inch(y0)), E(inch(w)), E(inch(h)))
    shp.shadow.inherit = False
    W, Hh = E(inch(w)), E(inch(h))

    def pt(p):
        return {"x": str(E(inch(p[0] - x0))), "y": str(E(inch(p[1] - y0)))}

    cg = etree.Element(qn("a:custGeom"))
    for tag in ("avLst", "gdLst", "ahLst"):
        etree.SubElement(cg, qn("a:" + tag))
    cxn = etree.SubElement(cg, qn("a:cxnLst"))
    sites = {}
    if closed:  # connection sites on the outline: top, left, bottom, right (same order as a rectangle)
        cxm, cym = (x0 + x1) / 2, (y0 + y1) / 2
        pick = {"t": min(samples, key=lambda p: (abs(p[0] - cxm) > w * 0.12, p[1])),
                "l": min(samples, key=lambda p: (abs(p[1] - cym) > h * 0.12, p[0])),
                "b": min(samples, key=lambda p: (abs(p[0] - cxm) > w * 0.12, -p[1])),
                "r": min(samples, key=lambda p: (abs(p[1] - cym) > h * 0.12, -p[0]))}
        for side, target in (site_hint or {}).items():  # put a site where the reference line really lands
            pick[side] = min(samples, key=lambda p: (p[0] - target[0]) ** 2 + (p[1] - target[1]) ** 2)
        for side, ang in (("t", 16200000), ("l", 10800000), ("b", 5400000), ("r", 0)):
            c = etree.SubElement(cxn, qn("a:cxn"), ang=str(ang))
            etree.SubElement(c, qn("a:pos"), **pt(pick[side]))
            sites[side] = (inch(pick[side][0]), inch(pick[side][1]))
    etree.SubElement(cg, qn("a:rect"), l="0", t="0", r="r", b="b")
    path = etree.SubElement(etree.SubElement(cg, qn("a:pathLst")), qn("a:path"), w=str(W), h=str(Hh))
    if not closed:
        path.set("fill", "none")
    etree.SubElement(etree.SubElement(path, qn("a:moveTo")), qn("a:pt"), **pt(segs[0][0]))
    for s in segs:
        cb = etree.SubElement(path, qn("a:cubicBezTo"))
        for p in s[1:]:
            etree.SubElement(cb, qn("a:pt"), **pt(p))
    if closed:
        etree.SubElement(path, qn("a:close"))
    spPr = shp._element.spPr
    spPr.replace(spPr.find(qn("a:prstGeom")), cg)
    if fill is None or not closed:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            H._set_alpha(spPr.find(qn("a:solidFill")), alpha)
    H._style_line(shp, stroke, lw, dash, alpha if stroke else None)
    cv.reg(shp, "free", name)
    shp.sites = sites
    return shp


def add_freeform(cv, points, *, fill, stroke=LINE, lw=0.75, alpha=None, name=None, text=None, pt=14,
                 color=TEXT, bold=False, sites=None):
    """Closed smooth outline through *points* (px).  Editable in PowerPoint
    with Edit Points; carries 4 connection sites (t, l, b, r).  *sites*
    = {'b': (x, y)} moves a site to the outline point nearest that pixel."""
    shp = _geom(cv, _spline(points, True), True, fill, stroke, lw, alpha, name, site_hint=sites)
    if text:
        H._set_text(cv, shp, text, size=pt, bold=bold, italic=False, color=color, align="c", anchor="m",
                    inset=(0.0, 0.0))
    return shp


def add_path(cv, points, *, color=LINE, lw=2.0, name=None, dash=None, segs=None):
    """Open smooth curve through *points* (px), or explicit Bezier *segs*."""
    return _geom(cv, segs or _spline(points, False), False, None, color, lw, None, name, dash)


# -------------------------------------------------------------------- text
_fonts = {}


def _font(bold, italic):
    key = "BoldItalic" if bold and italic else "Bold" if bold else "Italic" if italic else "Regular"
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(f"/usr/share/fonts/truetype/crosextra/Carlito-{key}.ttf", 400)
    return _fonts[key]


def fit_single_line(text, pt, max_px, bold=False, italic=False, floor=8.0):
    """Largest size <= pt (0.5 pt steps) at which *text* fits *max_px* on one line."""
    f = _font(bold, italic)
    while pt > floor and f.getlength(text) / 400 * pt / 72 * PPI > max_px:
        pt -= 0.5
    return pt


def add_text_px(cv, text, ink, pt, *, bold=False, italic=False, color=TEXT, name=None, alpha=None, pad=4,
                align="c"):
    """Single-line text box positioned so the glyph ink falls on the measured
    ink box *ink* = (x0, y0, x1, y1) px: horizontally centred on it, and the
    ink top of this string in Calibri lands on the measured ink top."""
    f = _font(bold, italic)
    plain = text.replace("**", "").replace("__", "")
    asc, desc = f.getmetrics()
    bb = f.getbbox(plain)
    k = pt / 72 * PPI / 400            # font units -> px
    w = f.getlength(plain) * k + 2 * pad + 8   # 8 px slack so the line can never wrap
    line_h = (asc + desc) * k
    # vertical: centre the Calibri ink box on the measured ink box
    ink_c = (ink[1] + ink[3]) / 2
    top = ink_c - (bb[1] + bb[3]) / 2 * k
    cx = (ink[0] + ink[2]) / 2
    x0 = {"c": cx - w / 2, "l": ink[0] - pad, "r": ink[2] + pad - w}[align]
    shp = cv.shapes.add_textbox(E(inch(x0)), E(inch(top)), E(inch(w)), E(inch(line_h)))
    cv.reg(shp, "rect", name or "Label")
    H._set_text(cv, shp, text, size=pt, bold=bold, italic=italic, color=color, align=align, anchor="t",
                inset=(inch(pad), 0.0))
    if alpha is not None:
        for sf in shp._element.txBody.iter(qn("a:solidFill")):
            H._set_alpha(sf, alpha)
    return shp


# ------------------------------------------------------------- composites
def add_nucleosome2(cv, box, *, name="Nucleosome"):
    """Nucleosome in side view: rounded rectangle split into 3 lobes by two
    arcs.  One function for every nucleosome; only the box changes."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cv.begin_group()
    core = add_shape_px(cv, "round", box, fill=NUC, stroke=NUC_EDGE, lw=0.75, adj=0.40, name="Nucleosome_core")
    lw = max(0.75, min(1.5, w / 70))
    for fx in (0.36, 0.66):
        xa, bulge = x0 + w * fx, w * 0.11
        add_path(cv, None, segs=[((xa, y0), (xa + bulge, y0 + h * 0.30), (xa + bulge, y0 + h * 0.70), (xa, y1))],
                 color=NUC_BAND, lw=lw, name="Nucleosome_band")
    core.group = cv.end_group(name)
    return core


def add_cross2(cv, a0, a1, b0, b1, *, name="Cross", lw=2.25):
    """Red X = two thin straight lines (sub-group)."""
    cv.begin_group()
    for p, q in ((a0, a1), (b0, b1)):
        add_line(cv, (inch(p[0]), inch(p[1])), (inch(q[0]), inch(q[1])), color=RED, lw=lw, name="Cross_line")
    return cv.end_group(name)


def P(p):
    """px point -> inch point; (shape, side) passes through."""
    return p if not isinstance(p[0], (int, float)) else (inch(p[0]), inch(p[1]))


def add_tbar(cv, src, bar0, bar1, *, color=LINE, lw=2.0, name="Inhibit", dash=None):
    """Inhibition T: stem from *src* ((shape, side) or px point) to the middle
    of the bar; bar keeps the measured centre and length but is made exactly
    perpendicular to the stem."""
    mx, my = (bar0[0] + bar1[0]) / 2, (bar0[1] + bar1[1]) / 2
    half = math.hypot(bar1[0] - bar0[0], bar1[1] - bar0[1]) / 2
    stem = add_line(cv, P(src), (inch(mx), inch(my)), color=color, lw=lw, dash=dash, name=name + "_stem")
    sx = stem.begin_x / 914400 * PPI
    sy = stem.begin_y / 914400 * PPI
    d = math.hypot(mx - sx, my - sy) or 1
    ux, uy = (mx - sx) / d, (my - sy) / d
    bar = add_line(cv, (inch(mx + uy * half), inch(my - ux * half)), (inch(mx - uy * half), inch(my + ux * half)),
                   color=color, lw=lw, name=name + "_bar")
    return stem, bar


def arrow(cv, src, dst, **kw):
    kw.setdefault("color", LINE)
    kw.setdefault("lw", 2.0)
    kw.setdefault("head_size", "lg")
    return add_arrow(cv, P(src), P(dst), **kw)


def line(cv, src, dst, **kw):
    kw.setdefault("color", LINE)
    kw.setdefault("lw", 2.0)
    return add_line(cv, P(src), P(dst), **kw)


def add_tss(cv, x, y_base, y_top, x_tip, *, lw=2.0, name="TSS"):
    """Transcription-start arrow with a free tip: a vertical line rising from
    the DNA plus a horizontal arrow, two real line shapes (kept together by
    the caller's group).  Drawn as two lines because a free-ended elbow
    connector is re-routed differently by different renderers."""
    half = lw / 72 * PPI / 2
    line(cv, (x, y_base), (x, y_top - half), lw=lw, name=name + "_riser")
    return arrow(cv, (x, y_top), (x_tip, y_top), lw=lw, name=name + "_arrow")
