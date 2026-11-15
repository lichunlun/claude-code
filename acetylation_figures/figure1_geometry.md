# Figure 1 geometry list (measured from the reference)

Reference as received: 2000 x 1116 px, resampled to 2576 x 1438. inch = px / 192.  For lines the four px values are the two end points (x0,y0 -> x1,y1).
`scan` = bounding box found by pixel segmentation; `eye` = read off a 2x gridded zoom (shape overlaps a neighbour, or is a line); `brief+scan` = anchor from the brief, confirmed by scanning.
Text rows: bbox = ink of the text; `pt fit` = Calibri size whose ink height matches the reference line, `use` = size after capping to the reference width and harmonising per family.

## frame

| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | stroke | pt fit / use | src | note |
|---|---|---|---|---|---|---|---|---|
| title_bar_P1 | rect | 36,170,844,258 | 0.188, 0.885, 4.208, 0.458 | 8AA4C9 (brief) |  |  | brief+scan | brief anchor, verified by scan |
| title_bar_P2 | rect | 870,170,1706,258 | 4.531, 0.885, 4.354, 0.458 | 9CB79B (brief) |  |  | brief+scan | brief anchor, verified by scan |
| title_bar_P3 | rect | 1732,170,2540,258 | 9.021, 0.885, 4.208, 0.458 | D3AE82 (brief) |  |  | brief+scan | brief anchor (scan: 1732) |
| body_P1 | rect | 36,259,844,871 | 0.188, 1.349, 4.208, 3.188 | FFFFFF (brief) | 8AA4C9 |  | brief+scan |  |
| body_P2 | rect | 870,259,1706,871 | 4.531, 1.349, 4.354, 3.188 | FFFFFF (brief) | 9CB79B |  | brief+scan |  |
| body_P3 | rect | 1732,259,2540,871 | 9.021, 1.349, 4.208, 3.188 | FFFFFF (brief) | D3AE82 |  | brief+scan |  |
| concl_bar_P1 | rect | 36,872,844,997 | 0.188, 4.542, 4.208, 0.651 | B3CCE0 (brief) |  |  | brief+scan |  |
| concl_bar_P2 | rect | 870,872,1706,997 | 4.531, 4.542, 4.354, 0.651 | AAC8AC (brief) |  |  | brief+scan |  |
| concl_bar_P3 | rect | 1732,872,2540,997 | 9.021, 4.542, 4.208, 0.651 | D9B68C (brief) |  |  | brief+scan |  |
| chromatin_frame | roundRect dashed | 36,1015,2540,1327 | 0.188, 5.286, 13.042, 1.625 | D9DCE3 (brief; ref D9DCE1) | 404040 |  | brief+scan |  |
| bottom_bar | rect | 0,1340,2576,1437 | 0.000, 6.979, 13.417, 0.505 | E5DAC8 (brief) |  |  | brief+scan | full bleed in the reference |
| main_title — “Genetic context determines acetylation dependency in NSCLC” | text | 184,51,2394,128 | 0.958, 0.266, 11.510, 0.401 | bold |  | 33.5 / 32.5 | scan |  |
| title_P1 — “WRITER: paralog redundancy” | text | 165,197,718,238 | 0.859, 1.026, 2.880, 0.214 | bold |  | 17.5 / 17.0 | scan |  |
| title_P2 — “ERASER: genotype-restricted dependency” | text | 889,196,1690,238 | 4.630, 1.021, 4.172, 0.219 | bold |  | 18.0 / 17.0 | scan |  |
| title_P3 — “READER: same drug, opposite outcome” | text | 1763,197,2510,238 | 9.182, 1.026, 3.891, 0.214 | bold |  | 17.5 / 17.0 | scan |  |
| concl_P1 — “CREBBP/CBP loss leaves the tumor / dependent on p300 (synthetic lethal)” | text | 98,895,788,985 | 0.510, 4.661, 3.594, 0.469 |  |  | 17.5 / 17.5 | scan |  |
| concl_P2 — “DNMT3A loss creates HDAC6 dependency; / restoring DNMT3A abolishes it” | text | 886,895,1691,985 | 4.615, 4.661, 4.193, 0.469 |  |  | 18.0 / 17.5 | scan |  |
| concl_P3 — “In KRAS-mutant NSCLC, JQ1 response / depends on LKB1/STK11 status” | text | 1776,896,2498,985 | 9.250, 4.667, 3.760, 0.464 | LKB1/STK11 bold |  | 18.5 / 17.5 | scan |  |
| chromatin_title — “Chromatin remodeling context (not an acetylation enzyme; used as a stratifying feature)” | text | 370,1035,2198,1082 | 1.927, 5.391, 9.521, 0.245 | bold |  | 19.5 / 18.5 | scan |  |
| bottom_text — “The genotype, not the abundance of the target, determines which intervention applies.” | text | 244,1369,2331,1423 | 1.271, 7.130, 10.870, 0.281 | bold |  | 23.5 / 21.5 | scan |  |

## P1_WRITER

| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | stroke | pt fit / use | src | note |
|---|---|---|---|---|---|---|---|---|
| CBP_body | ellipse | 115,377,270,460 | 0.599, 1.964, 0.807, 0.432 | CCD8E4 (brief; ref DBE3ED) | 404040 |  | eye | 45% transparent |
| CBP_knob | ellipse | 84,412,142,472 | 0.438, 2.146, 0.302, 0.312 | CCD8E4 (brief; ref DBE5EF) | 404040 |  | eye | 45% transparent |
| CBP_lobe | ellipse | 262,394,344,455 | 1.365, 2.052, 0.427, 0.318 | CCD8E4 (brief; ref D5DBE7) | 404040 |  | eye | 45% transparent |
| CBP_text — “CBP” | text | 175,405,235,440 | 0.911, 2.109, 0.312, 0.182 |  |  |  / 14.5 | eye | under the cross; position = CBP_body centre |
| CBP_cross_a | red_cross | 142,362,259,479 | 0.740, 1.885, 0.609, 0.609 |  | 9E3B2E |  | eye |  |
| CBP_cross_b | red_cross | 259,362,142,479 | 0.740, 1.885, 0.609, 0.609 |  | 9E3B2E |  | eye |  |
| p300_body | ellipse | 455,380,602,460 | 2.370, 1.979, 0.766, 0.417 | 8FA3C4 (brief; ref 9DACC4) | 404040 |  | eye | light lobe, carries the label |
| p300_knob | ellipse | 416,411,474,471 | 2.167, 2.141, 0.302, 0.312 | 657EA6 (brief; ref 657DA6) | 404040 |  | eye | dark lobe, in front of body's left end |
| p300_bromo_lobe | ellipse | 590,393,676,455 | 3.073, 2.047, 0.448, 0.323 | 7D90B0 (sampled) | 404040 |  | scan | right lobe |
| p300_text — “p300” | text | 496,407,567,439 | 2.583, 2.120, 0.370, 0.167 |  |  | 15.0 / 14.5 | scan |  |
| lbl_catalytic — “catalytic domain” | text | 328,289,583,324 | 1.708, 1.505, 1.328, 0.182 |  |  | 15.5 / 14.5 | scan |  |
| inh_catalytic_stem | tbar_stem | 458,330,475,372 | 2.385, 1.719, 0.089, 0.219 |  | 404040 |  | eye |  |
| inh_catalytic_bar | tbar_bar | 460,381,492,372 | 2.396, 1.938, 0.167, 0.047 |  | 404040 |  | eye |  |
| A485 | teardrop | 647,286,689,338 | 3.370, 1.490, 0.219, 0.271 | A9B8D0 (sampled) | 404040 |  | scan |  |
| lbl_A485 — “A-485” | text | 699,297,793,325 | 3.641, 1.547, 0.490, 0.146 |  |  | 15.0 / 14.5 | scan |  |
| inh_A485_stem | tbar_stem | 656,337,632,372 | 3.292, 1.755, 0.125, 0.182 |  | 404040 |  | eye |  |
| inh_A485_bar | tbar_bar | 614,364,642,384 | 3.198, 1.896, 0.146, 0.104 |  | 404040 |  | eye |  |
| lbl_bromodomain — “bromodomain” | text | 478,474,691,502 | 2.490, 2.469, 1.109, 0.146 |  |  | 15.0 / 14.5 | scan |  |
| CCS1477 | hexagon | 724,470,768,512 | 3.771, 2.448, 0.229, 0.219 | A6B0C2 (sampled) | 404040 |  | scan |  |
| lbl_CCS1477 — “CCS1477” | text | 661,522,803,549 | 3.443, 2.719, 0.740, 0.141 |  |  | 15.5 / 14.5 | scan |  |
| inh_CCS_stem | tbar_stem | 715,475,680,452 | 3.542, 2.354, 0.182, 0.120 |  | 404040 |  | eye |  |
| inh_CCS_bar | tbar_bar | 669,462,686,437 | 3.484, 2.276, 0.089, 0.130 |  | 404040 |  | eye |  |
| P1_nuc1 | nucleosome | 130,622,232,735 | 0.677, 3.240, 0.531, 0.589 | C8BC9E (brief; ref AEA699) | 6E6456 |  | eye |  |
| P1_nuc2 | nucleosome | 275,622,377,735 | 1.432, 3.240, 0.531, 0.589 | C8BC9E (brief; ref ADA699) | 6E6456 |  | eye |  |
| P1_nuc3 | nucleosome | 420,622,522,735 | 2.188, 3.240, 0.531, 0.589 | C8BC9E (brief; ref ADA598) | 6E6456 |  | eye |  |
| P1_Ac1 | circle | 185,566,233,615 | 0.964, 2.948, 0.250, 0.255 | A7BAD7 (sampled) | 404040 |  | eye |  |
| P1_Ac2 | circle | 330,566,378,615 | 1.719, 2.948, 0.250, 0.255 | A6BBD7 (sampled) | 404040 |  | eye |  |
| P1_Ac1_text — “Ac” | text | 193,580,224,600 | 1.005, 3.021, 0.161, 0.104 |  |  | 11.5 / 11.5 | scan |  |
| P1_Ac2_text — “Ac” | text | 338,580,368,600 | 1.760, 3.021, 0.156, 0.104 |  |  | 11.5 / 11.5 | scan |  |
| P1_Ac1_stalk | line | 205,615,203,632 | 1.057, 3.203, 0.010, 0.089 |  | 404040 |  | eye |  |
| P1_Ac2_stalk | line | 351,615,349,632 | 1.818, 3.203, 0.010, 0.089 |  | 404040 |  | eye |  |
| lbl_H3K27ac — “H3K27ac” | text | 433,566,582,594 | 2.255, 2.948, 0.776, 0.146 |  |  | 16.0 / 15.5 | scan |  |
| arrow_H3K27ac | curve_arrow | 378,588,447,630 | 1.969, 3.062, 0.359, 0.219 |  | 404040 |  | eye | quarter arc, Ac2 -> nucleosome 3 |
| P1_DNA | dna_wave | 85,732,800,731 | 0.443, 3.807, 3.724, 0.005 |  | 5F5870 |  | eye | one curve behind the nucleosomes, bulging under each |
| P1_TSS | tss_arrow | 607,731,686,667 | 3.161, 3.474, 0.411, 0.333 |  | 404040 |  | eye | rises at x=607 to y=667, tip x=686 |
| MYC_box | rect | 630,707,774,757 | 3.281, 3.682, 0.750, 0.260 | D4E1E9 (sampled) | 6F7F9A |  | scan |  |
| MYC_text — “MYC” | text | 664,715,739,743 | 3.458, 3.724, 0.391, 0.146 | italic |  | 16.0 / 15.5 | scan |  |
| lbl_Enhancer — “Enhancer” | text | 259,754,416,784 | 1.349, 3.927, 0.818, 0.156 |  |  | 16.0 / 15.5 | scan |  |
| P1_evidence — “Evidence: cell line and xenograft” | text | 198,828,688,862 | 1.031, 4.312, 2.552, 0.177 | italic |  | 14.5 / 14.0 | scan |  |

## P2_ERASER

| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | stroke | pt fit / use | src | note |
|---|---|---|---|---|---|---|---|---|
| sub_loss — “DNMT3A loss” | text | 963,278,1193,308 | 5.016, 1.448, 1.198, 0.156 |  |  | 16.0 / 15.5 | scan |  |
| sub_restored — “DNMT3A restored” | text | 1345,278,1649,308 | 7.005, 1.448, 1.583, 0.156 |  |  | 16.0 / 15.5 | scan |  |
| P2_divider | line | 1288,283,1288,604 | 6.708, 1.474, 0.000, 1.672 |  | 404040 |  | eye |  |
| DNMT3A_lost | ellipse | 892,346,1067,415 | 4.646, 1.802, 0.911, 0.359 | EADADC (sampled) | 404040 |  | eye | 45% transparent |
| DNMT3A_lost_text — “DNMT3A” | text | 912,366,1048,396 | 4.750, 1.906, 0.708, 0.156 |  |  |  / 13.0 | eye | under the cross; faded |
| DNMT3A_cross_a | red_cross | 931,330,1027,426 | 4.849, 1.719, 0.500, 0.500 |  | 9E3B2E |  | eye |  |
| DNMT3A_cross_b | red_cross | 1027,330,931,426 | 4.849, 1.719, 0.500, 0.500 |  | 9E3B2E |  | eye |  |
| HDAC6_up | ellipse | 1125,331,1281,420 | 5.859, 1.724, 0.812, 0.464 | 9CC09C (brief; ref A0C0A1) | 404040 |  | scan |  |
| HDAC6_up_text — “HDAC6” | text | 1150,361,1262,389 | 5.990, 1.880, 0.583, 0.146 |  |  | 15.5 / 15.5 | scan |  |
| dash_DNMT3A_stub | dashed | 980,422,980,449 | 5.104, 2.198, 0.000, 0.141 |  | A6A6A6 |  | eye |  |
| dash_to_HDAC6 | dashed | 1040,447,1122,397 | 5.417, 2.068, 0.427, 0.260 |  | A6A6A6 |  | eye | dashed, ends in a T-bar at HDAC6 |
| dash_to_HDAC6_bar | tbar_bar | 1114,385,1132,412 | 5.802, 2.005, 0.094, 0.141 |  | A6A6A6 |  | eye |  |
| lbl_upregulated — “upregulated” | text | 1110,424,1278,456 | 5.781, 2.208, 0.875, 0.167 |  |  | 14.0 / 13.0 | scan |  |
| lbl_CpG — “CpG” | text | 887,441,944,471 | 4.620, 2.297, 0.297, 0.156 |  |  | 14.0 / 13.0 | scan |  |
| CpG_open1 | lollipop open | 907,474,933,518 | 4.724, 2.469, 0.135, 0.229 | FFFFFF (brief; ref FCFCFC) | 404040 |  | eye | head d=25, stick to y=518 |
| CpG_open2 | lollipop open | 937,474,963,518 | 4.880, 2.469, 0.135, 0.229 | FFFFFF (brief; ref F9F9F9) | 404040 |  | eye | head d=25, stick to y=518 |
| CpG_open3 | lollipop open | 967,474,993,518 | 5.036, 2.469, 0.135, 0.229 | FFFFFF (brief; ref FDFDFD) | 404040 |  | eye | head d=25, stick to y=518 |
| P2_DNA_left | line | 892,518,1187,518 | 4.646, 2.698, 1.536, 0.000 |  | 404040 |  | eye |  |
| RUNX1 | roundRect pill | 1009,467,1134,517 | 5.255, 2.432, 0.651, 0.260 | BC9E9B (sampled) | 404040 |  | scan |  |
| RUNX1_text — “RUNX1” | text | 1023,481,1114,505 | 5.328, 2.505, 0.474, 0.125 |  |  | 14.0 / 13.0 | scan |  |
| P2_TSS_left | tss_arrow | 1141,518,1185,490 | 5.943, 2.552, 0.229, 0.146 |  | 404040 |  | eye |  |
| citarinostat_glyph | drug blob | 1194,498,1253,529 | 6.219, 2.594, 0.307, 0.161 | ACA6AD (sampled) | 404040 |  | scan |  |
| lbl_citarinostat_L — “citarinostat” | text | 1140,535,1280,556 | 5.938, 2.786, 0.729, 0.109 |  |  | 11.5 / 11.5 | scan |  |
| lbl_HDAC6_selective — “(HDAC6-selective)” | text | 1142,566,1281,584 | 5.948, 2.948, 0.724, 0.094 |  |  | 7.5 / 7.0 | scan | small print in the reference |
| arrow_to_dying_cell | arrow | 1137,557,1075,654 | 5.599, 2.901, 0.323, 0.505 |  | 404040 |  | eye |  |
| lbl_reduced_CpG — “reduced CpG / methylation” | text | 902,544,1083,611 | 4.698, 2.833, 0.943, 0.349 |  |  | 14.0 / 13.0 | scan |  |
| cell_dying | cell (blebbing) | 947,651,1091,786 | 4.932, 3.391, 0.750, 0.703 | B89E96 (sampled) | 404040 |  | scan |  |
| cell_dying_nucleus | ellipse | 1002,701,1049,745 | 5.219, 3.651, 0.245, 0.229 | 937A78 (sampled) |  |  | scan |  |
| lbl_selective_killing — “selective killing / (HIF-1 dependent)” | text | 889,796,1152,866 | 4.630, 4.146, 1.370, 0.365 |  |  | 14.0 / 13.0 | scan |  |
| DNMT3A_restored | ellipse | 1311,341,1487,419 | 6.828, 1.776, 0.917, 0.406 | 9CC09C (brief; ref A4C1A3) | 404040 |  | scan |  |
| DNMT3A_restored_text — “DNMT3A” | text | 1338,368,1463,392 | 6.969, 1.917, 0.651, 0.125 |  |  | 14.0 / 13.0 | scan |  |
| inh_DNMT3A_stem | tbar_stem | 1398,425,1398,461 | 7.281, 2.214, 0.000, 0.188 |  | 404040 |  | eye |  |
| inh_DNMT3A_bar | tbar_bar | 1382,462,1415,462 | 7.198, 2.406, 0.172, 0.000 |  | 404040 |  | eye |  |
| CpG_methyl1 | lollipop filled | 1323,474,1347,518 | 6.891, 2.469, 0.125, 0.229 | 404040 (brief; ref C7C7C7) | 404040 |  | eye | head d=24, stick to y=518 |
| CpG_methyl2 | lollipop filled | 1352,474,1376,518 | 7.042, 2.469, 0.125, 0.229 | 404040 (brief; ref 858684) | 404040 |  | eye | head d=24, stick to y=518 |
| CpG_methyl3 | lollipop filled | 1383,474,1407,518 | 7.203, 2.469, 0.125, 0.229 | 404040 (brief; ref B2B2B2) | 404040 |  | eye | head d=24, stick to y=518 |
| CpG_methyl4 | lollipop filled | 1413,474,1437,518 | 7.359, 2.469, 0.125, 0.229 | 404040 (brief; ref C7C7C7) | 404040 |  | eye | head d=24, stick to y=518 |
| CpG_methyl5 | lollipop filled | 1443,474,1467,518 | 7.516, 2.469, 0.125, 0.229 | 404040 (brief; ref B3B0B3) | 404040 |  | eye | head d=24, stick to y=518 |
| P2_DNA_right | line | 1310,518,1545,518 | 6.823, 2.698, 1.224, 0.000 |  | 404040 |  | eye |  |
| P2_TSS_right | tss_arrow | 1498,518,1542,490 | 7.802, 2.552, 0.229, 0.146 |  | 404040 |  | eye |  |
| HDAC6_faded | ellipse | 1556,346,1686,410 | 8.104, 1.802, 0.677, 0.333 | 9CC09C (brief; ref B2CCB2) | 404040 |  | scan | 45% transparent |
| HDAC6_faded_text — “HDAC6” | text | 1573,366,1670,389 | 8.193, 1.906, 0.505, 0.120 |  |  | 12.5 / 13.0 | scan | faded |
| lbl_citarinostat_R — “citarinostat” | text | 1428,429,1591,454 | 7.438, 2.234, 0.849, 0.130 |  |  | 13.5 / 13.0 | scan |  |
| inh_cit_HDAC6_stem | tbar_stem | 1517,420,1547,397 | 7.901, 2.068, 0.156, 0.120 |  | 404040 |  | eye |  |
| inh_cit_HDAC6_bar | tbar_bar | 1539,387,1559,412 | 8.016, 2.016, 0.104, 0.130 |  | 404040 |  | eye |  |
| inh_HDAC6_cell_stem | tbar_stem | 1621,414,1621,442 | 8.443, 2.156, 0.000, 0.146 |  | 404040 |  | eye |  |
| inh_HDAC6_cell_bar | tbar_bar | 1606,444,1638,444 | 8.365, 2.312, 0.167, 0.000 |  | 404040 |  | eye |  |
| cell_intact | cell | 1578,457,1664,540 | 8.219, 2.380, 0.448, 0.432 | A9908A (sampled) | 404040 |  | scan |  |
| cell_intact_nucleus | ellipse | 1608,481,1646,518 | 8.375, 2.505, 0.198, 0.193 | 957D79 (sampled) |  |  | scan |  |
| lbl_sensitivity_lost — “sensitivity / lost” | text | 1551,547,1694,606 | 8.078, 2.849, 0.745, 0.307 |  |  | 13.5 / 13.0 | scan |  |

## P2_inset

| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | stroke | pt fit / use | src | note |
|---|---|---|---|---|---|---|---|---|
| inset_frame | roundRect | 1161,616,1695,866 | 6.047, 3.208, 2.781, 1.302 | BBCDB3 (sampled) | 7F93AD |  | eye |  |
| inset_title — “HDAC1/2 are shared across distinct complexes” | text | 1170,620,1692,651 | 6.094, 3.229, 2.719, 0.161 | bold |  | 13.5 / 10.0 | scan |  |
| inset_nuc1 | nucleosome | 1220,742,1264,795 | 6.354, 3.865, 0.229, 0.276 | C8BC9E (brief; ref A49994) | 6E6456 |  | eye |  |
| inset_nuc2 | nucleosome | 1275,742,1319,795 | 6.641, 3.865, 0.229, 0.276 | C8BC9E (brief; ref A49A94) | 6E6456 |  | eye |  |
| inset_nuc3 | nucleosome | 1332,742,1376,795 | 6.938, 3.865, 0.229, 0.276 | C8BC9E (brief; ref A89E9A) | 6E6456 |  | eye |  |
| inset_nuc4 | nucleosome | 1392,742,1436,795 | 7.250, 3.865, 0.229, 0.276 | C8BC9E (brief; ref A49A95) | 6E6456 |  | eye |  |
| inset_DNA | dna_wave | 1200,792,1447,792 | 6.250, 4.125, 1.286, 0.000 |  | 5F5870 |  | eye |  |
| Sin3 | ellipse | 1190,660,1283,722 | 6.198, 3.438, 0.484, 0.323 | 9CC09C (brief; ref 95B795) | 404040 |  | scan |  |
| NuRD | ellipse | 1302,662,1400,715 | 6.781, 3.448, 0.510, 0.276 | 9CC09C (brief; ref 94B592) | 404040 |  | eye |  |
| HDAC1_2 | ellipse | 1232,701,1342,755 | 6.417, 3.651, 0.573, 0.281 | 9CC09C (brief; ref A8C8A8) | 404040 |  | eye | in front of Sin3 / NuRD |
| CoREST | ellipse | 1347,702,1450,755 | 7.016, 3.656, 0.536, 0.276 | 9CC09C (brief; ref AECBAF) | 404040 |  | eye |  |
| Sin3_text — “Sin3” | text | 1214,678,1256,696 | 6.323, 3.531, 0.219, 0.094 |  |  | 9.5 / 9.0 | scan |  |
| NuRD_text — “NuRD” | text | 1324,679,1379,697 | 6.896, 3.536, 0.286, 0.094 |  |  | 10.5 / 9.0 | scan |  |
| HDAC1_2_text — “HDAC1/2” | text | 1246,720,1332,739 | 6.490, 3.750, 0.448, 0.099 |  |  | 9.5 / 9.0 | scan |  |
| CoREST_text — “CoREST” | text | 1363,720,1437,738 | 7.099, 3.750, 0.385, 0.094 |  |  | 10.5 / 9.0 | scan |  |
| lbl_inhibition — “inhibition: / scaffold retained” | text | 1230,804,1428,854 | 6.406, 4.188, 1.031, 0.260 | line 1 bold |  | 11.5 / 11.0 | scan |  |
| inset_divider | line | 1464,691,1464,806 | 7.625, 3.599, 0.000, 0.599 |  | 8C97A8 |  | eye |  |
| Sin3_free | ellipse | 1476,679,1539,712 | 7.688, 3.536, 0.328, 0.172 | 9CC09C (brief; ref 97B697) | 404040 |  | eye |  |
| NuRD_free | ellipse | 1512,714,1579,750 | 7.875, 3.719, 0.349, 0.188 | 9CC09C (brief; ref 9ABB9A) | 404040 |  | eye |  |
| CoREST_free | ellipse | 1479,755,1552,792 | 7.703, 3.932, 0.380, 0.193 | 9CC09C (brief; ref A6C5A8) | 404040 |  | eye |  |
| Sin3_free_text — “Sin3” | text | 1490,687,1524,701 | 7.760, 3.578, 0.177, 0.073 |  |  | 7.5 / 7.5 | scan |  |
| NuRD_free_text — “NuRD” | text | 1524,724,1568,738 | 7.938, 3.771, 0.229, 0.073 |  |  | 8.0 / 7.5 | scan |  |
| CoREST_free_text — “CoREST” | text | 1484,767,1548,781 | 7.729, 3.995, 0.333, 0.073 |  |  | 8.0 / 7.5 | scan |  |
| deg_8b_1 | circle | 1557,698,1577,718 | 8.109, 3.635, 0.104, 0.104 | D0B19B (sampled) | C55A11 |  | eye | '8b' mark, d=19 px: too small for a legible label at any sane size |
| deg_8b_2 | circle | 1575,687,1595,707 | 8.203, 3.578, 0.104, 0.104 | D4B69B (sampled) | C55A11 |  | eye | '8b' mark, d=19 px: too small for a legible label at any sane size |
| deg_8b_3 | circle | 1594,680,1614,700 | 8.302, 3.542, 0.104, 0.104 | CCAA95 (sampled) | C55A11 |  | eye | '8b' mark, d=19 px: too small for a legible label at any sane size |
| deg_8b_4 | circle | 1611,672,1631,692 | 8.391, 3.500, 0.104, 0.104 | D2B6A0 (sampled) | C55A11 |  | eye | '8b' mark, d=19 px: too small for a legible label at any sane size |
| inset_arrow | arrow | 1555,765,1591,765 | 8.099, 3.984, 0.188, 0.000 |  | 404040 |  | eye |  |
| inset_degraded | degradation product | 1591,735,1687,787 | 8.286, 3.828, 0.500, 0.271 | B29E85 (sampled) |  |  | eye | proteasome barrel in the reference |
| lbl_degradation — “degradation: / scaffold removed” | text | 1477,804,1682,854 | 7.693, 4.188, 1.068, 0.260 | line 1 bold |  | 11.5 / 11.0 | scan |  |

## P3_READER

| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | stroke | pt fit / use | src | note |
|---|---|---|---|---|---|---|---|---|
| JQ1_glyph | drug blob | 1852,303,1927,341 | 9.646, 1.578, 0.391, 0.198 | CDBC9B (sampled) | 404040 |  | scan |  |
| lbl_JQ1 — “JQ1” | text | 1855,350,1913,381 | 9.661, 1.823, 0.302, 0.161 |  |  | 15.0 / 14.5 | scan |  |
| inh_JQ1_stem | tbar_stem | 1942,329,2020,329 | 10.115, 1.714, 0.406, 0.000 |  | 404040 |  | eye |  |
| inh_JQ1_bar | tbar_bar | 2023,316,2023,342 | 10.536, 1.646, 0.000, 0.135 |  | 404040 |  | eye |  |
| P3_nuc1 | nucleosome | 1810,441,1894,535 | 9.427, 2.297, 0.438, 0.490 | C8BC9E (brief; ref ACA094) | 6E6456 |  | eye |  |
| P3_nuc2 | nucleosome | 1936,441,2020,535 | 10.083, 2.297, 0.438, 0.490 | C8BC9E (brief; ref AB9F93) | 6E6456 |  | eye |  |
| P3_nuc3 | nucleosome | 2060,441,2144,535 | 10.729, 2.297, 0.438, 0.490 | C8BC9E (brief; ref AA9F94) | 6E6456 |  | eye |  |
| P3_nuc4 | nucleosome | 2184,441,2268,535 | 11.375, 2.297, 0.438, 0.490 | C8BC9E (brief; ref ACA095) | 6E6456 |  | eye |  |
| P3_DNA | dna_wave | 1770,534,2520,533 | 9.219, 2.776, 3.906, 0.005 |  | 5F5870 |  | eye |  |
| PTEFb | bean (behind BRD4) | 2193,319,2350,445 | 11.422, 1.661, 0.818, 0.656 | C09C84 (brief; ref CBA58F) | 404040 |  | scan |  |
| PTEFb_text — “P-TEFb” | text | 2222,355,2325,381 | 11.573, 1.849, 0.536, 0.135 |  |  | 14.0 / 13.0 | scan |  |
| BRD4_foot_L | circle | 2032,363,2086,422 | 10.583, 1.891, 0.281, 0.307 | BB8B4E (sampled) | 404040 |  | scan | darker bromodomain lobe |
| BRD4_foot_R | circle | 2153,363,2205,417 | 11.214, 1.891, 0.271, 0.281 | BA8A4C (sampled) | 404040 |  | scan | darker bromodomain lobe |
| BRD4_arch | arch (in front of feet) | 2037,289,2202,377 | 10.609, 1.505, 0.859, 0.458 | C09C6C (brief; ref C5A072) | 404040 |  | eye |  |
| BRD4_text — “BRD4” | text | 2084,315,2160,339 | 10.854, 1.641, 0.396, 0.125 |  |  | 14.0 / 13.0 | scan |  |
| P3_Ac1 | circle | 1880,399,1925,440 | 9.792, 2.078, 0.234, 0.214 | CDAB81 (sampled) | 404040 |  | scan |  |
| P3_Ac1_text — “Ac” | text | 1885,409,1916,429 | 9.818, 2.130, 0.161, 0.104 |  |  | 11.5 / 11.5 | scan |  |
| P3_Ac2 | circle | 2003,386,2049,440 | 10.432, 2.010, 0.240, 0.281 | CDA679 (sampled) | 404040 |  | scan |  |
| P3_Ac2_text — “Ac” | text | 2008,409,2038,429 | 10.458, 2.130, 0.156, 0.104 |  |  | 11.5 / 11.5 | scan |  |
| P3_Ac3 | circle | 2124,395,2170,441 | 11.062, 2.057, 0.240, 0.240 | CEA67E (sampled) | 404040 |  | eye |  |
| P3_Ac3_text — “Ac” | text | 2132,409,2163,429 | 11.104, 2.130, 0.161, 0.104 |  |  | 11.5 / 11.5 | scan |  |
| P3_stalk_Ac1 | line | 1895,440,1880,457 | 9.792, 2.292, 0.078, 0.089 |  | 404040 |  | eye |  |
| P3_stalk_Ac2 | line | 2017,441,2005,456 | 10.443, 2.297, 0.062, 0.078 |  | 404040 |  | eye |  |
| P3_stalk_Ac3 | line | 2140,440,2130,456 | 11.094, 2.292, 0.052, 0.083 |  | 404040 |  | eye |  |
| P3_stalk_footL | line | 2079,416,2090,442 | 10.828, 2.167, 0.057, 0.135 |  | 404040 |  | eye |  |
| P3_stalk_footR | line | 2204,415,2215,442 | 11.479, 2.161, 0.057, 0.141 |  | 404040 |  | eye |  |
| P3_TSS | tss_arrow | 2307,532,2379,477 | 12.016, 2.484, 0.375, 0.286 |  | 404040 |  | eye |  |
| RNAPol2_box | rect | 2332,512,2493,555 | 12.146, 2.667, 0.839, 0.224 | C9A87E (brief; ref DBBF9A) | 8A6A45 |  | scan |  |
| RNAPol2_text — “RNA Pol II” | text | 2344,521,2481,546 | 12.208, 2.714, 0.714, 0.130 |  |  | 13.5 / 13.0 | scan |  |
| lbl_super_enhancer — “Super-enhancer” | text | 1902,553,2165,590 | 9.906, 2.880, 1.370, 0.193 |  |  | 16.5 / 15.5 | scan |  |
| lbl_response — “Response to JQ1” | text | 1991,605,2257,643 | 10.370, 3.151, 1.385, 0.198 | bold |  | 17.5 / 15.5 | scan |  |
| arrow_resp_left | arrow | 2135,639,2057,704 | 10.714, 3.328, 0.406, 0.339 |  | 404040 |  | eye |  |
| arrow_resp_right | arrow | 2135,639,2214,704 | 11.120, 3.328, 0.411, 0.339 |  | 404040 |  | eye |  |
| lbl_LKB1_wt — “LKB1/STK11 / wild-type” | text | 1812,647,2013,729 | 9.438, 3.370, 1.047, 0.427 | line 2 bold |  | 15.0 / 15.5 | scan |  |
| lbl_LKB1_loss — “LKB1/STK11 / loss” | text | 2248,647,2460,726 | 11.708, 3.370, 1.104, 0.411 | line 2 bold |  | 15.0 / 15.5 | scan |  |
| gene_line_wt | line | 1781,762,2073,762 | 9.276, 3.969, 1.521, 0.000 |  | 404040 |  | eye |  |
| wt_cross_a | red_cross | 1894,741,1935,782 | 9.865, 3.859, 0.214, 0.214 |  | 9E3B2E |  | eye |  |
| wt_cross_b | red_cross | 1935,741,1894,782 | 9.865, 3.859, 0.214, 0.214 |  | 9E3B2E |  | eye |  |
| TSS_wt | tss_arrow | 1970,762,2015,732 | 10.260, 3.812, 0.234, 0.156 |  | 404040 |  | eye |  |
| gene_box_wt | rect | 1979,748,2046,776 | 10.307, 3.896, 0.349, 0.146 | D3E0EC (sampled) | 6F7F9A |  | eye |  |
| gene_line_loss | line | 2186,762,2510,762 | 11.385, 3.969, 1.688, 0.000 |  | 404040 |  | eye |  |
| TSS_loss | tss_arrow | 2400,762,2461,719 | 12.500, 3.745, 0.318, 0.224 |  | 404040 |  | eye |  |
| gene_box_loss | rect | 2414,751,2478,773 | 12.573, 3.911, 0.333, 0.115 | E0CBA5 (sampled) | 8A6A45 |  | scan |  |
| P3_evidence — “Evidence: cell line and genetically engineered / mouse models” | text | 1796,800,2486,865 | 9.354, 4.167, 3.594, 0.339 | italic |  | 14.5 / 14.0 | scan |  |

## Chromatin

| id | type | px bbox (x0,y0,x1,y1) | inch (x, y, w, h) | fill / text style | stroke | pt fit / use | src | note |
|---|---|---|---|---|---|---|---|---|
| lbl_cBAF — “cBAF” | text | 145,1118,242,1149 | 0.755, 5.823, 0.505, 0.161 |  |  | 18.0 / 18.0 | scan |  |
| chr_nuc1 | nucleosome | 129,1185,219,1289 | 0.672, 6.172, 0.469, 0.542 | C8BC9E (brief; ref A2988E) | 6E6456 |  | eye |  |
| chr_nuc2 | nucleosome | 467,1185,558,1289 | 2.432, 6.172, 0.474, 0.542 | C8BC9E (brief; ref A0978C) | 6E6456 |  | eye |  |
| chr_DNA | dna_wave | 86,1286,590,1286 | 0.448, 6.698, 2.625, 0.000 |  | 5B5C8C |  | eye |  |
| cBAF_blob | lumpy blob (in front of nucleosomes) | 213,1094,480,1283 | 1.109, 5.698, 1.391, 0.984 | 908478 (brief; ref 9C8981) | 404040 |  | eye |  |
| SMARCA2_in_cBAF | roundRect pill | 408,1113,581,1178 | 2.125, 5.797, 0.901, 0.339 | 9CC09C (brief; ref A5BFA4) | 404040 |  | scan |  |
| SMARCA2_in_cBAF_text — “SMARCA2” | text | 418,1134,567,1159 | 2.177, 5.906, 0.776, 0.130 |  |  | 14.5 / 14.0 | scan |  |
| SMARCA4_pill | roundRect pill | 274,1172,449,1230 | 1.427, 6.104, 0.911, 0.302 | E8C8C4 (brief; ref C8A09D) | 404040 |  | eye |  |
| SMARCA4_text — “SMARCA4” | text | 286,1183,440,1220 | 1.490, 6.161, 0.802, 0.193 |  |  |  / 14.0 | eye | under the cross |
| SMARCA4_cross_a | red_cross | 322,1158,402,1244 | 1.677, 6.031, 0.417, 0.448 |  | 9E3B2E |  | eye |  |
| SMARCA4_cross_b | red_cross | 402,1158,322,1244 | 1.677, 6.031, 0.417, 0.448 |  | 9E3B2E |  | eye |  |
| trunk | line | 599,1204,717,1204 | 3.120, 6.271, 0.615, 0.000 |  | 404040 |  | eye |  |
| fork_vertical | line | 717,1169,717,1266 | 3.734, 6.089, 0.000, 0.505 |  | 404040 |  | eye |  |
| arrow_upper | arrow | 717,1169,1526,1169 | 3.734, 6.089, 4.214, 0.000 |  | 404040 |  | eye |  |
| arrow_lower | arrow | 717,1266,822,1266 | 3.734, 6.594, 0.547, 0.000 |  | 404040 |  | eye |  |
| SMARCA2_lost_pill | roundRect pill | 851,1235,1026,1297 | 4.432, 6.432, 0.911, 0.323 | E8C8C4 (brief; ref CAA4A0) | 404040 |  | eye | same pink as SMARCA4 |
| SMARCA2_lost_text — “SMARCA2” | text | 862,1247,1016,1286 | 4.490, 6.495, 0.802, 0.203 |  |  |  / 14.0 | eye | under the cross |
| SMARCA2_cross_a | red_cross | 897,1221,984,1311 | 4.672, 6.359, 0.453, 0.469 |  | 9E3B2E |  | eye |  |
| SMARCA2_cross_b | red_cross | 984,1221,897,1311 | 4.672, 6.359, 0.453, 0.469 |  | 9E3B2E |  | eye |  |
| lbl_cBAF_absent — “(cBAF absent)” | text | 1050,1247,1280,1286 | 5.469, 6.495, 1.198, 0.203 |  |  | 16.5 / 15.5 | scan |  |
| SMARCA2_Ub_pill | roundRect pill | 1556,1136,1734,1201 | 8.104, 5.917, 0.927, 0.339 | 9CC09C (brief; ref A5BFA4) | 404040 |  | scan |  |
| SMARCA2_Ub_text — “SMARCA2” | text | 1568,1156,1719,1181 | 8.167, 6.021, 0.786, 0.130 |  |  | 14.5 / 14.0 | scan |  |
| Ub1 | circle | 1718,1119,1754,1155 | 8.948, 5.828, 0.188, 0.188 | F3D3BD (sampled) | C55A11 |  | eye |  |
| Ub1_text — “Ub” | text | 1723,1127,1750,1148 | 8.974, 5.870, 0.141, 0.109 | bold |  | 11.0 / 9.0 | scan |  |
| Ub2 | circle | 1748,1101,1784,1137 | 9.104, 5.734, 0.188, 0.188 | F2D1BC (sampled) | C55A11 |  | eye |  |
| Ub2_text — “Ub” | text | 1753,1111,1780,1130 | 9.130, 5.786, 0.141, 0.099 | bold |  | 10.0 / 9.0 | scan |  |
| Ub3 | circle | 1848,1113,1884,1149 | 9.625, 5.797, 0.188, 0.188 | F2D1BA (sampled) | C55A11 |  | eye |  |
| Ub3_text — “Ub” | text | 1853,1121,1880,1142 | 9.651, 5.839, 0.141, 0.109 | bold |  | 11.0 / 9.0 | scan |  |
| Ub4 | circle | 1877,1093,1913,1129 | 9.776, 5.693, 0.188, 0.188 | F3D3BC (sampled) | C55A11 |  | eye |  |
| Ub4_text — “Ub” | text | 1882,1101,1909,1121 | 9.802, 5.734, 0.141, 0.104 | bold |  | 10.5 / 9.0 | scan |  |
| Ub5 | circle | 1910,1109,1946,1145 | 9.948, 5.776, 0.188, 0.188 | F3D3BA (sampled) | C55A11 |  | eye |  |
| Ub5_text — “Ub” | text | 1915,1117,1942,1138 | 9.974, 5.818, 0.141, 0.109 | bold |  | 11.0 / 9.0 | scan |  |
| degrader_hexagon | hexagon | 1800,1133,1856,1172 | 9.375, 5.901, 0.292, 0.203 | 939BA7 (sampled) | 404040 |  | eye |  |
| degrader_linker_L | curve | 1772,1173,1800,1146 | 9.229, 5.969, 0.146, 0.141 |  | 7F8AA3 |  | eye | hook towards SMARCA2 |
| degrader_linker_R | line | 1856,1158,1874,1168 | 9.667, 6.031, 0.094, 0.052 |  | 7F8AA3 |  | eye |  |
| degrader_ball | circle | 1872,1161,1891,1180 | 9.750, 6.047, 0.099, 0.099 | 9EA5B0 (sampled) | 404040 |  | eye |  |
| VHL | roundRect (notched left) | 1910,1113,2052,1201 | 9.948, 5.797, 0.740, 0.458 | B1B5C2 (brief; ref AAB0AD) | 404040 |  | scan |  |
| VHL_text — “VHL” | text | 1958,1142,2020,1167 | 10.198, 5.948, 0.323, 0.130 |  |  | 14.5 / 14.0 | scan |  |
| arrow_to_degradation | arrow | 2081,1158,2200,1158 | 10.839, 6.031, 0.620, 0.000 |  | 404040 |  | eye |  |
| proteasome | degradation product | 2225,1106,2449,1208 | 11.589, 5.760, 1.167, 0.531 | A69776 (sampled) |  |  | eye | proteasome barrel in the reference |
| lbl_degrader — “SMARCA2 degrader (PRT3789)” | text | 1578,1223,2085,1262 | 8.219, 6.370, 2.641, 0.203 |  |  | 16.0 / 15.5 | scan |  |
| chr_evidence — “Evidence: human target engagement confirmed, clinical development paused” | text | 1333,1284,2516,1323 | 6.943, 6.688, 6.161, 0.203 | italic |  | 17.0 / 14.0 | scan |  |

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
