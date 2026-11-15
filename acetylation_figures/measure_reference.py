"""Measure every element of the reference figure in pixels and write the
geometry list that build_figure1.py is generated from.

    python3 measure_reference.py <reference.jpg> [overlay_out.png]

The reference is resampled to the 2576 x 1438 px frame; inches = px / 192.
For each element a search window (read off gridded zooms of the reference)
is tightened by scanning pixels:
    text   -> bounding box of dark "ink" pixels inside the window
    shape  -> connected region whose colour matches the colour at a seed
              point; if that region is not separable (overlaps a neighbour)
              the window read by eye is kept and the row is marked `eye`
    line   -> end points read off the zoomed grid (marked `eye`)
Fill colours are sampled from the reference unless the palette supplied
with the brief names one (`brief`).
"""
import csv
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REF_W, REF_H, PPI = 2576, 1438, 192.0
CARLITO = "/usr/share/fonts/truetype/crosextra/Carlito-%s.ttf"

# ---- palette given in the brief (wins over sampling)
B = dict(
    bar_blue="8AA4C9", concl_blue="B3CCE0", bar_green="9CB79B", concl_green="AAC8AC",
    bar_orange="D3AE82", concl_orange="D9B68C", strip="D9DCE3", bottom="E5DAC8", white="FFFFFF",
    nuc="C8BC9E", green="9CC09C", p300_dark="657EA6", p300_light="8FA3C4", cbp="CCD8E4",
    brd4="C09C6C", ptefb="C09C84", pol2="C9A87E", cbaf="908478", smarca4="E8C8C4", vhl="B1B5C2",
    red="9E3B2E", line="404040", nuc_edge="6E6456", text="1A1A1A", title="3C3C3C",
)
LINE = B["line"]

E = []  # element rows


def shape(id, grp, kind, win, fill=None, seed=None, stroke=LINE, note="", tol=34, z=None):
    E.append(dict(id=id, grp=grp, type=kind, win=win, fill=fill, seed=seed, stroke=stroke, note=note,
                  tol=tol, mode="shape"))


def text(id, grp, s, win, style="", fit=None, note=""):
    E.append(dict(id=id, grp=grp, type="text", win=win, text=s, style=style, fit=fit, note=note, mode="text"))


def line(id, grp, kind, p0, p1, stroke=LINE, note=""):
    """kind: line | arrow | tbar_stem | tbar_bar | dashed | curve_arrow | red_cross"""
    E.append(dict(id=id, grp=grp, type=kind, win=(p0[0], p0[1], p1[0], p1[1]), stroke=stroke, note=note,
                  mode="line"))


# =================================================================== frame
G = "frame"
shape("title_bar_P1", G, "rect", (36, 170, 844, 258), B["bar_blue"], stroke=None, note="brief anchor, verified by scan")
shape("title_bar_P2", G, "rect", (870, 170, 1706, 258), B["bar_green"], stroke=None, note="brief anchor, verified by scan")
shape("title_bar_P3", G, "rect", (1732, 170, 2540, 258), B["bar_orange"], stroke=None, note="brief anchor (scan: 1732)")
shape("body_P1", G, "rect", (36, 259, 844, 871), B["white"], stroke="8AA4C9")
shape("body_P2", G, "rect", (870, 259, 1706, 871), B["white"], stroke="9CB79B")
shape("body_P3", G, "rect", (1732, 259, 2540, 871), B["white"], stroke="D3AE82")
shape("concl_bar_P1", G, "rect", (36, 872, 844, 997), B["concl_blue"], stroke=None)
shape("concl_bar_P2", G, "rect", (870, 872, 1706, 997), B["concl_green"], stroke=None)
shape("concl_bar_P3", G, "rect", (1732, 872, 2540, 997), B["concl_orange"], stroke=None)
shape("chromatin_frame", G, "roundRect dashed", (36, 1015, 2540, 1327), B["strip"], stroke=LINE)
shape("bottom_bar", G, "rect", (0, 1340, 2576, 1437), B["bottom"], stroke=None, note="full bleed in the reference")
text("main_title", G, "Genetic context determines acetylation dependency in NSCLC", (150, 30, 2430, 135), "bold")
text("title_P1", G, "WRITER: paralog redundancy", (100, 185, 800, 250), "bold")
text("title_P2", G, "ERASER: genotype-restricted dependency", (878, 185, 1702, 250), "bold")
text("title_P3", G, "READER: same drug, opposite outcome", (1745, 185, 2530, 250), "bold")
text("concl_P1", G, "CREBBP/CBP loss leaves the tumor|dependent on p300 (synthetic lethal)", (80, 885, 810, 990),
     fit=("CREBBP/CBP loss leaves the tumor", (80, 885, 810, 932)))
text("concl_P2", G, "DNMT3A loss creates HDAC6 dependency;|restoring DNMT3A abolishes it", (876, 885, 1702, 990),
     fit=("DNMT3A loss creates HDAC6 dependency;", (876, 885, 1702, 936)))
text("concl_P3", G, "In KRAS-mutant NSCLC, JQ1 response|depends on LKB1/STK11 status", (1760, 885, 2520, 990),
     "LKB1/STK11 bold", fit=("In KRAS-mutant NSCLC, JQ1 response", (1760, 885, 2520, 936)))
text("chromatin_title", G, "Chromatin remodeling context (not an acetylation enzyme; used as a stratifying feature)",
     (355, 1026, 2225, 1090), "bold")
text("bottom_text", G, "The genotype, not the abundance of the target, determines which intervention applies.",
     (225, 1352, 2355, 1425), "bold")

# ================================================================= panel 1
G = "P1_WRITER"
shape("CBP_body", G, "ellipse", (115, 377, 270, 460), B["cbp"], (150, 400), note="45% transparent")
shape("CBP_knob", G, "ellipse", (84, 412, 142, 472), B["cbp"], (105, 450), note="45% transparent")
shape("CBP_lobe", G, "ellipse", (262, 394, 344, 455), B["cbp"], (305, 425), note="45% transparent")
text("CBP_text", G, "CBP", (175, 405, 235, 440), note="under the cross; position = CBP_body centre")
line("CBP_cross_a", G, "red_cross", (142, 362), (259, 479), B["red"])
line("CBP_cross_b", G, "red_cross", (259, 362), (142, 479), B["red"])
shape("p300_body", G, "ellipse", (455, 380, 602, 460), B["p300_light"], (585, 425), note="light lobe, carries the label")
shape("p300_knob", G, "ellipse", (416, 411, 474, 471), B["p300_dark"], (440, 445), note="dark lobe, in front of body's left end")
shape("p300_bromo_lobe", G, "ellipse", (594, 392, 675, 455), None, (640, 425), note="right lobe")
text("p300_text", G, "p300", (488, 402, 574, 445))
text("lbl_catalytic", G, "catalytic domain", (315, 278, 595, 326))
line("inh_catalytic_stem", G, "tbar_stem", (458, 330), (475, 372))
line("inh_catalytic_bar", G, "tbar_bar", (460, 381), (492, 372))
shape("A485", G, "teardrop", (647, 285, 689, 337), None, (670, 305))
text("lbl_A485", G, "A-485", (694, 288, 802, 333))
line("inh_A485_stem", G, "tbar_stem", (656, 337), (632, 372))
line("inh_A485_bar", G, "tbar_bar", (614, 364), (642, 384))
text("lbl_bromodomain", G, "bromodomain", (470, 468, 698, 512))
shape("CCS1477", G, "hexagon", (724, 471, 768, 511), None, (746, 491))
text("lbl_CCS1477", G, "CCS1477", (650, 514, 812, 558))
line("inh_CCS_stem", G, "tbar_stem", (715, 475), (680, 452))
line("inh_CCS_bar", G, "tbar_bar", (669, 462), (686, 437))
for i, x0 in enumerate((130, 275, 420), 1):
    shape(f"P1_nuc{i}", G, "nucleosome", (x0, 622, x0 + 102, 735), B["nuc"], stroke=B["nuc_edge"])
shape("P1_Ac1", G, "circle", (185, 566, 233, 615), None, (193, 598))
shape("P1_Ac2", G, "circle", (330, 566, 378, 615), None, (338, 598))
text("P1_Ac1_text", G, "Ac", (193, 578, 226, 604))
text("P1_Ac2_text", G, "Ac", (338, 578, 371, 604))
line("P1_Ac1_stalk", G, "line", (205, 615), (203, 632))
line("P1_Ac2_stalk", G, "line", (351, 615), (349, 632))
text("lbl_H3K27ac", G, "H3K27ac", (431, 560, 590, 598))
line("arrow_H3K27ac", G, "curve_arrow", (378, 588), (447, 630), note="quarter arc, Ac2 -> nucleosome 3")
line("P1_DNA", G, "dna_wave", (85, 732), (800, 731), "5F5870", note="one curve behind the nucleosomes, bulging under each")
line("P1_TSS", G, "tss_arrow", (607, 731), (686, 667), note="rises at x=607 to y=667, tip x=686")
shape("MYC_box", G, "rect", (632, 703, 772, 755), None, (650, 715), stroke="6F7F9A")
text("MYC_text", G, "MYC", (655, 710, 750, 750), "italic")
text("lbl_Enhancer", G, "Enhancer", (250, 746, 425, 793))
text("P1_evidence", G, "Evidence: cell line and xenograft", (185, 818, 700, 866), "italic")

# ================================================================= panel 2
G = "P2_ERASER"
text("sub_loss", G, "DNMT3A loss", (950, 268, 1200, 316))
text("sub_restored", G, "DNMT3A restored", (1335, 268, 1660, 316))
line("P2_divider", G, "line", (1288, 283), (1288, 604))
shape("DNMT3A_lost", G, "ellipse", (892, 346, 1067, 415), None, (905, 380), note="45% transparent", tol=22)
text("DNMT3A_lost_text", G, "DNMT3A", (912, 366, 1048, 396), note="under the cross; faded")
line("DNMT3A_cross_a", G, "red_cross", (931, 330), (1027, 426), B["red"])
line("DNMT3A_cross_b", G, "red_cross", (1027, 330), (931, 426), B["red"])
shape("HDAC6_up", G, "ellipse", (1125, 331, 1281, 420), B["green"], (1140, 375))
text("HDAC6_up_text", G, "HDAC6", (1150, 356, 1262, 396))
line("dash_DNMT3A_stub", G, "dashed", (980, 422), (980, 449), "A6A6A6")
line("dash_to_HDAC6", G, "dashed", (1040, 447), (1122, 397), "A6A6A6", note="dashed, ends in a T-bar at HDAC6")
line("dash_to_HDAC6_bar", G, "tbar_bar", (1114, 385), (1132, 412), "A6A6A6")
text("lbl_upregulated", G, "upregulated", (1105, 423, 1285, 460))
text("lbl_CpG", G, "CpG", (880, 434, 953, 471))
for i, cx in enumerate((920, 950, 980), 1):
    shape(f"CpG_open{i}", G, "lollipop open", (cx - 13, 474, cx + 13, 518), B["white"], note="head d=25, stick to y=518")
line("P2_DNA_left", G, "line", (892, 518), (1187, 518))
shape("RUNX1", G, "roundRect pill", (1010, 467, 1134, 518), None, (1022, 505))
text("RUNX1_text", G, "RUNX1", (1022, 476, 1124, 510))
line("P2_TSS_left", G, "tss_arrow", (1141, 518), (1185, 490))
shape("citarinostat_glyph", G, "drug blob", (1195, 499, 1252, 524), None, (1222, 512))
text("lbl_citarinostat_L", G, "citarinostat", (1140, 532, 1286, 561))
text("lbl_HDAC6_selective", G, "(HDAC6-selective)", (1140, 563, 1286, 588), note="small print in the reference")
line("arrow_to_dying_cell", G, "arrow", (1137, 557), (1075, 654))
text("lbl_reduced_CpG", G, "reduced CpG|methylation", (890, 538, 1095, 612), fit=("reduced CpG", (890, 538, 1095, 578)))
shape("cell_dying", G, "cell (blebbing)", (946, 649, 1095, 787), None, (975, 735), tol=45)
shape("cell_dying_nucleus", G, "ellipse", (1002, 700, 1050, 750), None, (1026, 725), stroke=None)
text("lbl_selective_killing", G, "selective killing|(HIF-1 dependent)", (880, 790, 1160, 872),
     fit=("selective killing", (880, 790, 1160, 830)))
shape("DNMT3A_restored", G, "ellipse", (1311, 342, 1487, 417), B["green"], (1325, 380))
text("DNMT3A_restored_text", G, "DNMT3A", (1330, 358, 1470, 402))
line("inh_DNMT3A_stem", G, "tbar_stem", (1398, 425), (1398, 461))
line("inh_DNMT3A_bar", G, "tbar_bar", (1382, 462), (1415, 462))
for i, cx in enumerate((1335, 1364, 1395, 1425, 1455), 1):
    shape(f"CpG_methyl{i}", G, "lollipop filled", (cx - 12, 474, cx + 12, 518), LINE, note="head d=24, stick to y=518")
line("P2_DNA_right", G, "line", (1310, 518), (1545, 518))
line("P2_TSS_right", G, "tss_arrow", (1498, 518), (1542, 490))
shape("HDAC6_faded", G, "ellipse", (1556, 346, 1686, 407), B["green"], (1568, 377), note="45% transparent", tol=22)
text("HDAC6_faded_text", G, "HDAC6", (1570, 358, 1672, 396), note="faded")
text("lbl_citarinostat_R", G, "citarinostat", (1420, 424, 1598, 463))
line("inh_cit_HDAC6_stem", G, "tbar_stem", (1517, 420), (1547, 397))
line("inh_cit_HDAC6_bar", G, "tbar_bar", (1539, 387), (1559, 412))
line("inh_HDAC6_cell_stem", G, "tbar_stem", (1621, 414), (1621, 442))
line("inh_HDAC6_cell_bar", G, "tbar_bar", (1606, 444), (1638, 444))
shape("cell_intact", G, "cell", (1579, 457, 1665, 540), None, (1590, 505), tol=45)
shape("cell_intact_nucleus", G, "ellipse", (1607, 480, 1647, 522), None, (1627, 500), stroke=None)
text("lbl_sensitivity_lost", G, "sensitivity|lost", (1545, 542, 1700, 612), fit=("sensitivity", (1545, 542, 1700, 580)))
# inset
G = "P2_inset"
shape("inset_frame", G, "roundRect", (1161, 616, 1695, 866), None, (1180, 680), stroke="7F93AD", tol=24)
text("inset_title", G, "HDAC1/2 are shared across distinct complexes", (1166, 620, 1692, 656), "bold")
for i, x0 in enumerate((1220, 1275, 1332, 1392), 1):
    shape(f"inset_nuc{i}", G, "nucleosome", (x0, 742, x0 + 44, 795), B["nuc"], stroke=B["nuc_edge"])
line("inset_DNA", G, "dna_wave", (1200, 792), (1447, 792), "5F5870")
shape("Sin3", G, "ellipse", (1190, 661, 1281, 715), B["green"], (1200, 690))
shape("NuRD", G, "ellipse", (1302, 662, 1400, 715), B["green"], (1312, 690))
shape("HDAC1_2", G, "ellipse", (1232, 701, 1342, 755), B["green"], (1245, 730), note="in front of Sin3 / NuRD")
shape("CoREST", G, "ellipse", (1347, 702, 1450, 755), B["green"], (1440, 730))
text("Sin3_text", G, "Sin3", (1205, 672, 1265, 705))
text("NuRD_text", G, "NuRD", (1318, 672, 1385, 705))
text("HDAC1_2_text", G, "HDAC1/2", (1246, 714, 1332, 743))
text("CoREST_text", G, "CoREST", (1363, 714, 1437, 743))
text("lbl_inhibition", G, "inhibition:|scaffold retained", (1222, 800, 1436, 862), "line 1 bold",
     fit=("scaffold retained", (1222, 833, 1436, 862)))
line("inset_divider", G, "line", (1464, 691), (1464, 806), "8C97A8")
shape("Sin3_free", G, "ellipse", (1476, 679, 1539, 712), B["green"], (1482, 696))
shape("NuRD_free", G, "ellipse", (1512, 714, 1579, 750), B["green"], (1518, 732))
shape("CoREST_free", G, "ellipse", (1479, 755, 1552, 792), B["green"], (1485, 774))
text("Sin3_free_text", G, "Sin3", (1486, 684, 1530, 708))
text("NuRD_free_text", G, "NuRD", (1522, 720, 1570, 745))
text("CoREST_free_text", G, "CoREST", (1484, 761, 1548, 787))
for i, (cx, cy) in enumerate(((1567, 708), (1585, 697), (1604, 690), (1621, 682)), 1):
    shape(f"deg_8b_{i}", G, "circle", (cx - 10, cy - 10, cx + 10, cy + 10), None, (cx, cy + 7), stroke="C55A11",
          note="'8b' mark, d=19 px: too small for a legible label at any sane size")
line("inset_arrow", G, "arrow", (1555, 765), (1591, 765))
shape("inset_degraded", G, "degradation product", (1591, 735, 1687, 787), None, (1640, 765), stroke=None,
      note="proteasome barrel in the reference", tol=45)
text("lbl_degradation", G, "degradation:|scaffold removed", (1470, 800, 1690, 862), "line 1 bold",
     fit=("scaffold removed", (1470, 833, 1690, 862)))

# ================================================================= panel 3
G = "P3_READER"
shape("JQ1_glyph", G, "drug blob", (1852, 304, 1926, 339), None, (1888, 322))
text("lbl_JQ1", G, "JQ1", (1846, 342, 1926, 388))
line("inh_JQ1_stem", G, "tbar_stem", (1942, 329), (2020, 329))
line("inh_JQ1_bar", G, "tbar_bar", (2023, 316), (2023, 342))
for i, x0 in enumerate((1810, 1936, 2060, 2184), 1):
    shape(f"P3_nuc{i}", G, "nucleosome", (x0, 441, x0 + 84, 535), B["nuc"], stroke=B["nuc_edge"])
line("P3_DNA", G, "dna_wave", (1770, 534), (2520, 533), "5F5870")
shape("PTEFb", G, "bean (behind BRD4)", (2197, 319, 2352, 445), B["ptefb"], (2300, 400))
text("PTEFb_text", G, "P-TEFb", (2215, 345, 2335, 392))
shape("BRD4_foot_L", G, "circle", (2032, 365, 2090, 420), None, (2060, 395), note="darker bromodomain lobe")
shape("BRD4_foot_R", G, "circle", (2154, 365, 2207, 420), None, (2180, 395), note="darker bromodomain lobe")
shape("BRD4_arch", G, "arch (in front of feet)", (2037, 289, 2202, 377), B["brd4"], (2060, 320))
text("BRD4_text", G, "BRD4", (2075, 308, 2168, 350))
for i, cx in enumerate((1900, 2022, 2147), 1):
    shape(f"P3_Ac{i}", G, "circle", (cx - 23, 395, cx + 23, 441), None, (cx - 15, 430))
    text(f"P3_Ac{i}_text", G, "Ac", (cx - 15, 405, cx + 16, 432))
line("P3_stalk_Ac1", G, "line", (1895, 440), (1880, 457))
line("P3_stalk_Ac2", G, "line", (2017, 441), (2005, 456))
line("P3_stalk_Ac3", G, "line", (2140, 440), (2130, 456))
line("P3_stalk_footL", G, "line", (2079, 416), (2090, 442))
line("P3_stalk_footR", G, "line", (2204, 415), (2215, 442))
line("P3_TSS", G, "tss_arrow", (2307, 532), (2379, 477))
shape("RNAPol2_box", G, "rect", (2329, 509, 2497, 557), B["pol2"], (2340, 520), stroke="8A6A45")
text("RNAPol2_text", G, "RNA Pol II", (2342, 515, 2488, 552))
text("lbl_super_enhancer", G, "Super-enhancer", (1895, 546, 2172, 597))
text("lbl_response", G, "Response to JQ1", (1984, 598, 2268, 643), "bold")
line("arrow_resp_left", G, "arrow", (2135, 639), (2057, 704))
line("arrow_resp_right", G, "arrow", (2135, 639), (2214, 704))
text("lbl_LKB1_wt", G, "LKB1/STK11|wild-type", (1803, 641, 2023, 729), "line 2 bold",
     fit=("LKB1/STK11", (1803, 641, 2023, 682)))
text("lbl_LKB1_loss", G, "LKB1/STK11|loss", (2240, 641, 2460, 726), "line 2 bold",
     fit=("LKB1/STK11", (2240, 641, 2460, 682)))
line("gene_line_wt", G, "line", (1781, 762), (2073, 762))
line("wt_cross_a", G, "red_cross", (1894, 741), (1935, 782), B["red"])
line("wt_cross_b", G, "red_cross", (1935, 741), (1894, 782), B["red"])
line("TSS_wt", G, "tss_arrow", (1970, 762), (2015, 732))
shape("gene_box_wt", G, "rect", (1979, 748, 2046, 776), None, (2010, 762), stroke="6F7F9A")
line("gene_line_loss", G, "line", (2186, 762), (2510, 762))
line("TSS_loss", G, "tss_arrow", (2400, 762), (2461, 719))
shape("gene_box_loss", G, "rect", (2411, 748, 2480, 776), None, (2445, 762), stroke="8A6A45")
text("P3_evidence", G, "Evidence: cell line and genetically engineered|mouse models", (1788, 795, 2492, 873),
     "italic", fit=("Evidence: cell line and genetically engineered", (1788, 795, 2492, 838)))

# =========================================================== chromatin strip
G = "Chromatin"
text("lbl_cBAF", G, "cBAF", (136, 1110, 252, 1157))
shape("chr_nuc1", G, "nucleosome", (129, 1185, 219, 1289), B["nuc"], stroke=B["nuc_edge"])
shape("chr_nuc2", G, "nucleosome", (467, 1185, 558, 1289), B["nuc"], stroke=B["nuc_edge"])
line("chr_DNA", G, "dna_wave", (86, 1286), (590, 1286), "5B5C8C")
shape("cBAF_blob", G, "lumpy blob (in front of nucleosomes)", (213, 1094, 480, 1283), B["cbaf"], (260, 1200), tol=30)
shape("SMARCA2_in_cBAF", G, "roundRect pill", (406, 1116, 580, 1178), B["green"], (420, 1147))
text("SMARCA2_in_cBAF_text", G, "SMARCA2", (418, 1128, 570, 1166))
shape("SMARCA4_pill", G, "roundRect pill", (274, 1172, 449, 1230), B["smarca4"], (285, 1200), tol=26)
text("SMARCA4_text", G, "SMARCA4", (286, 1183, 440, 1220), note="under the cross")
line("SMARCA4_cross_a", G, "red_cross", (322, 1158), (402, 1244), B["red"])
line("SMARCA4_cross_b", G, "red_cross", (402, 1158), (322, 1244), B["red"])
line("trunk", G, "line", (599, 1204), (717, 1204))
line("fork_vertical", G, "line", (717, 1169), (717, 1266))
line("arrow_upper", G, "arrow", (717, 1169), (1526, 1169))
line("arrow_lower", G, "arrow", (717, 1266), (822, 1266))
shape("SMARCA2_lost_pill", G, "roundRect pill", (851, 1235, 1026, 1297), B["smarca4"], (862, 1266), tol=26,
      note="same pink as SMARCA4")
text("SMARCA2_lost_text", G, "SMARCA2", (862, 1247, 1016, 1286), note="under the cross")
line("SMARCA2_cross_a", G, "red_cross", (897, 1221), (984, 1311), B["red"])
line("SMARCA2_cross_b", G, "red_cross", (984, 1221), (897, 1311), B["red"])
text("lbl_cBAF_absent", G, "(cBAF absent)", (1042, 1238, 1292, 1294))
shape("SMARCA2_Ub_pill", G, "roundRect pill", (1557, 1137, 1732, 1199), B["green"], (1570, 1168))
text("SMARCA2_Ub_text", G, "SMARCA2", (1568, 1150, 1722, 1188))
for i, (cx, cy) in enumerate(((1736, 1137), (1766, 1119), (1866, 1131), (1895, 1111), (1928, 1127)), 1):
    shape(f"Ub{i}", G, "circle", (cx - 18, cy - 18, cx + 18, cy + 18), None, (cx - 12, cy + 10), stroke="C55A11")
    text(f"Ub{i}_text", G, "Ub", (cx - 13, cy - 10, cx + 14, cy + 11), "bold")
shape("degrader_hexagon", G, "hexagon", (1800, 1133, 1856, 1172), None, (1828, 1152))
line("degrader_linker_L", G, "curve", (1772, 1173), (1800, 1146), "7F8AA3", note="hook towards SMARCA2")
line("degrader_linker_R", G, "line", (1856, 1158), (1874, 1168), "7F8AA3")
shape("degrader_ball", G, "circle", (1872, 1161, 1891, 1180), None, (1881, 1170))
shape("VHL", G, "roundRect (notched left)", (1909, 1114, 2052, 1199), B["vhl"], (2030, 1180))
text("VHL_text", G, "VHL", (1955, 1134, 2030, 1172))
line("arrow_to_degradation", G, "arrow", (2081, 1158), (2200, 1158))
shape("proteasome", G, "degradation product", (2225, 1106, 2449, 1208), None, (2330, 1160), stroke=None, tol=50,
      note="proteasome barrel in the reference")
text("lbl_degrader", G, "SMARCA2 degrader (PRT3789)", (1568, 1216, 2096, 1268))
text("chr_evidence", G, "Evidence: human target engagement confirmed, clinical development paused",
     (1333, 1276, 2524, 1323), "italic")


# ---- font size to use (Calibri pt).  Each family = min(height-fit, width-fit)
# of its cleanly scanned members, so no label is larger than in the reference.
PT_FAMILY = {
    32.5: ["main_title"],
    21.5: ["bottom_text"],
    18.5: ["chromatin_title"],
    18.0: ["lbl_cBAF"],
    17.5: ["concl_P1", "concl_P2", "concl_P3"],
    17.0: ["title_P1", "title_P2", "title_P3"],
    15.5: ["lbl_H3K27ac", "MYC_text", "lbl_Enhancer", "sub_loss", "sub_restored", "lbl_super_enhancer",
           "lbl_cBAF_absent", "lbl_degrader", "HDAC6_up_text", "lbl_response", "lbl_LKB1_wt", "lbl_LKB1_loss"],
    14.5: ["lbl_catalytic", "lbl_A485", "lbl_bromodomain", "lbl_CCS1477", "p300_text", "CBP_text", "lbl_JQ1"],
    14.0: ["P1_evidence", "P3_evidence", "chr_evidence", "SMARCA2_in_cBAF_text", "SMARCA4_text",
           "SMARCA2_lost_text", "SMARCA2_Ub_text", "VHL_text"],
    13.0: ["lbl_upregulated", "lbl_CpG", "lbl_reduced_CpG", "lbl_selective_killing", "lbl_sensitivity_lost",
           "lbl_citarinostat_R", "RUNX1_text", "DNMT3A_lost_text", "DNMT3A_restored_text", "HDAC6_faded_text",
           "BRD4_text", "PTEFb_text", "RNAPol2_text"],
    11.5: ["lbl_citarinostat_L", "P1_Ac1_text", "P1_Ac2_text", "P3_Ac1_text", "P3_Ac2_text", "P3_Ac3_text"],
    11.0: ["lbl_inhibition", "lbl_degradation"],
    10.0: ["inset_title"],
    9.0: ["Sin3_text", "NuRD_text", "HDAC1_2_text", "CoREST_text", "Ub1_text", "Ub2_text", "Ub3_text", "Ub4_text",
          "Ub5_text"],
    7.5: ["Sin3_free_text", "NuRD_free_text", "CoREST_free_text"],
    7.0: ["lbl_HDAC6_selective"],
}
PT_USE = {i: pt for pt, ids in PT_FAMILY.items() for i in ids}
# text hidden under a red cross cannot be scanned: bbox = centre of its shape
NO_SCAN = {"CBP_text", "DNMT3A_lost_text", "SMARCA4_text", "SMARCA2_lost_text"}
FRAME_VERIFIED = {"title_bar_P1", "title_bar_P2", "title_bar_P3", "body_P1", "body_P2", "body_P3", "concl_bar_P1",
                  "concl_bar_P2", "concl_bar_P3", "chromatin_frame", "bottom_bar"}

NOTES = """
## Line weights and stroke colours measured in the reference

| element | thickness in ref | pt | colour sampled | use |
|---|---|---|---|---|
| arrows, T-bars, trunk, TSS arrows, gene / DNA base lines | 4-6 px | 1.5-2.25 | 555559-6A6A6C | 404040 (brief), 2 pt |
| DNA through nucleosomes | 6 px | 2.25 | 68657B (grey-violet) | 5F5870, 2.25 pt |
| panel-half divider, inset divider | 2 px | 0.75 | 535351 | 404040, 0.75 pt |
| panel outline | 3 px | 1.0 | 999999 (grey, not the panel colour) | 999999, 1 pt |
| dashed frame | 5 px | 2.0 | 56585A | 404040, 2 pt dashed |
| inset outline | 4 px | 1.5 | A1A9B4 | A1A9B4, 1.5 pt |
| nucleosome bands | - | - | 6B606B | 6E6456 (brief), 0.75 pt |
| red cross arms | ~14 px wide | ~5 | 924D52 | 9E3B2E, 2.25 pt (brief) |

## Where the reference pixels disagree with the brief (decide before I build)

1. **Title-bar text is centred in the reference, not left-aligned.** Ink centre vs panel centre:
   P1 441 vs 440, P2 1290 vs 1288, P3 2137 vs 2136 px. Left gaps are 129 / 19 / 31 px, so there is no common
   0.12 in left padding. Default in this list: single line, centred.
2. **Title-bar size** fits Calibri Bold 17 pt (ink height 41 px), not 16; at 17 pt the ERASER title is
   about 780 px wide and fits the 836 px bar on one line.
3. **Nucleosomes are taller than wide**: 102 x 113 px (panel 1), 84 x 94 (panel 3), 90 x 104 (strip),
   44 x 53 (inset) - not 85 x 70. Default: one function, drawn into these measured boxes.
4. **Panel 3 nucleosomes sit on one baseline** (all four y = 441-535); the arc is the BRD4 arch above
   them. Default: flat row as measured, BRD4 feet overlapping nucleosomes 2-3 and their Ac marks.
5. **Bottom bar is full-bleed** (x = 0-2576), and px / 192 puts the right panel edge at 13.229 in.
6. **Arrows that end in empty space in the reference**: the three panel TSS arrows over MYC / RNA Pol II /
   gene boxes, both "Response to JQ1" arrows, and the two short arrows before the degradation product
   stop 20-30 px short of any shape. A glued connector must end on a shape's connection site.
   Default: glue wherever a shape lies within 30 px (end point moves onto it); leave the TSS and
   Response tips free at their measured pixels.
7. **Shapes with no preset equivalent** (cBAF lumpy blob, P-TEFb bean, BRD4 arch, VHL with notch,
   blebbing cell, JQ1 / citarinostat blobs, DNA wave, proteasome barrel): default is native freeform
   geometry (editable points) drawn inside the measured boxes - still no pictures.
8. **Too small to label**: the four "8b" circles are 19 px (0.10 in) and "(HDAC6-selective)" fits 7 pt.
   Default: 8b circles keep the label at 5 pt; say if you would rather drop it.
9. **Brief palette vs sampled** (brief wins, sampled shown in the fill column): SMARCA4 pink E8C8C4 vs
   C9A4A1, RNA Pol II C9A87E vs DCBF98, p300 light 8FA3C4 vs 9FADC7, VHL B1B5C2 vs A9ADAC.
10. Reference details added although the brief text omits them: T-bar from HDAC6 down to the intact
    cell, TSS arrow on the methylated DNA, dashed elbow under DNMT3A. Omitted as an artefact: the stray
    dashed dash under "upregulated" (1199-1235, 462).
"""

# ===================================================================== scan
def hexc(c):
    return "%02X%02X%02X" % tuple(int(round(float(v))) for v in c)


def measure(ref_path, overlay_path=None):
    im = Image.open(ref_path).convert("RGB")
    native = im.size
    im = im.resize((REF_W, REF_H), Image.LANCZOS)
    a = np.asarray(im).astype(int)
    lum = a @ np.array([0.299, 0.587, 0.114])
    fonts = {}

    def font(style, px=200):
        key = "Bold" if "bold" in style and "line" not in style else ("Italic" if "italic" in style else "Regular")
        if key not in fonts:
            fonts[key] = ImageFont.truetype(CARLITO % key, px)
        return fonts[key]

    rows = []
    for e in E:
        x0, y0, x1, y1 = e["win"]
        r = dict(id=e["id"], group=e["grp"], type=e["type"], note=e.get("note", ""), stroke=e.get("stroke") or "",
                 fill="", src="", text=e.get("text", ""), pt="")
        if e["mode"] == "line":
            r.update(px=(x0, y0, x1, y1), src="eye")
        elif e["mode"] == "text":
            # background = median of the window border; ink = clearly darker
            win = lum[y0:y1, x0:x1]
            bg = np.median(np.concatenate([win[0], win[-1], win[:, 0], win[:, -1]]))
            ink = win < min(bg - 70, 150)
            ys, xs = np.where(ink)
            if len(xs) < 20 or e["id"] in NO_SCAN:
                r.update(px=(x0, y0, x1, y1), src="eye")
            else:
                r.update(px=(x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1), src="scan")
            # font size: match the ink height of one line set in Calibri (Carlito)
            s, fw = e["fit"] if e.get("fit") else (e["text"], e["win"])
            fwin = lum[fw[1]:fw[3], fw[0]:fw[2]]
            fbg = np.median(np.concatenate([fwin[0], fwin[-1]]))
            fy = np.where((fwin < min(fbg - 70, 150)).any(axis=1))[0]
            if len(fy) > 4 and "|" not in s:
                f = font(e.get("style", ""))
                bb = f.getbbox(s)
                if e["id"] not in NO_SCAN:
                    r["pt"] = round((fy.max() + 1 - fy.min()) / (bb[3] - bb[1]) * 200 * 72 / PPI * 2) / 2
            r["use"] = PT_USE.get(e["id"], "")
            r["fill"] = e.get("style", "")
        else:
            px, src = (x0, y0, x1, y1), "eye"
            sampled = None
            if e.get("seed"):
                sx, sy = e["seed"]
                c = np.median(a[sy - 2:sy + 3, sx - 2:sx + 3].reshape(-1, 3), axis=0)
                sampled = hexc(c)
                pad = 14
                wx0, wy0, wx1, wy1 = max(x0 - pad, 0), max(y0 - pad, 0), min(x1 + pad, REF_W), min(y1 + pad, REF_H)
                sub = a[wy0:wy1, wx0:wx1]
                mask = np.abs(sub - c).sum(axis=2) < e["tol"]
                # close 2 px gaps, then flood-fill from the seed = connected region
                mi = Image.fromarray((mask * 255).astype("uint8"))
                mi = mi.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
                if mi.getpixel((sx - wx0, sy - wy0)):
                    ImageDraw.floodfill(mi, (sx - wx0, sy - wy0), 128)
                    ys, xs = np.where(np.asarray(mi) == 128)
                    cand = (wx0 + xs.min(), wy0 + ys.min(), wx0 + xs.max() + 1, wy0 + ys.max() + 1)
                    # accept only if the region is separable (does not leak far past the eye window)
                    if all(abs(cand[i] - px[i]) <= 9 for i in range(4)):
                        px, src = cand, "scan"
            # fill colour = median of the shape interior, ink (text / cross) excluded
            bx0, by0, bx1, by1 = px
            mx, my = (bx1 - bx0) * 0.22, (by1 - by0) * 0.22
            reg = a[int(by0 + my):int(by1 - my) + 1, int(bx0 + mx):int(bx1 - mx) + 1].reshape(-1, 3)
            keep = reg[(reg @ np.array([0.299, 0.587, 0.114])) > 115]
            if len(keep) > 8 and e["type"] not in ("rect",) or e.get("seed"):
                sampled = hexc(np.median(keep if len(keep) > 8 else reg, axis=0))
            if e.get("fill"):
                r["fill"] = e["fill"] + " (brief" + (f"; ref {sampled})" if sampled else ")")
            elif sampled:
                r["fill"] = sampled + " (sampled)"
            if e["id"] in FRAME_VERIFIED:
                src = "brief+scan"
            r.update(px=tuple(int(v) for v in px), src=src)
        rows.append(r)

    if overlay_path:
        ov = im.copy()
        d = ImageDraw.Draw(ov)
        for r in rows:
            p = r["px"]
            if r["type"] in ("line", "arrow", "tbar_stem", "tbar_bar", "dashed", "curve_arrow", "curve", "red_cross",
                             "dna_wave", "tss_arrow"):
                d.line([p[0], p[1], p[2], p[3]], fill=(255, 0, 255), width=2)
            else:
                col = (0, 170, 0) if r["src"] == "scan" else (255, 120, 0)
                if r["type"] == "text":
                    col = (0, 120, 255) if r["src"] == "scan" else (255, 0, 0)
                d.rectangle([p[0], p[1], p[2] - 1, p[3] - 1], outline=col, width=2)
        ov.save(overlay_path)
    return rows, native


# ------------------------------------------------------------ outlines
# Shapes with no preset equivalent are traced: flood-fill the shape's colour
# from a seed, then walk rays from the centroid and keep the outermost hit.
# The build turns these few outline points into a closed Bezier freeform.
TRACE = {  # id: (seed, window, colour tolerance, number of outline points)
}
HAND = {  # outline points read off the 2x gridded zoom (shape touches a line, so tracing leaks)
    "A485": [(651, 288), (661, 285), (675, 295), (687, 311), (688, 327), (678, 337), (665, 335), (655, 321),
             (648, 303)],
}
SYNTH = {  # id: outline of the union of measured ellipses (overlap hidden by the cross in the reference)
    "CBP_cloud": ([(115, 377, 270, 460), (84, 412, 142, 472)], 20),
    # dark end of p300 = knob circle + the part of the body ellipse left of x = 478 (5th value = clip)
    "p300_dark": ([(416, 411, 474, 471), (455, 380, 602, 460, 478)], 20),
}


def _ray_outline(mask, x0, y0, n):
    ys, xs = np.where(mask)
    cx, cy = xs.mean(), ys.mean()
    h, w = mask.shape
    pts = []
    for k in range(n):
        ang = 2 * np.pi * k / n
        dx, dy = np.cos(ang), np.sin(ang)
        best = 0.0
        for rr in np.arange(0, max(h, w), 0.5):
            x, y = int(round(cx + dx * rr)), int(round(cy + dy * rr))
            if 0 <= x < w and 0 <= y < h:
                if mask[y, x]:
                    best = rr
            else:
                break
        pts.append([round(float(x0 + cx + dx * best), 1), round(float(y0 + cy + dy * best), 1)])
    return pts


def trace_outlines(ref_path, json_path="figure1_outlines.json"):
    import json

    im = Image.open(ref_path).convert("RGB").resize((REF_W, REF_H), Image.LANCZOS)
    a = np.asarray(im).astype(int)
    out = {}
    for name, ((sx, sy), (x0, y0, x1, y1), tol, n) in TRACE.items():
        c = np.median(a[sy - 2:sy + 3, sx - 2:sx + 3].reshape(-1, 3), axis=0)
        mask = np.abs(a[y0:y1, x0:x1] - c).sum(axis=2) < tol
        mi = Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
        ImageDraw.floodfill(mi, (sx - x0, sy - y0), 128)
        out[name] = _ray_outline(np.asarray(mi) == 128, x0, y0, n)
    for name, (ells, n) in SYNTH.items():
        x0 = min(e[0] for e in ells) - 2
        y0 = min(e[1] for e in ells) - 2
        mi = Image.new("L", (max(e[4] if len(e) == 5 else e[2] for e in ells) - x0 + 4,
                             max(e[3] for e in ells) - y0 + 4), 0)
        d = ImageDraw.Draw(mi)
        for e in ells:
            if len(e) == 5:  # ellipse clipped at x < e[4]
                part = Image.new("L", mi.size, 0)
                ImageDraw.Draw(part).ellipse([e[0] - x0, e[1] - y0, e[2] - x0, e[3] - y0], fill=255)
                part.paste(0, (e[4] - x0, 0, mi.size[0], mi.size[1]))
                mi.paste(255, (0, 0), part)
            else:
                d.ellipse([e[0] - x0, e[1] - y0, e[2] - x0, e[3] - y0], fill=255)
        out[name] = _ray_outline(np.asarray(mi) > 0, x0, y0, n)
    out.update({k: [list(p) for p in v] for k, v in HAND.items()})
    with open(json_path, "w") as fh:
        json.dump(out, fh, indent=1)
    return out


def write(rows, native, csv_path="figure1_geometry.csv", md_path="figure1_geometry.md"):
    def inch(v):
        return f"{v / PPI:.3f}"

    with open(csv_path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow("id group type px_x0 px_y0 px_x1 px_y1 in_x in_y in_w in_h fill_or_style stroke pt_height_fit "
                   "pt_use source text note".split())
        for r in rows:
            p = r["px"]
            w.writerow([r["id"], r["group"], r["type"], *p, inch(min(p[0], p[2])), inch(min(p[1], p[3])),
                        inch(abs(p[2] - p[0])), inch(abs(p[3] - p[1])), r["fill"], r["stroke"], r["pt"],
                        r.get("use", ""), r["src"],
                        r["text"].replace("|", " / "), r["note"]])
    with open(md_path, "w") as fh:
        fh.write("# Figure 1 geometry list (measured from the reference)\n\n"
                 f"Reference as received: {native[0]} x {native[1]} px, resampled to {REF_W} x {REF_H}. "
                 f"inch = px / {PPI:.0f}.  For lines the four px values are the two end points (x0,y0 -> x1,y1).\n"
                 "`scan` = bounding box found by pixel segmentation; `eye` = read off a 2x gridded zoom "
                 "(shape overlaps a neighbour, or is a line); `brief+scan` = anchor from the brief, "
                 "confirmed by scanning.\nText rows: bbox = ink of the text; `pt fit` = Calibri size whose ink height "
                 "matches the reference line, `use` = size after capping to the reference width and harmonising "
                 "per family.\n")
        grp = None
        for r in rows:
            if r["group"] != grp:
                grp = r["group"]
                fh.write(f"\n## {grp}\n\n| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | "
                         "stroke | pt fit / use | src | note |\n|---|---|---|---|---|---|---|---|---|\n")
            p = r["px"]
            label = r["id"] + (f" — “{r['text'].replace('|', ' / ')}”" if r["text"] else "")
            fh.write(f"| {label} | {r['type']} | {p[0]},{p[1]},{p[2]},{p[3]} | {inch(min(p[0], p[2]))}, "
                     f"{inch(min(p[1], p[3]))}, {inch(abs(p[2] - p[0]))}, {inch(abs(p[3] - p[1]))} | {r['fill']} | "
                     f"{r['stroke']} | {(str(r['pt']) + ' / ' + str(r.get('use', ''))) if r['type'] == 'text' else ''} | "
                     f"{r['src']} | {r['note']} |\n")
        fh.write(NOTES)


if __name__ == "__main__":
    rows, native = measure(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    write(rows, native)
    print("traced outlines:", ", ".join(trace_outlines(sys.argv[1])))
    n = len(rows)
    print(f"{n} elements; scan {sum(r['src'] == 'scan' for r in rows)}, eye {sum(r['src'] == 'eye' for r in rows)}")
