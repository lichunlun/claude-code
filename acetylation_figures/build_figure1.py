"""Figure 1 - mechanism figure (13.333 x 7.5 in, 16:9).

Three panels (WRITER / ERASER / READER) + chromatin-remodeling context strip
+ take-home bar.  Everything is drawn through helpers.py.
"""
import sys

from helpers import (CHROM, CONCL, DARK, ERASER, GREY, READER, RED, WHITE, WRITER, Canvas, Frame,
                     add_box, add_label)

W, H = 13.333, 7.5
PX0, GAP = 0.2, 0.15
PW = (W - 2 * PX0 - 2 * GAP) / 3
PY, BAR_H, CONTENT_H, CONCL_H = 0.62, 0.58, 3.54, 0.56
CY, CH = 5.38, 1.45          # chromatin strip
BY, BH = 6.91, 0.49          # bottom bar

GREEN, GREEN_EDGE = "70AD47", "548235"
PINK, PINK_EDGE = "F4B6B6", "C9837A"


def panel(cv, idx, pal, title, conclusion):
    """Title bar + tinted content area + conclusion bar.  Returns a Frame
    whose origin is the top-left corner of the content area."""
    x = PX0 + idx * (PW + GAP)
    add_box(cv, x, PY + BAR_H, PW, CONTENT_H, fill=pal["bg"], line=pal["edge"], lw=1.0, name="Panel_body")
    add_box(cv, x, PY, PW, BAR_H, title, fill=pal["bar"], line=pal["edge"], lw=1.0, size=16, bold=True,
            name="Panel_title_bar")
    add_box(cv, x, PY + BAR_H + CONTENT_H, PW, CONCL_H, conclusion, fill=pal["bar"], line=pal["edge"],
            lw=1.0, size=14, bold=True, name="Panel_conclusion_bar")
    return Frame(cv, x, PY + BAR_H)


# ======================================================================
def panel_writer(cv):
    cv.begin_group()
    f = panel(cv, 0, WRITER, ["WRITER:", "paralog redundancy"],
              "CREBBP/CBP loss leaves the tumor dependent on p300 (synthetic lethal)")
    blue, edge = "9DC3E6", WRITER["edge"]

    # --- CBP: lost paralog (faded, crossed out)
    f.box(0.90, 0.80, 0.55, 0.40, shape="ellipse", fill="BDD7EE", line=WRITER["bar"], alpha=0.5,
          line_alpha=0.6, name="CBP_lobe")
    f.box(0.25, 0.72, 0.85, 0.52, "CBP", shape="ellipse", fill="BDD7EE", line=WRITER["bar"], alpha=0.5,
          line_alpha=0.6, size=11, bold=True, color="8497B0", name="CBP")
    f.cross(1.02, 0.98, 0.78, name="CBP_lost_cross")

    # --- p300: two connected lobes
    brd = f.box(2.65, 0.76, 0.72, 0.44, shape="ellipse", fill="5B7FBF", line="2F5597", lw=1.0,
                name="p300_bromodomain_lobe")
    hat = f.box(1.85, 0.68, 0.95, 0.58, "p300", shape="ellipse", fill="2F5597", line="1F3864", lw=1.0,
                size=12, bold=True, color=WHITE, name="p300_catalytic_lobe")

    cat = f.label(1.62, 0.20, "catalytic domain", name="Label_catalytic_domain")
    f.line((cat, "b"), (hat, "tl"), color=GREY, lw=0.75, name="Leader_catalytic_domain")
    a485 = f.box(3.02, 0.14, 0.22, 0.28, shape="tear", fill=blue, line=edge, lw=1.0, name="A-485")
    f.label(3.60, 0.28, "A-485", name="Label_A-485")
    f.inhibit((a485, "b"), (hat, "tr"), name="Inhibit_A-485")

    bromo = f.label(2.40, 1.58, "bromodomain", name="Label_bromodomain")
    f.line((bromo, "t"), (brd, "b"), color=GREY, lw=0.75, name="Leader_bromodomain")
    ccs = f.box(3.62, 1.40, 0.27, 0.24, shape="hex", fill="8497B0", line="44546A", lw=1.0, name="CCS1477")
    f.label(3.76, 1.78, "CCS1477", name="Label_CCS1477")
    f.inhibit((ccs, "l"), (brd, "br"), name="Inhibit_CCS1477")

    # --- enhancer chromatin -> MYC
    yd = 2.66
    nucs = [f.nucleosome(x, yd) for x in (0.72, 1.50, 2.28)]
    f.dna(nucs, 0.28, 4.00)
    ac = [f.tag(n_x + 0.08, yd - 0.33, "Ac", fill=blue, edge=edge) for n_x in (0.72, 1.50)]
    f.arrow((ac[1], "tr"), (nucs[2], "t"), kind="curve_hv", lw=1.25, name="Arrow_H3K27ac")
    f.label(2.22, 2.08, "H3K27ac", name="Label_H3K27ac")
    myc = f.box(3.28, yd - 0.30, 0.62, 0.30, "__MYC__", fill="DEEBF7", line=edge, lw=1.0, size=11,
                name="Gene_MYC")
    f.tss(2.92, yd, (myc, "l"))
    f.label(1.50, 3.02, "Enhancer", name="Label_Enhancer")
    f.label(PW / 2, 3.37, "Evidence: cell line and xenograft", italic=True, name="Evidence")
    cv.end_group("Panel1_WRITER")


# ======================================================================
def panel_eraser(cv):
    cv.begin_group()
    f = panel(cv, 1, ERASER, ["ERASER:", "genotype-restricted dependency"],
              "DNMT3A loss creates HDAC6 dependency; restoring DNMT3A abolishes it")
    yd = 1.18  # DNA baseline of both halves
    f.line((2.08, 0.08), (2.08, 1.52), color="A6A6A6", lw=0.75, name="Divider")

    # ------------------------------------------------ left: DNMT3A loss
    f.label(1.04, 0.16, "DNMT3A loss", size=12, bold=True, name="Subtitle_DNMT3A_loss")
    dn = f.box(0.08, 0.30, 0.86, 0.38, "DNMT3A", shape="ellipse", fill=PINK, line=PINK_EDGE, alpha=0.55,
               line_alpha=0.6, color="A87C7C", name="DNMT3A_lost")
    f.cross(0.51, 0.49, 0.62, name="DNMT3A_lost_cross")
    hd = f.box(1.24, 0.29, 0.80, 0.40, "HDAC6", shape="ellipse", fill=GREEN, line=GREEN_EDGE, lw=1.0,
               bold=True, color=WHITE, name="HDAC6_upregulated")
    f.inhibit((dn, "r"), (hd, "l"), color=GREY, dash="sysdash", gap=0.07, name="Inhibit_relieved")
    f.label(1.64, 0.79, "upregulated", name="Label_upregulated")

    f.line((0.36, yd), (2.00, yd), color=DARK, lw=1.5, name="DNA_unmethylated")
    for x in (0.48, 0.64, 0.80):
        f.lollipop(x, yd, filled=False)
    f.label(0.20, yd - 0.22, "CpG", name="Label_CpG")
    runx = f.box(0.99, yd - 0.13, 0.66, 0.26, "RUNX1", shape="round", fill="A5533F", line="7B3B2B",
                 lw=1.0, bold=True, color=WHITE, inset=(0.0, 0.0), name="RUNX1")
    f.arrow((runx, "r"), (2.02, yd - 0.20), kind="elbow", adj=0.36, lw=1.5, name="TSS_arrow_RUNX1_target")
    f.label(1.04, yd + 0.27, "reduced CpG methylation", name="Label_reduced_CpG_methylation")

    drug = f.box(0.52, 1.67, 0.28, 0.14, shape="ellipse", fill="A6A6A6", line="7F7F7F", name="Citarinostat")
    f.label(1.50, 1.75, ["citarinostat", "(HDAC6-selective)"], w=1.24, align="l",
            name="Label_citarinostat")
    dying = f.cell(0.66, 2.62, broken=True)
    f.arrow((drug, "b"), (dying, "t"), lw=1.25, name="Arrow_citarinostat_to_cell")
    f.label(0.645, 3.22, ["selective killing", "(HIF-1 dependent)"], name="Label_selective_killing")

    # -------------------------------------------- right: DNMT3A restored
    f.label(3.15, 0.16, "DNMT3A restored", size=12, bold=True, name="Subtitle_DNMT3A_restored")
    dn2 = f.box(2.22, 0.30, 0.88, 0.38, "DNMT3A", shape="ellipse", fill=GREEN, line=GREEN_EDGE, lw=1.0,
                bold=True, color=WHITE, name="DNMT3A_restored")
    f.line((2.26, yd), (3.10, yd), color=DARK, lw=1.5, name="DNA_methylated")
    for i in range(5):
        f.lollipop(2.38 + 0.14 * i, yd, filled=True)
    f.inhibit((dn2, "b"), (2.66, yd - 0.34), name="Inhibit_DNMT3A_methylates")
    hd2 = f.box(3.30, 0.29, 0.80, 0.40, "HDAC6", shape="ellipse", fill="A9D18E", line=GREEN, alpha=0.45,
                line_alpha=0.5, bold=True, color="8FA883", name="HDAC6_not_required")
    cit = f.label(3.70, 1.02, "citarinostat", name="Label_citarinostat_restored")
    f.inhibit((cit, "t"), (hd2, "b"), name="Inhibit_citarinostat")
    f.cell(3.40, 1.47, w=0.58, h=0.42)
    f.label(3.40, 1.81, "sensitivity lost", name="Label_sensitivity_lost")

    # ------------------------------------------- inset: shared HDAC1/2
    cv.begin_group()
    ix, iy, iw, ih = 1.30, 1.97, 2.85, 1.52
    g = Frame(cv, f.ox + ix, f.oy + iy)
    g.box(0, 0, iw, ih, "HDAC1/2 are shared across distinct complexes", fill="EAF2FB", line="5B9BD5",
          lw=1.0, size=11, bold=True, anchor="t", inset=(0.25, 0.03), name="Inset_frame")
    g.line((iw / 2, 0.44), (iw / 2, ih - 0.06), color="9DC3E6", lw=0.75, name="Inset_divider")
    sc = dict(shape="ellipse", fill="A9D18E", line=GREEN, lw=0.75)
    yn = 1.03
    # left: inhibition - complex stays assembled on chromatin
    nl = [g.nucleosome(x, yn, w=0.30, h=0.22) for x in (0.27, 0.70, 1.13)]
    g.dna(nl, 0.06, 1.36, lw=1.25)
    g.box(0.06, 0.41, 0.52, 0.24, "Sin3", name="Sin3", **sc)
    g.box(0.61, 0.40, 0.78, 0.24, "CoREST", name="CoREST", **sc)
    g.box(0.79, 0.67, 0.60, 0.24, "NuRD", name="NuRD", **sc)
    g.box(0.04, 0.61, 0.86, 0.26, "HDAC1/2", shape="ellipse", fill=GREEN, line=GREEN_EDGE, lw=0.75,
          color=WHITE, name="HDAC1_2")
    g.label(iw / 4, 1.33, ["**inhibition:**", "scaffold retained"], name="Label_inhibition")
    # right: degradation - scaffold gone, chromatin bare
    x0 = iw / 2
    nr = [g.nucleosome(x0 + x, yn, w=0.30, h=0.22) for x in (0.27, 0.70, 1.13)]
    g.dna(nr, x0 + 0.06, x0 + 1.36, lw=1.25)
    g.box(x0 + 0.05, 0.41, 0.52, 0.24, "Sin3", name="Sin3_released", **sc)
    g.box(x0 + 0.62, 0.38, 0.78, 0.24, "CoREST", name="CoREST_released", **sc)
    g.box(x0 + 0.16, 0.66, 0.60, 0.24, "NuRD", name="NuRD_released", **sc)
    for tx, ty in ((0.93, 0.76), (1.24, 0.76)):
        g.tag(x0 + tx, ty, "8b", name="Degrader_8b")
    g.label(x0 + iw / 4, 1.33, ["**degradation:**", "scaffold removed"], name="Label_degradation")
    cv.end_group("Inset_HDAC1_2_complexes")
    cv.end_group("Panel2_ERASER")


# ======================================================================
def panel_reader(cv):
    cv.begin_group()
    f = panel(cv, 2, READER, ["READER:", "same drug, opposite outcome"],
              "In KRAS-mutant NSCLC, JQ1 response depends on ^^LKB1/STK11^^ status")
    brown, brown_edge = "A0652A", "7A4A1C"

    # --- super-enhancer: nucleosome arc, Ac marks, BRD4 riding on them
    pos = [(0.62, 1.20), (1.32, 1.12), (2.02, 1.12), (2.72, 1.20)]
    nucs = [f.nucleosome(x, y) for x, y in pos]
    f.dna(nucs, 0.20, 4.14)
    ptefb = f.box(2.24, 0.07, 0.96, 0.62, "P-TEFb", shape="ellipse", fill="F2C89B", line=READER["edge"],
                  lw=1.0, size=11, name="P-TEFb")
    for x, y in pos[1:3]:
        f.box(x + 0.10 - 0.22, y - 0.70, 0.44, 0.36, shape="ellipse", fill="B8742F", line=brown_edge,
              lw=1.0, name="BRD4_bromodomain_lobe")
    brd4 = f.box(1.24, 0.13, 1.10, 0.42, "BRD4", shape="ellipse", fill=brown, line=brown_edge, lw=1.0,
                 size=11, bold=True, color=WHITE, name="BRD4")
    for x, y in pos[:3]:
        f.tag(x + 0.10, y - 0.29, "Ac", fill="E8A866", edge=brown_edge)
    jq1 = f.box(0.40, 0.25, 0.34, 0.18, shape="ellipse", fill="E9D8A6", line="A68A4A", lw=1.0, name="JQ1")
    f.label(0.57, 0.55, "JQ1", name="Label_JQ1")
    f.inhibit((jq1, "r"), (brd4, "l"), gap=0.07, name="Inhibit_JQ1")
    pol = f.box(3.31, 1.20 - 0.30, 0.84, 0.30, "RNA Pol II", fill="F6E3C5", line=READER["edge"], lw=1.0,
                name="RNA_Pol_II")
    f.tss(3.08, 1.20, (pol, "l"))
    f.label(1.67, 1.56, "Super-enhancer", name="Label_Super-enhancer")

    # --- same drug, two outcomes
    resp = f.label(PW / 2, 1.90, "Response to JQ1", size=12, bold=True, name="Label_Response_to_JQ1")
    wt = f.label(1.00, 2.27, "LKB1/STK11 wild-type", size=11, bold=True, name="Label_LKB1_wild-type")
    loss = f.label(3.21, 2.27, "LKB1/STK11 loss", size=11, bold=True, name="Label_LKB1_loss")
    f.arrow((resp, "l"), (wt, "t"), kind="hv", name="Arrow_to_wild-type")
    f.arrow((resp, "r"), (loss, "t"), kind="hv", name="Arrow_to_loss")
    yg = 2.92
    # wild-type: transcription blocked
    f.line((0.30, yg), (1.75, yg), color=DARK, lw=1.5, name="Gene_line_wild-type")
    g1 = f.box(1.12, yg - 0.30, 0.42, 0.30, fill="BDD7EE", line="4472C4", lw=1.0, name="Gene_box_wild-type")
    f.tss(0.74, yg, (g1, "l"))
    f.cross(0.90, yg - 0.15, 0.34, weight=0.1, name="Transcription_blocked_cross")
    # loss: transcription continues
    f.line((2.50, yg), (3.95, yg), color=DARK, lw=1.5, name="Gene_line_loss")
    g2 = f.box(3.32, yg - 0.30, 0.42, 0.30, fill="F6E3C5", line=READER["edge"], lw=1.0, name="Gene_box_loss")
    f.tss(2.94, yg, (g2, "l"))
    f.label(PW / 2, 3.33, "Evidence: cell line and genetically engineered mouse models", italic=True,
            name="Evidence")
    cv.end_group("Panel3_READER")


# ======================================================================
def chromatin_strip(cv):
    cv.begin_group()
    cw = W - 2 * PX0
    f = Frame(cv, PX0, CY)
    f.box(0, 0, cw, CH, "Chromatin remodeling context (not an acetylation enzyme; used as a stratifying feature)",
          fill=CHROM["fill"], line=CHROM["edge"], lw=1.25, dash="dash", size=13, bold=True, anchor="t",
          inset=(0.1, 0.03), name="Chromatin_frame")

    # --- cBAF sitting on chromatin
    yd = 1.13
    nucs = [f.nucleosome(x, yd) for x in (0.72, 2.84)]
    f.dna(nucs, 0.30, 3.30)
    cv.begin_group()
    blob = dict(shape="ellipse", fill="A9856B", line=None)
    body = f.box(1.12, 0.50, 1.50, 0.74, name="cBAF_body", **blob)
    f.box(0.98, 0.70, 0.85, 0.52, name="cBAF_body", **blob)
    f.box(1.95, 0.40, 0.72, 0.50, name="cBAF_body", **blob)
    f.box(1.10, 0.83, 0.98, 0.30, "SMARCA4", shape="ellipse", fill=PINK, line=PINK_EDGE, lw=1.0,
          name="SMARCA4_lost")
    f.cross(1.59, 0.98, 0.56, name="SMARCA4_lost_cross")
    f.box(1.72, 0.45, 0.98, 0.30, "SMARCA2", shape="ellipse", fill="A9D18E", line=GREEN, lw=1.0,
          name="SMARCA2_in_cBAF")
    cv.end_group("cBAF_complex")
    f.label(0.62, 0.52, "cBAF", size=12, name="Label_cBAF")

    # --- upper branch: degrader recruits VHL -> ubiquitination -> degradation
    yu = 0.68
    s2 = f.box(7.20, yu - 0.16, 0.98, 0.32, "SMARCA2", shape="ellipse", fill="A9D18E", line=GREEN, lw=1.0,
               name="SMARCA2_ubiquitinated")
    for x in (7.86, 8.10):
        f.tag(x, yu - 0.20, "Ub", d=0.27, name="Ub_on_SMARCA2")
    lig1 = f.box(8.22, yu - 0.01, 0.20, 0.17, shape="hex", fill="A6A6A6", line="7F7F7F", name="Degrader_SMARCA2_ligand")
    lig2 = f.box(8.72, yu + 0.02, 0.11, 0.11, shape="ellipse", fill="A6A6A6", line="7F7F7F", name="Degrader_VHL_ligand")
    f.line((lig1, "r"), (lig2, "l"), color="7F7F7F", lw=1.5, name="Degrader_linker")
    vhl = f.box(8.86, yu - 0.20, 0.80, 0.40, "VHL", shape="ellipse", fill="BFBFBF", line="7F7F7F", lw=1.0,
                bold=True, name="VHL")
    for x in (9.02, 9.27):
        f.tag(x, yu - 0.26, "Ub", d=0.27, name="Ub_on_VHL")
    f.label(8.55, 1.03, "SMARCA2 degrader (PRT3789)", name="Label_degrader")
    cv.begin_group()
    frag = dict(shape="ellipse", fill="D9CBA3", line="8C7B4F", lw=0.75)
    first = f.box(10.55, yu - 0.07, 0.20, 0.14, name="Fragment", **frag)
    for x, y, w, h in ((10.82, yu - 0.26, 0.17, 0.12), (10.88, yu + 0.10, 0.22, 0.14),
                       (11.12, yu - 0.10, 0.16, 0.16), (11.30, yu - 0.30, 0.20, 0.13),
                       (11.38, yu + 0.08, 0.15, 0.12), (11.62, yu - 0.12, 0.18, 0.13)):
        f.box(x, y, w, h, name="Fragment", **frag)
    for x, y, dx, dy in ((10.70, yu + 0.27, 0.16, -0.07), (11.14, yu + 0.22, 0.18, 0.06),
                         (11.02, yu - 0.26, 0.15, 0.07), (11.58, yu + 0.20, 0.16, -0.08)):
        f.line((x, y), (x + dx, y + dy), kind="curve", color="4A4E69", lw=1.5, name="DNA_fragment")
    cv.end_group("Degraded_fragments")
    f.arrow((vhl, "r"), (first, "l"), name="Arrow_to_degradation")

    # --- lower branch: no SMARCA2 -> no residual cBAF
    yl = 1.13
    s2x = f.box(4.00, yl - 0.16, 0.98, 0.32, "SMARCA2", shape="ellipse", fill=PINK, line=PINK_EDGE, lw=1.0,
                name="SMARCA2_lost")
    f.cross(4.49, yl, 0.56, name="SMARCA2_lost_cross")
    f.label(5.58, yl, "(cBAF absent)", name="Label_cBAF_absent")

    # --- trunk + two branches (both glued to the cBAF body)
    xf = 3.62
    bx = 1.12 + 1.50
    f.arrow((body, "r"), (s2, "l"), kind="elbow", adj=(xf - bx) / (7.20 - bx), name="Arrow_branch_degrader")
    f.arrow((body, "r"), (s2x, "l"), kind="elbow", adj=(xf - bx) / (4.00 - bx), name="Arrow_branch_cBAF_absent")

    f.label(cw - 0.12 - 2.45, 1.31, "Evidence: human target engagement confirmed, clinical development paused",
            italic=True, w=4.90, align="r", name="Evidence")
    cv.end_group("Chromatin_context")


def build(path):
    cv = Canvas(W, H)
    add_label(cv, W / 2, 0.31, "Genetic context determines acetylation dependency in NSCLC",
              w=12.9, h=0.52, size=28, bold=True, name="Title")
    panel_writer(cv)
    panel_eraser(cv)
    panel_reader(cv)
    chromatin_strip(cv)
    add_box(cv, PX0, BY, W - 2 * PX0, BH,
            "The genotype, not the abundance of the target, determines which intervention applies.",
            fill=CONCL, line=None, size=18, bold=True, name="Bottom_conclusion_bar")
    problems = cv.audit()
    cv.save(path)
    return cv, problems


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "figure1_mechanism.pptx"
    cv, _ = build(out)
    print("saved", out)
    for depth, name, n in cv.groups:
        if depth <= 2 and not name.startswith("Nucleosome"):
            print("  " * depth + f"group {name}: {n} items")
