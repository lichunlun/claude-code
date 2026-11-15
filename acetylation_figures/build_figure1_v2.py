"""Figure 1, reworked from reference pixels (figure1_geometry.csv).

    python3 build_figure1_v2.py --panel 1  figure1_panel1_preview.pptx
"""
import sys

import helpers as H
import helpers2 as V
from helpers import Canvas
from helpers2 import (DNA, FADE, LINE, TEXT, add_cross2, add_freeform, add_nucleosome2, add_path, add_shape_px,
                      add_tbar, add_text_px, add_tss, arrow, fit_single_line, inch, line)

W, H_IN = 13.333, 7.5
G = V.load_geometry()
OUT = V.load_outlines()
NOTES = []  # deviations from the brief / decisions taken while building


def px(i):
    return G[i]["px"]


def label(cv, i, text=None, **kw):
    """Text element *i* from the geometry list, at its measured ink box."""
    r = G[i]
    style = r["fill_or_style"]
    kw.setdefault("bold", style == "bold")
    kw.setdefault("italic", style == "italic")
    return add_text_px(cv, text or r["text"], r["px"], r["pt"], name=i, **kw)


def panel_frame(cv, n, title, concl_lines, concl_pitch_pt):
    bar, body, concl = px(f"title_bar_P{n}"), px(f"body_P{n}"), px(f"concl_bar_P{n}")
    rad = 15  # px, measured corner radius
    pt = fit_single_line(title, G[f"title_P{n}"]["pt"], bar[2] - bar[0] - 16, bold=True)
    if pt != G[f"title_P{n}"]["pt"]:
        NOTES.append(f"title_P{n}: {G[f'title_P{n}']['pt']} pt does not fit one line -> {pt} pt")
    add_shape_px(cv, "rect", body, fill="FFFFFF", stroke=None, name="Panel_body")
    t = cv.shapes.add_shape(V.MSO_SHAPE.ROUND_2_SAME_RECTANGLE, *(V.E(inch(v)) for v in (
        bar[0], bar[1], bar[2] - bar[0], bar[3] - bar[1] + 1)))
    c = cv.shapes.add_shape(V.MSO_SHAPE.ROUND_2_SAME_RECTANGLE, *(V.E(inch(v)) for v in (
        concl[0], concl[1] - 1, concl[2] - concl[0], concl[3] - concl[1] + 1)))
    for shp, fill, adj, nm in ((t, G[f"title_bar_P{n}"]["fill"], (rad / (bar[3] - bar[1]), 0), "Panel_title_bar"),
                               (c, G[f"concl_bar_P{n}"]["fill"], (0, rad / (bar[3] - bar[1])), "Panel_conclusion_bar")):
        shp.shadow.inherit = False
        shp.fill.solid()
        shp.fill.fore_color.rgb = V.rgb(fill)
        shp.line.fill.background()
        shp.adjustments[0], shp.adjustments[1] = adj
        cv.reg(shp, "rect", nm)
    H._set_text(cv, t, f"**{title}**", size=pt, bold=False, italic=False, color=TEXT, align="c", anchor="m",
                inset=(0.04, 0.0))
    H._set_text(cv, c, [(ln, dict(line_pt=concl_pitch_pt)) for ln in concl_lines], size=G[f"concl_P{n}"]["pt"],
                bold=False, italic=False, color=TEXT, align="c", anchor="m", inset=(0.04, 0.0))
    for p in c.text_frame.paragraphs:
        p.line_spacing = V.Pt(concl_pitch_pt)
    for y in (bar[3], concl[1]):  # hairlines between bar / body / conclusion, as in the reference
        line(cv, (bar[0], y), (bar[2], y), color="999999", lw=0.75, name="Panel_separator")
    add_shape_px(cv, "round", (bar[0], bar[1], concl[2], concl[3]), fill=None, stroke="999999", lw=1.0,
                 adj=rad / (concl[2] - bar[0]), name="Panel_outline")


# ======================================================================
def panel1(cv):
    cv.begin_group()
    panel_frame(cv, 1, "WRITER: paralog redundancy",
                ["CREBBP/CBP loss leaves the tumor", "dependent on p300 (synthetic lethal)"], 19.5)

    # ---- CBP: inactivated paralog (same colour, 45 % transparent, thin red X)
    cv.begin_group()
    add_shape_px(cv, "ellipse", px("CBP_lobe"), fill=G["CBP_lobe"]["fill"], alpha=FADE, name="CBP_lobe")
    add_freeform(cv, OUT["CBP_cloud"], fill=G["CBP_body"]["fill"], alpha=FADE, name="CBP_body")
    label(cv, "CBP_text", alpha=FADE)
    add_cross2(cv, px("CBP_cross_a")[:2], px("CBP_cross_a")[2:], px("CBP_cross_b")[:2], px("CBP_cross_b")[2:],
               name="CBP_cross")
    cv.end_group("CBP_inactivated")

    # ---- p300: light body carrying the label, dark catalytic end, bromodomain lobe
    cv.begin_group()
    body = add_shape_px(cv, "ellipse", px("p300_body"), "p300", fill=G["p300_body"]["fill"], pt=13,
                        name="p300_body")
    body.text_frame.margin_left = V.E(inch(8))   # label sits 4 px right of centre, clear of the dark end
    NOTES.append("p300 label: 14.5 pt family size is wider than the reference ink (82 vs 71 px) -> 13 pt")
    add_freeform(cv, OUT["p300_dark"], fill=G["p300_knob"]["fill"], name="p300_catalytic_end")
    bromo = add_shape_px(cv, "ellipse", px("p300_bromo_lobe"), fill=G["p300_bromo_lobe"]["fill"],
                         name="p300_bromodomain_lobe")
    cv.end_group("p300")

    cat = label(cv, "lbl_catalytic")
    add_tbar(cv, (cat, "b"), px("inh_catalytic_bar")[:2], px("inh_catalytic_bar")[2:], name="Inhibit_catalytic")
    a485 = add_freeform(cv, OUT["A485"], fill=G["A485"]["fill"], name="A-485",
                        sites={"b": px("inh_A485_stem")[:2]})
    label(cv, "lbl_A485")
    add_tbar(cv, (a485, "b"), px("inh_A485_bar")[:2], px("inh_A485_bar")[2:], name="Inhibit_A-485")
    label(cv, "lbl_bromodomain")
    ccs = add_shape_px(cv, "hex", px("CCS1477"), fill=G["CCS1477"]["fill"], name="CCS1477")
    label(cv, "lbl_CCS1477")
    add_tbar(cv, (ccs, "l"), px("inh_CCS_bar")[:2], px("inh_CCS_bar")[2:], name="Inhibit_CCS1477")

    # ---- enhancer chromatin: DNA wave behind three nucleosomes, Ac marks
    cv.begin_group()
    d = px("P1_DNA")
    yb = d[1]
    boxes = [px(f"P1_nuc{i}") for i in (1, 2, 3)]
    pts = [(d[0], yb), (boxes[0][0] - 12, yb + 2)]
    for i, b in enumerate(boxes):
        pts += [((b[0] + b[2]) / 2, yb - 14)]                      # bulge up behind the nucleosome
        nxt = boxes[i + 1][0] if i < 2 else b[2] + 44
        pts += [((b[2] + nxt) / 2, yb + 5 if i < 2 else yb)]         # sag between neighbours
    pts += [(d[2] - 120, yb), (d[2], d[3])]
    add_path(cv, pts, color=DNA, lw=2.25, name="DNA_wave")
    stalk_ends = [px("P1_Ac1_stalk"), px("P1_Ac2_stalk")]
    acs = []
    for i in (1, 2):
        acs.append(add_shape_px(cv, "ellipse", px(f"P1_Ac{i}"), "Ac", fill=G[f"P1_Ac{i}"]["fill"],
                                pt=G[f"P1_Ac{i}_text"]["pt"], name="Ac"))
    for ac, s in zip(acs, stalk_ends):
        line(cv, (ac, "b"), (s[2], s[3] + 6), lw=1.5, name="Ac_stalk")
    nucs = [add_nucleosome2(cv, b) for b in boxes]
    # begin glued to Ac; tip at the measured pixel on the nucleosome's shoulder.  Gluing the tip to the
    # nucleosome's top-centre site (24 px away) flattens the arc into the H3K27ac label -> pixels win.
    h = px("arrow_H3K27ac")
    arrow(cv, (acs[1], "r"), (h[2], h[3]), kind="curve_hv", lw=1.5, head_size="med", name="Arrow_H3K27ac")
    NOTES.append("Arrow_H3K27ac: tip kept at the measured pixel (free end, inside the chromatin group) "
                 "instead of the nucleosome's top-centre site")
    label(cv, "lbl_H3K27ac")
    cv.end_group("Enhancer_chromatin")

    # ---- MYC gene: box on the DNA + transcription-start arrow (free tip, kept in one group)
    cv.begin_group()
    add_shape_px(cv, "rect", px("MYC_box"), "__MYC__", fill=G["MYC_box"]["fill"], stroke="6F7F9A", lw=1.5,
                 pt=G["MYC_text"]["pt"], name="MYC_box")
    t = px("P1_TSS")
    add_tss(cv, t[0], t[1], t[3], t[2])
    cv.end_group("Gene_MYC")

    label(cv, "lbl_Enhancer")
    label(cv, "P1_evidence")
    cv.end_group("Panel1_WRITER")


def build(path, panels=(1,)):
    H.set_font("Calibri")
    cv = Canvas(W, H_IN)
    if 1 in panels:
        panel1(cv)
    problems = cv.audit()
    cv.save(path)
    for n in NOTES:
        print("note:", n)
    return cv, problems


if __name__ == "__main__":
    args = sys.argv[1:]
    panels = (1,)
    if "--panel" in args:
        i = args.index("--panel")
        panels = tuple(int(v) for v in args[i + 1].split(","))
        del args[i:i + 2]
    out = args[0] if args else "figure1_panel1_preview.pptx"
    cv, _ = build(out, panels)
    print("saved", out)
    for depth, name, n in cv.groups:
        if not name.startswith(("Nucleosome", "Cross")) and "cross" not in name:
            print("  " * depth + f"group {name}: {n} items")
