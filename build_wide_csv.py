#!/usr/bin/env python3
"""Wide-format CSV: one row per exam, each of the 18 exercises split into 3 columns
(Parte materiei / Capitol / Explicație). Reuses EXAMS + EX_ORDER from build_long_csv."""
import csv
from exams_data import EXAMS, EX_ORDER

OUT = "/home/omarel/projects/bac-mate-m2/bac_m_stn_2025_2026_wide.csv"

# Build headers: 5 metadata + 3 cols per exercise
header = ["Anul", "Tip sesiune/variantă", "Link Subiect PDF", "Link Barem PDF", "Pagină sursă"]
for subj, ex in EX_ORDER:
    label = f"S.{subj} Ex.{ex}"
    header += [f"{label} — Parte materiei", f"{label} — Capitol", f"{label} — Explicație"]

PAG = {
    str(y): f"https://www.pro-matematica.ro/bacalaureat/{y}.php"
    for y in range(2015, 2027)
}

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    w.writerow(header)
    for exam in EXAMS:
        row = [exam["anul"], exam["tip"], exam["subiect"], exam["barem"], PAG[exam["anul"]]]
        for parte, capitol, expl in exam["ex"]:
            row += [parte, capitol, expl]
        w.writerow(row)

print(f"Wrote {OUT}")
print(f"  rows: {1 + len(EXAMS)}, cols: {len(header)}")
