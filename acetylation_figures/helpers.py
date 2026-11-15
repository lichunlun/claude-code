"""Drawing helpers for the two NSCLC acetylation figures.

Every primitive on both slides is created through this module, so the build
scripts only describe *what* goes *where*.  Nothing here inserts a picture:
all output is native PowerPoint geometry (autoshapes, text boxes, connectors,
groups).

Units: all coordinates / sizes are inches, font sizes and line widths are pt.

Core primitives
    add_box          autoshape with its own text frame
    add_label        text box, positioned by its centre, auto-sized to the text
    add_arrow        connector (straight / elbow / curved), glued to shapes
    add_inhibit_bar  inhibition "T": a stem line + a short perpendicular line
    add_nucleosome   ellipse body + a curve running through it (sub-group)
Small composites built from the primitives
    add_tag, add_cross, add_lollipop, add_cell, add_tss, add_dna
Grouping
    Canvas.begin_group() / Canvas.end_group(name)   (nestable)
"""
from __future__ import annotations

import math
import re

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Pt

EMU = 914400
FONT = "Arial"

# ---------------------------------------------------------------- palette
DARK = "333333"
WHITE = "FFFFFF"
RED = "B03A2E"
GREY = "808080"
MID = "595959"

WRITER = dict(bar="8FAADC", bg="F2F6FB", edge="4472C4")
ERASER = dict(bar="A9D18E", bg="EDF5E7", edge="70AD47")
READER = dict(bar="E8B882", bg="FDF5EB", edge="C98B42")
CHROM = dict(fill="E9ECEF", edge="808080")
CONCL = "EDE6D6"

NUC_FILL, NUC_EDGE, DNA = "D9CBA3", "8C7B4F", "4A4E69"


def E(v: float) -> int:
    """inches -> EMU"""
    return int(round(v * EMU))


def rgb(hexstr: str) -> RGBColor:
    return RGBColor.from_string(hexstr.lstrip("#").upper())


# ------------------------------------------------------- text measurement
# Liberation Sans is metric-compatible with Arial, so widths measured here
# match what PowerPoint lays out with Arial.
_FONT_FILES = {
    (False, False): ["LiberationSans-Regular.ttf", "arial.ttf", "Arial.ttf"],
    (True, False): ["LiberationSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"],
    (False, True): ["LiberationSans-Italic.ttf", "ariali.ttf", "Arial Italic.ttf"],
    (True, True): ["LiberationSans-BoldItalic.ttf", "arialbi.ttf", "Arial Bold Italic.ttf"],
}
_font_cache: dict = {}


def _pil_font(bold: bool, italic: bool):
    key = (bool(bold), bool(italic))
    if key not in _font_cache:
        font = None
        try:
            from PIL import ImageFont

            for name in _FONT_FILES[key]:
                for prefix in ("/usr/share/fonts/truetype/liberation/", ""):
                    try:
                        font = ImageFont.truetype(prefix + name, 200)
                        break
                    except OSError:
                        continue
                if font:
                    break
        except ImportError:
            pass
        _font_cache[key] = font
    return _font_cache[key]


def set_font(name: str):
    """Switch the typeface used for all text (and for text measurement).
    'Calibri' is measured with the metric-compatible Carlito."""
    global FONT
    FONT = name
    _font_cache.clear()
    if name.lower() == "calibri":
        for key, style in (((False, False), "Regular"), ((True, False), "Bold"), ((False, True), "Italic"),
                           ((True, True), "BoldItalic")):
            _FONT_FILES[key] = [f"/usr/share/fonts/truetype/crosextra/Carlito-{style}.ttf", f"Carlito-{style}.ttf",
                                {"Regular": "calibri.ttf", "Bold": "calibrib.ttf", "Italic": "calibrii.ttf",
                                 "BoldItalic": "calibriz.ttf"}[style]]


def text_width(text: str, size: float, bold=False, italic=False) -> float:
    """Width of a single line of text, in inches."""
    font = _pil_font(bold, italic)
    if font is None:  # crude fallback: average Arial glyph ~0.52 em
        return len(text) * size * (0.56 if bold else 0.52) / 72.0
    return font.getlength(text) / 200.0 * size / 72.0


LINE_FACTOR = 1.2  # line pitch / font size


def _parse_markup(s: str, bold: bool, italic: bool):
    """'**x**' toggles bold, '__x__' toggles italic, '^^x^^' is a separate
    always-bold run (emphasis that survives un-bolding the rest)
    -> [(text, bold, italic)]"""
    out, force = [], False
    for tok in re.split(r"(\*\*|__|\^\^)", s):
        if tok == "**":
            bold = not bold
        elif tok == "__":
            italic = not italic
        elif tok == "^^":
            force = not force
        elif tok:
            out.append((tok, bold or force, italic))
    return out


def _norm_paras(text):
    """text -> [(string, opts)]"""
    if text is None:
        return []
    if isinstance(text, str):
        text = text.split("\n")
    return [(p, {}) if isinstance(p, str) else (p[0], dict(p[1])) for p in text]


def wrap_lines(par: str, width: float, size: float, bold=False, italic=False):
    """Greedy word wrap.  Returns (n_lines, widest_line, widest_word)."""
    words = []
    for seg, b, i in _parse_markup(par, bold, italic):
        for w in re.findall(r"\S+|\s+", seg):
            words.append((w, text_width(w, size, b, i), w.isspace()))
    lines, cur, widest, widest_word = 1, 0.0, 0.0, 0.0
    pending_space = 0.0
    for w, ww, is_space in words:
        if is_space:
            pending_space = ww
            continue
        widest_word = max(widest_word, ww)
        if cur == 0:
            cur = ww
        elif cur + pending_space + ww <= width + 1e-6:
            cur += pending_space + ww
        else:
            widest = max(widest, cur)
            lines += 1
            cur = ww
        pending_space = 0.0
    return lines, max(widest, cur), widest_word


# ------------------------------------------------------------------ canvas
class Canvas:
    """One presentation with a single blank slide + bookkeeping."""

    def __init__(self, width_in: float, height_in: float):
        self.prs = Presentation()
        self.prs.slide_width = E(width_in)
        self.prs.slide_height = E(height_in)
        self.W, self.H = width_in, height_in
        self.slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.shapes = self.slide.shapes
        self._stack = [[]]
        self.kind: dict[int, str] = {}  # shape_id -> geometry kind (for glue sites)
        self.text_log: list = []  # for audit()
        self.groups: list = []  # (depth, name, n_children)
        self._names: dict[str, int] = {}

    # -- registration / naming
    def reg(self, shp, kind: str, name: str | None):
        base = name or kind
        n = self._names.get(base, 0) + 1
        self._names[base] = n
        shp.name = base if (name and n == 1) else f"{base}_{n}"
        # drop the theme style reference python-pptx attaches (gradient fill,
        # shadow, accent line colour): every colour is set explicitly instead
        style = shp._element.find(qn("p:style"))
        if style is not None:
            shp._element.remove(style)
        self.kind[shp.shape_id] = kind
        self._stack[-1].append(shp)
        return shp

    # -- grouping (nestable)
    def begin_group(self):
        self._stack.append([])

    def end_group(self, name: str):
        items = self._stack.pop()
        grp = self.shapes.add_group_shape(items)
        grp.name = name
        self.kind[grp.shape_id] = "group"
        self._stack[-1].append(grp)
        self.groups.append((len(self._stack) - 1, name, len(items)))
        return grp

    def save(self, path: str):
        assert len(self._stack) == 1, "unclosed group"
        # python-pptx's default template ships a stale preview thumbnail (a
        # JPEG part); drop it so the package contains no image part at all
        pkg = self.prs.part.package
        for rid, rel in list(pkg._rels.items()):
            if rel.reltype.endswith("/thumbnail"):
                pkg._rels.pop(rid)
        self.prs.save(path)

    # -- self-check: does every text fit the shape that owns it?
    def audit(self, verbose=True):
        problems = []
        for shp, paras, size, inset, bold, italic in self.text_log:
            kind = self.kind.get(shp.shape_id, "rect")
            w, h = shp.width / EMU, shp.height / EMU
            if kind in ("ellipse", "tear"):  # text rectangle is the inscribed box
                w, h = w * 0.7071, h * 0.7071
            elif kind == "hex":
                w = w - 0.5 * min(shp.width, shp.height) / EMU
            elif kind == "round":
                d = 0.0488 * min(w, h) * 2
                w, h = w - d, h - d
            aw = w - 2 * inset[0]
            need_h, worst_word = 2 * inset[1], 0.0
            for p, o in paras:
                sz = o.get("size", size)
                ind = o.get("marL", 0.0)
                n, _, ww = wrap_lines(p, aw - ind, sz, o.get("bold", bold), o.get("italic", italic))
                need_h += n * sz * LINE_FACTOR / 72.0 + o.get("space_before", 0) / 72.0
                worst_word = max(worst_word, ww + ind)
            if worst_word > aw + 0.005:
                problems.append(f"WORD TOO WIDE  {shp.name!r}: {worst_word:.2f} > {aw:.2f} in")
            if need_h > h + 0.03:
                problems.append(f"TEXT TOO TALL  {shp.name!r}: {need_h:.2f} > {h:.2f} in")
            x, y = shp.left / EMU, shp.top / EMU
            if x < -0.001 or y < -0.001 or x + shp.width / EMU > self.W + 0.001 or y + shp.height / EMU > self.H + 0.001:
                problems.append(f"OFF SLIDE      {shp.name!r}")
        if verbose:
            print(f"audit: {len(self.text_log)} text shapes, {len(problems)} problem(s)")
            for p in problems:
                print("  -", p)
        return problems


# ------------------------------------------------------------ xml helpers
def _set_alpha(color_parent, alpha: float):
    """alpha in 0..1 on the <a:srgbClr> below *color_parent* (solidFill)."""
    clr = color_parent.find(qn("a:srgbClr"))
    if clr is not None:
        for old in clr.findall(qn("a:alpha")):
            clr.remove(old)
        etree.SubElement(clr, qn("a:alpha")).set("val", str(int(round(alpha * 100000))))


_DASH = {"dash": MSO_LINE.DASH, "sysdash": MSO_LINE.SQUARE_DOT, "dot": MSO_LINE.ROUND_DOT, "longdash": MSO_LINE.LONG_DASH}


def _style_line(shp, color, lw, dash=None, alpha=None):
    if color is None:
        shp.line.fill.background()
        return
    shp.line.color.rgb = rgb(color)
    shp.line.width = Pt(lw)
    if dash:
        shp.line.dash_style = _DASH[dash]
    if alpha is not None:
        ln = shp._element.spPr.find(qn("a:ln"))
        _set_alpha(ln.find(qn("a:solidFill")), alpha)


def _set_text(cv, shp, text, *, size, bold, italic, color, align, anchor, inset):
    tf = shp.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = E(inset[0])
    tf.margin_top = tf.margin_bottom = E(inset[1])
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    paras = _norm_paras(text)
    al = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
    for i, (ptxt, o) in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = al[o.get("align", align)]
        if "space_before" in o:
            para.space_before = Pt(o["space_before"])
        for seg, b, it in _parse_markup(ptxt, o.get("bold", bold), o.get("italic", italic)):
            run = para.add_run()
            run.text = seg
            f = run.font
            f.name = FONT
            f.size = Pt(o.get("size", size))
            f.bold = b
            f.italic = it
            f.color.rgb = rgb(o.get("color", color))
        if "bullet" in o or "number" in o:  # real list paragraph with hanging indent
            pPr = para._p.get_or_add_pPr()
            hang = o.get("hang", 0.17)
            pPr.set("marL", str(E(o.get("marL", hang))))
            pPr.set("indent", str(-E(hang)))
            etree.SubElement(pPr, qn("a:buFont")).set("typeface", FONT)
            if "bullet" in o:
                etree.SubElement(pPr, qn("a:buChar")).set("char", o["bullet"])
            else:
                bu = etree.SubElement(pPr, qn("a:buAutoNum"))
                bu.set("type", "arabicPeriod")
                bu.set("startAt", str(o["number"]))
    if paras:
        cv.text_log.append((shp, paras, size, inset, bold, italic))


# -------------------------------------------------------------- add_box
_SHAPES = {
    "rect": MSO_SHAPE.RECTANGLE,
    "round": MSO_SHAPE.ROUNDED_RECTANGLE,
    "ellipse": MSO_SHAPE.OVAL,
    "hex": MSO_SHAPE.HEXAGON,
    "tear": MSO_SHAPE.TEAR,
    "cross": MSO_SHAPE.MATH_MULTIPLY,
}


def add_box(cv, x, y, w, h, text=None, *, shape="rect", fill=WHITE, line=MID, lw=0.75,
            dash=None, alpha=None, line_alpha=None, size=10, bold=False, italic=False,
            color=DARK, align="c", anchor="m", inset=(0.05, 0.03), name=None, adj=None):
    """Native autoshape; the text lives in the shape's own text frame."""
    shp = cv.shapes.add_shape(_SHAPES[shape], E(x), E(y), E(w), E(h))
    shp.shadow.inherit = False  # flat look: no theme shadow
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            _set_alpha(shp._element.spPr.find(qn("a:solidFill")), alpha)
    _style_line(shp, line, lw, dash, line_alpha)
    if adj is not None:
        for i, a in enumerate(adj if isinstance(adj, (list, tuple)) else [adj]):
            shp.adjustments[i] = a
    cv.reg(shp, shape, name)
    if shape in ("ellipse", "tear", "hex") and inset == (0.05, 0.03):
        inset = (0.0, 0.0)
    _set_text(cv, shp, text, size=size, bold=bold, italic=italic, color=color,
              align=align, anchor=anchor, inset=inset)
    return shp


# ------------------------------------------------------------ add_label
def add_label(cv, cx, cy, text, *, w=None, h=None, size=10, bold=False, italic=False,
              color=DARK, align="c", anchor="m", name=None, pad=0.04):
    """Text box centred on (cx, cy).  Width/height default to what the text needs."""
    paras = _norm_paras(text)
    inset = (pad, 0.01)
    if w is None:
        w = max(wrap_lines(p, 99, o.get("size", size), o.get("bold", bold), o.get("italic", italic))[1]
                for p, o in paras) + 2 * pad + 0.04
    if h is None:
        h = 2 * inset[1] + 0.02
        for p, o in paras:
            sz = o.get("size", size)
            n = wrap_lines(p, w - 2 * pad, sz, o.get("bold", bold), o.get("italic", italic))[0]
            h += n * sz * LINE_FACTOR / 72.0
    shp = cv.shapes.add_textbox(E(cx - w / 2), E(cy - h / 2), E(w), E(h))
    cv.reg(shp, "rect", name or "Label")
    _set_text(cv, shp, text, size=size, bold=bold, italic=italic, color=color,
              align=align, anchor=anchor, inset=inset)
    return shp


# ------------------------------------------------- connection sites / glue
_K = math.sqrt(0.5)
_SITE_IDX = {
    "rect": {"t": 0, "l": 1, "b": 2, "r": 3},
    "round": {"t": 0, "l": 1, "b": 2, "r": 3},
    "ellipse": {"t": 0, "tl": 1, "l": 2, "bl": 3, "b": 4, "br": 5, "r": 6, "tr": 7},
    "hex": {"r": 0, "l": 3},
    "tear": {"r": 0, "b": 2, "l": 4, "t": 6},
}


def site_xy(shp, side):
    x, y, w, h = (v / EMU for v in (shp.left, shp.top, shp.width, shp.height))
    cx, cy = x + w / 2, y + h / 2
    dx, dy = w / 2 * _K, h / 2 * _K
    return {
        "t": (cx, y), "b": (cx, y + h), "l": (x, cy), "r": (x + w, cy),
        "tl": (cx - dx, cy - dy), "tr": (cx + dx, cy - dy),
        "bl": (cx - dx, cy + dy), "br": (cx + dx, cy + dy),
    }[side]


def _resolve(cv, end):
    """end = (shape, side) | (x, y)  ->  (x, y, shape|None, site_idx|None, kind)"""
    a, b = end
    if isinstance(a, (int, float)):
        return float(a), float(b), None, None, None
    kind = cv.kind[a.shape_id]
    if kind == "free":  # freeform with its own 4 connection sites (t, l, b, r)
        x, y = a.sites[b]
        return x, y, a, "tlbr".index(b), kind
    x, y = site_xy(a, b)
    return x, y, a, _SITE_IDX[kind][b], kind


# geometry of every connector kind: (preset, first segment direction)
_CONN = {
    "straight": ("line", "h"),
    "elbow": ("bentConnector3", "h"),   # horizontal - vertical - horizontal
    "elbow_v": ("bentConnector3", "v"),  # vertical - horizontal - vertical
    "hv": ("bentConnector2", "h"),      # horizontal then vertical (one bend)
    "vh": ("bentConnector2", "v"),      # vertical then horizontal (one bend)
    "curve": ("curvedConnector3", "h"),  # S-curve, leaves horizontally
    "curve_v": ("curvedConnector3", "v"),
    "curve_hv": ("curvedConnector2", "h"),  # quarter curve
    "curve_vh": ("curvedConnector2", "v"),
}


def _place_connector(conn, prst, first, bx, by, ex, ey):
    """Write xfrm (+ rotation / flips) so the preset path runs begin -> end."""
    el = conn._element
    xfrm = el.spPr.get_or_add_xfrm()
    dx, dy = ex - bx, ey - by
    if first == "h" or prst == "line":
        el.x, el.y, el.cx, el.cy = E(min(bx, ex)), E(min(by, ey)), E(abs(dx)), E(abs(dy))
        el.flipH, el.flipV = dx < 0, dy < 0
    else:  # start vertically: rotate the preset a quarter turn
        cx, cy = abs(dy), abs(dx)
        mx, my = (bx + ex) / 2, (by + ey) / 2
        el.x, el.y, el.cx, el.cy = E(mx - cx / 2), E(my - cy / 2), E(cx), E(cy)
        xfrm.set("rot", "5400000" if dx < 0 else "16200000")
        el.flipH = (dx > 0) == (dy > 0)
    el.spPr.prstGeom.set("prst", prst)


def add_arrow(cv, src, dst, *, kind="straight", head="end", color=DARK, lw=1.25,
              dash=None, adj=None, name=None, head_size="med"):
    """Connector from *src* to *dst*.

    src / dst are either ``(shape, side)`` - the connector is then glued to
    that connection site with begin_connect / end_connect, so it follows the
    shape when it is dragged - or a bare ``(x, y)`` point (free end).
    side: 't' 'b' 'l' 'r' (ellipses also 'tl' 'tr' 'bl' 'br').
    head: 'end' | 'begin' | 'both' | None.   kind: see _CONN.
    adj:  position of the middle segment of an elbow, 0..1.
    """
    prst, first = _CONN[kind]
    bx, by, bshape, bidx, bkind = _resolve(cv, src)
    ex, ey, eshape, eidx, ekind = _resolve(cv, dst)
    if prst != "line" and (abs(ex - bx) < 1e-4 or abs(ey - by) < 1e-4):
        prst, first = "line", "h"  # degenerate elbow -> straight
    conn = cv.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, 0, 0, 0, 0)
    _place_connector(conn, prst, first, bx, by, ex, ey)
    if adj is not None and prst != "line":
        av = conn._element.spPr.prstGeom.find(qn("a:avLst"))
        gd = etree.SubElement(av, qn("a:gd"))
        gd.set("name", "adj1")
        gd.set("fmla", f"val {int(round(adj * 100000))}")
    # --- glue.  python-pptx's public begin_connect/end_connect also re-position
    # the end point, which it only knows how to do for 4-site rectangles on an
    # un-rotated connector; elsewhere we write the identical <a:stCxn>/<a:endCxn>
    # link ourselves and keep the coordinates computed above.
    simple = prst == "line"
    if bshape is not None:
        if simple and bkind in ("rect", "round"):
            conn.begin_connect(bshape, bidx)
        else:
            conn._connect_begin_to(bshape, bidx)
    if eshape is not None:
        if simple and ekind in ("rect", "round"):
            conn.end_connect(eshape, eidx)
        else:
            conn._connect_end_to(eshape, eidx)
    # --- look
    conn.line.color.rgb = rgb(color)
    conn.line.width = Pt(lw)
    if dash:
        conn.line.dash_style = _DASH[dash]
    ln = conn._element.spPr.find(qn("a:ln"))
    if head in ("begin", "both"):
        etree.SubElement(ln, qn("a:headEnd"), type="triangle", w=head_size, len=head_size)
    if head in ("end", "both"):
        etree.SubElement(ln, qn("a:tailEnd"), type="triangle", w=head_size, len=head_size)
    cv.reg(conn, "conn", name or ("Arrow" if head else "Line"))
    return conn


def add_line(cv, src, dst, **kw):
    """Connector without arrow head."""
    kw.setdefault("head", None)
    kw.setdefault("lw", 1.0)
    return add_arrow(cv, src, dst, **kw)


# ------------------------------------------------------- add_inhibit_bar
def add_inhibit_bar(cv, src, dst, *, bar=0.17, gap=0.05, color=DARK, lw=1.5, dash=None, name=None):
    """Inhibition symbol: a stem plus a short perpendicular bar (two lines).

    src: (shape, side) -> stem start is glued to the inhibitor;  or (x, y).
    dst: (shape, side) -> the bar is placed *gap* inches short of that site;
         or (x, y) -> exact centre of the bar.
    Returns (stem, bar).
    """
    bx, by, *_ = _resolve(cv, src)
    tx, ty, tshape, *_ = _resolve(cv, dst)
    d = math.hypot(tx - bx, ty - by) or 1.0
    ux, uy = (tx - bx) / d, (ty - by) / d
    if tshape is not None:
        tx, ty = tx - ux * gap, ty - uy * gap
    base = name or "Inhibit"
    stem = add_line(cv, src, (tx, ty), color=color, lw=lw, dash=dash, name=base + "_stem")
    px, py = -uy * bar / 2, ux * bar / 2
    barline = add_line(cv, (tx - px, ty - py), (tx + px, ty + py), color=color, lw=lw + 0.5,
                       name=base + "_bar")
    return stem, barline


# -------------------------------------------------------- add_nucleosome
def add_nucleosome(cv, cx, cy, *, w=0.46, h=0.38, fill=NUC_FILL, edge=NUC_EDGE, dna=DNA, name=None):
    """Simplified nucleosome: an ellipse (histone core) with one DNA curve
    running through it.  Returned value is the core ellipse (glue DNA linkers
    to its 'l' / 'r' sites); core + curve sit in their own sub-group."""
    cv.begin_group()
    core = add_box(cv, cx - w / 2, cy - h / 2, w, h, shape="ellipse", fill=fill, line=edge,
                   lw=1.0, name="Nucleosome_core")
    add_line(cv, (cx - w / 2 + 0.02, cy + h * 0.2), (cx + w / 2 - 0.02, cy - h * 0.2),
             kind="curve", color=dna, lw=1.75, name="Nucleosome_DNA_wrap")
    core.group = cv.end_group(name or "Nucleosome")
    return core


def add_dna(cv, nucs, x_start=None, x_end=None, *, color=DNA, lw=1.75, name="DNA"):
    """Linker DNA: straight connectors glued between neighbouring nucleosome
    cores, plus optional free stubs to x_start / x_end."""
    out = []
    if x_start is not None:
        y = site_xy(nucs[0], "l")[1]
        out.append(add_line(cv, (x_start, y), (nucs[0], "l"), color=color, lw=lw, name=name))
    for a, b in zip(nucs, nucs[1:]):
        out.append(add_line(cv, (a, "r"), (b, "l"), color=color, lw=lw, name=name))
    if x_end is not None:
        y = site_xy(nucs[-1], "r")[1]
        out.append(add_line(cv, (nucs[-1], "r"), (x_end, y), color=color, lw=lw, name=name))
    return out


# ------------------------------------------------------ small composites
def add_tag(cv, cx, cy, text, *, d=0.26, fill="F4B183", edge="C55A11", color=DARK, size=10, name=None):
    """Small circle carrying a 2-letter mark (Ac, Ub, 8b ...)."""
    return add_box(cv, cx - d / 2, cy - d / 2, d, d, text, shape="ellipse", fill=fill, line=edge,
                   lw=0.75, size=size, color=color, name=name or f"Tag_{text}")


def add_cross(cv, cx, cy, s=0.5, *, color=RED, weight=0.06, name=None):
    """Red X (loss / inactivation) - a single native 'multiply' shape.
    weight = stroke thickness as a fraction of the size (thin, so a label
    underneath stays readable)."""
    return add_box(cv, cx - s / 2, cy - s / 2, s, s, shape="cross", fill=color, line=None,
                   adj=weight, name=name or "Cross")


def add_lollipop(cv, x, y_base, *, filled, stick=0.17, d=0.1, color=DARK, name=None):
    """CpG lollipop: open circle = unmethylated, filled = methylated."""
    head = add_box(cv, x - d / 2, y_base - stick - d, d, d, shape="ellipse",
                   fill=color if filled else WHITE, line=color, lw=1.0,
                   name=name or ("CpG_methylated" if filled else "CpG_unmethylated"))
    add_line(cv, (x, y_base), (head, "b"), color=color, lw=1.0, name="CpG_stick")
    return head


def add_cell(cv, cx, cy, *, w=0.62, h=0.5, broken=False, fill="E3C9BF", edge="9C6B5E",
             nucleus="9C6B5E", name=None):
    """Flat cartoon cell (sub-group).  broken=True: dashed membrane, split
    nucleus and blebs around it.  Returns the cell body ellipse."""
    cv.begin_group()
    body = add_box(cv, cx - w / 2, cy - h / 2, w, h, shape="ellipse", fill=fill, line=edge,
                   lw=1.25, dash="sysdash" if broken else None, name="Cell_body")
    if broken:
        for dx, dy, d in ((-0.09, -0.03, 0.15), (0.07, 0.05, 0.12), (0.06, -0.1, 0.08)):
            add_box(cv, cx + dx * w / 0.62 - d / 2, cy + dy * h / 0.5 - d / 2, d, d, shape="ellipse",
                    fill=nucleus, line=None, name="Nucleus_fragment")
        for ang, d in ((200, 0.12), (245, 0.09), (310, 0.11), (20, 0.1), (75, 0.08), (140, 0.1)):
            bx = cx + (w / 2 + 0.07) * math.cos(math.radians(ang))
            by = cy + (h / 2 + 0.07) * math.sin(math.radians(ang))
            add_box(cv, bx - d / 2, by - d / 2, d, d, shape="ellipse", fill=fill, line=edge,
                    lw=0.75, name="Cell_bleb")
    else:
        d = h * 0.45
        add_box(cv, cx - d / 2 - 0.03, cy - d / 2, d, d, shape="ellipse", fill=nucleus, line=None,
                name="Nucleus")
    body.group = cv.end_group(name or ("Cell_dying" if broken else "Cell_intact"))
    return body


def add_tss(cv, x, y_dna, target, *, color=DARK, lw=1.5, dot=0.07, name=None):
    """Transcription-start symbol: a dot on the DNA and a bent arrow that
    rises from it and turns towards *target* ((shape, side) or (x, y))."""
    anchor = add_box(cv, x - dot / 2, y_dna - dot / 2, dot, dot, shape="ellipse", fill=color,
                     line=None, name="TSS_anchor")
    arrow = add_arrow(cv, (anchor, "t"), target, kind="vh", color=color, lw=lw, name=name or "TSS_arrow")
    return anchor, arrow


# ---------------------------------------------------------------- Frame
class Frame:
    """Same helpers, but in coordinates relative to a panel origin."""

    def __init__(self, cv: Canvas, ox: float, oy: float):
        self.cv, self.ox, self.oy = cv, ox, oy

    def pt(self, x, y):
        return (self.ox + x, self.oy + y)

    def _end(self, e):
        return self.pt(*e) if isinstance(e[0], (int, float)) else e

    def box(self, x, y, w, h, text=None, **kw):
        return add_box(self.cv, self.ox + x, self.oy + y, w, h, text, **kw)

    def label(self, cx, cy, text, **kw):
        return add_label(self.cv, self.ox + cx, self.oy + cy, text, **kw)

    def arrow(self, src, dst, **kw):
        return add_arrow(self.cv, self._end(src), self._end(dst), **kw)

    def line(self, src, dst, **kw):
        return add_line(self.cv, self._end(src), self._end(dst), **kw)

    def inhibit(self, src, dst, **kw):
        return add_inhibit_bar(self.cv, self._end(src), self._end(dst), **kw)

    def nucleosome(self, cx, cy, **kw):
        return add_nucleosome(self.cv, self.ox + cx, self.oy + cy, **kw)

    def dna(self, nucs, x_start=None, x_end=None, **kw):
        return add_dna(self.cv, nucs, None if x_start is None else self.ox + x_start,
                       None if x_end is None else self.ox + x_end, **kw)

    def tag(self, cx, cy, text, **kw):
        return add_tag(self.cv, self.ox + cx, self.oy + cy, text, **kw)

    def cross(self, cx, cy, s=0.5, **kw):
        return add_cross(self.cv, self.ox + cx, self.oy + cy, s, **kw)

    def lollipop(self, x, y_base, **kw):
        return add_lollipop(self.cv, self.ox + x, self.oy + y_base, **kw)

    def cell(self, cx, cy, **kw):
        return add_cell(self.cv, self.ox + cx, self.oy + cy, **kw)

    def tss(self, x, y_dna, target, **kw):
        return add_tss(self.cv, self.ox + x, self.oy + y_dna, self._end(target), **kw)
