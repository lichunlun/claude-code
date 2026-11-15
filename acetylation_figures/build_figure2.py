"""Figure 2 - prespecified trial design flow chart (10 x 7.5 in, 4:3).

Pure flow chart: boxes + glued connectors, top to bottom.
"""
import sys

from helpers import Canvas, DARK, MID, WHITE, add_arrow, add_box, add_label, add_line

POS, NEG, LIGHT, EDGE = "8FBDB8", "D9D9D9", "F2F2F2", MID

W, H = 10.0, 7.5
L, R = 0.25, 9.75  # left / right edge of the full-width boxes
FW = R - L
CX = W / 2


def build(path):
    cv = Canvas(W, H)

    # ------------------------------------------------------------ title
    add_label(cv, CX, 0.40, "Proposed prespecified design for testing whether an acetylation "
              "dependency predicts clinical benefit in NSCLC",
              w=9.3, h=0.70, size=20, bold=True, name="Title")

    # ------------------------------------------------- layer 1: screening
    y1, h1 = 0.79, 0.76
    screening = add_box(cv, L, y1, FW, h1, [
        ("**Screening: mechanism-matched dependency assessment**", dict(size=12, align="c")),
        ("Genotype panel: SMARCA4, STK11/LKB1, CREBBP/EP300, DNMT3A", dict(bullet="•", marL=2.6, align="l")),
        ("Target protein by IHC (e.g. SMARCA2, HDAC isoform, BRD4)", dict(bullet="•", marL=2.6, align="l")),
        ("Chromatin state where feasible: H3K27ac, ATAC", dict(bullet="•", marL=2.6, align="l")),
    ], fill=WHITE, line=EDGE, size=10, name="L1_Screening")

    # ---------------------------------------------------- layer 2: strata
    y2, h2 = 1.94, 0.32
    sw = (FW - 0.2) / 2
    cv.begin_group()
    add_label(cv, CX, (y1 + h1 + y2) / 2 + 0.05,
              "**Stratification:** both strata enrolled (not enrichment-only)", size=11,
              name="Stratification_label")
    pos = add_box(cv, L, y2, sw, h2, "Biomarker-positive stratum", fill=POS, line=EDGE, size=14,
                  bold=True, name="Stratum_positive")
    neg = add_box(cv, R - sw, y2, sw, h2, "Biomarker-negative stratum", fill=NEG, line=EDGE, size=14,
                  bold=True, name="Stratum_negative")
    cv.end_group("L2_Strata")

    # ------------------------------------------------------ layer 3: arms
    y3, h3 = 2.63, 0.64
    wa, wb, gap = 2.52, 1.98, 0.15
    arms = []
    for tag, stratum, x0 in (("positive", pos, L), ("negative", neg, R - sw)):
        cv.begin_group()
        a = add_box(cv, x0, y3, wa, h3,
                    "**Arm A:** Acetylation-targeted agent + partner therapy "
                    "(ICI / platinum doublet / EGFR-TKI)",
                    fill=LIGHT, line=EDGE, size=10, name=f"ArmA_{tag}")
        b = add_box(cv, x0 + wa + gap, y3, wb, h3, ["**Arm B:**", "Partner therapy alone"],
                    fill=WHITE, line=EDGE, size=10, name=f"ArmB_{tag}")
        xm = (x0 + wa / 2 + x0 + wa + gap + wb / 2) / 2
        add_label(cv, xm, y3 - 0.14, "Randomize 1:1", size=10, name=f"Randomize_label_{tag}")
        cv.end_group(f"L3_Arms_{tag}")
        arms.append((stratum, a, b))

    # --------------------------------------------- layer 4: paired sampling
    y4, h4 = 3.57, 0.94
    cv.begin_group()
    sampling = add_box(cv, L, y4, FW, h4, "**Paired tissue sampling**", fill=LIGHT, line=EDGE,
                       size=12, anchor="t", name="Sampling_box")
    ya = y4 + 0.50  # time axis
    t0, t1, t2 = 1.35, 5.0, 8.6
    add_box(cv, 2.0, ya - 0.24, t1 - 2.0, 0.28, "Pretreatment window", fill="7F7F7F", alpha=0.35,
            line=None, size=10, anchor="t", inset=(0.05, 0.02), name="Pretreatment_window")
    add_arrow(cv, (0.85, ya), (9.5, ya), color=DARK, lw=1.25, name="Time_axis")
    for i, t in enumerate((t0, t1, t2), 1):
        add_line(cv, (t, ya - 0.07), (t, ya + 0.07), color=DARK, lw=1.25, name=f"Tick_{i}")
    yl = ya + 0.25
    add_label(cv, t0, yl, ["Baseline biopsy", "(pre-dose)"], size=10, name="Label_baseline")
    add_label(cv, t1, yl, ["On-treatment biopsy (day 8–15, during",
                           "pretreatment window, before partner therapy)"],
              size=10, name="Label_on_treatment")
    add_label(cv, t2, yl - 0.08, "Biopsy at progression", size=10, name="Label_progression")
    cv.end_group("L4_Paired_sampling")

    # ------------------------------------------ layer 5: co-primary endpoints
    y5, h5 = 4.70, 0.76
    cv.begin_group()
    endpoints = add_box(cv, L, y5, FW, h5, "**Co-primary endpoints**", fill=LIGHT, line=EDGE,
                        size=12, anchor="t", name="Endpoints_box")
    sy, sh = y5 + 0.27, h5 - 0.27 - 0.08
    sbw = (FW - 0.16 - 0.14) / 2
    add_box(cv, L + 0.08, sy, sbw, sh,
            "Pharmacodynamic endpoint: target engagement and acetylation-mark change in tumor tissue",
            fill=WHITE, line=EDGE, size=10, name="Endpoint_PD")
    add_box(cv, R - 0.08 - sbw, sy, sbw, sh, "Clinical endpoint: progression-free survival",
            fill=WHITE, line=EDGE, size=10, name="Endpoint_clinical")
    cv.end_group("L5_Coprimary_endpoints")

    # ---------------------------------------------------- layer 6: analysis
    y6, h6 = 5.65, 0.30
    analysis = add_box(cv, L, y6, FW, h6, "Prespecified analysis: biomarker × treatment interaction test",
                       fill=LIGHT, line=EDGE, size=11, name="L6_Analysis")

    # ------------------------------------------------------- layer 7: rules
    y7 = 6.14
    h7 = H - 0.1 - y7
    rules = [
        "PD change in both strata, clinical benefit confined to biomarker-positive stratum -> "
        "the dependency has predictive validity",
        "Clinical benefit in both strata -> the biomarker is not predictive (prognostic or unrelated)",
        "PD change achieved but no clinical benefit in either stratum -> target engagement is not a "
        "valid surrogate; functional dependency not established",
        "No PD change in either stratum -> exposure or schedule inadequate; the design, not the "
        "mechanism, is untested",
    ]
    interp = add_box(cv, L, y7, FW, h7,
                     [("**Prespecified interpretation rules**", dict(size=12, align="c"))]
                     + [(r, dict(number=i, hang=0.22, align="l")) for i, r in enumerate(rules, 1)],
                     fill=LIGHT, line="000000", lw=2.5, size=11, anchor="m", inset=(0.12, 0.04),
                     name="L7_Interpretation_rules")

    # ------------------------------------------------- flow arrows (top level,
    # glued at both ends so they follow whichever box / group is dragged)
    for s in (pos, neg):
        add_arrow(cv, (screening, "b"), (s, "t"), kind="elbow_v", adj=0.25, color=MID, name="Flow_stratify")
    for stratum, a, b in arms:
        for arm in (a, b):
            add_arrow(cv, (stratum, "b"), (arm, "t"), kind="elbow_v", adj=0.22, color=MID,
                      name="Flow_randomize")
    for stratum, a, b in arms:
        for arm in (a, b):
            add_arrow(cv, (arm, "b"), (sampling, "t"), kind="elbow_v", adj=0.36, color=MID,
                      name="Flow_to_sampling")
    add_arrow(cv, (sampling, "b"), (endpoints, "t"), color=MID, name="Flow_to_endpoints")
    add_arrow(cv, (endpoints, "b"), (analysis, "t"), color=MID, name="Flow_to_analysis")
    add_arrow(cv, (analysis, "b"), (interp, "t"), color=MID, name="Flow_to_rules")

    problems = cv.audit()
    cv.save(path)
    return cv, problems


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "figure2_trial_design.pptx"
    cv, _ = build(out)
    print("saved", out)
    for depth, name, n in cv.groups:
        print("  " * depth + f"group {name}: {n} items")
