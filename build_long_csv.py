#!/usr/bin/env python3
"""Generate long-format CSV: one row per exercise, with 3 categorization columns
(Parte materie, Capitol, Explicatie) so it's filterable in Excel/LibreOffice."""
import csv
from exams_data import EXAMS, EX_ORDER

OUT = "/home/omarel/projects/bac-mate-m2/bac_m_stn_exercitii_lung.csv"
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    w.writerow([
        "Anul", "Tip sesiune/variantă", "Subiect", "Exercițiu",
        "Parte materiei", "Capitol", "Explicație",
        "Link Subiect PDF", "Link Barem PDF",
    ])
    for exam in EXAMS:
        assert len(exam["ex"]) == len(EX_ORDER), f"{exam['tip']}: {len(exam['ex'])} != {len(EX_ORDER)}"
        for (subj, ex), (parte, capitol, expl) in zip(EX_ORDER, exam["ex"]):
            w.writerow([
                exam["anul"], exam["tip"], f"Subiectul {subj}", f"Ex. {ex}",
                parte, capitol, expl,
                exam["subiect"], exam["barem"],
            ])

# also dump unique capitole for sanity
caps = sorted({c[1] for e in EXAMS for c in e["ex"]})
parts = sorted({c[0] for e in EXAMS for c in e["ex"]})
print("Wrote", OUT)
print("Parti materie:", parts)
print("Capitole:", *caps, sep="\n  - ")
