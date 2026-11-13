"""Regenerate the supplementary dataset of PMC12254988 from np.random.seed(42).

Paper: "Impact of early vs. delayed physical therapy on functional recovery, proprioception, and
return to sport after anterior cruciate ligament (ACL) reconstruction: a cross-sectional study",
J Orthop Surg Res 2025, 20. https://doi.org/10.1186/s13018-025-06054-x

The supplementary workbook (13018_2025_6054_MOESM1_ESM.xlsx, transcribed in
PMC12254988-acl-physical-therapy.csv) has 132 rows, 66 "Early PT" then 66 "Delayed PT", and 14
data columns. This script regenerates all of them from one seeded stream:

  pass 1, for each group in turn:
      5 continuous columns  = np.round(np.random.normal(mean, sd, 66), 2)
      4 binary columns      = (np.random.random_sample(66) < p)
  pass 2, for each group in turn:
      5 continuous columns  = np.round(np.random.normal(mean, sd, 66), 2)

(mean, sd) are the "mean ± SD" values printed in the paper's Tables 1 and 2. p is the rate the
paper prints for the same group (Tables 1 and 3). See README.md.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "PMC12254988-acl-physical-therapy.csv"
N = 66
GROUPS = ["Early PT", "Delayed PT"]

# --- the generating recipe -------------------------------------------------------------------
# (column, mean, sd) per group, exactly as printed in Table 1 (first five) and Table 2 (last five)
PASS1 = {
    "Early PT": [("Age (years)", 27.4, 3.5), ("BMI (kg/m²)", 24.6, 2.8),
                 ("Time Since Surgery (months)", 8.2, 1.5),
                 ("Pre-Injury Activity Level (Tegner Score)", 6.8, 1.2),
                 ("Y-Balance Test Composite Score (%)", 95.3, 4.5)],
    "Delayed PT": [("Age (years)", 28.1, 3.7), ("BMI (kg/m²)", 25.3, 3.0),
                   ("Time Since Surgery (months)", 8.7, 1.6),
                   ("Pre-Injury Activity Level (Tegner Score)", 6.4, 1.3),
                   ("Y-Balance Test Composite Score (%)", 92.1, 4.8)],
}
PASS2 = {
    "Early PT": [("IKDC Score", 85.6, 6.8), ("Quadriceps Strength (Nm/kg)", 2.3, 0.4),
                 ("Knee ROM (°)", 135.2, 4.8), ("Joint Position Sense Error (°)", 3.1, 0.6),
                 ("Limits of Stability (%)", 80.2, 5.4)],
    "Delayed PT": [("IKDC Score", 80.4, 7.3), ("Quadriceps Strength (Nm/kg)", 2.0, 0.5),
                   ("Knee ROM (°)", 130.8, 5.2), ("Joint Position Sense Error (°)", 3.5, 0.7),
                   ("Limits of Stability (%)", 76.4, 6.1)],
}
# binary columns (1 when the uniform draw is below p), in the order they are drawn, with the
# printed rate used as p: RTS 78.79 / 65.15 (Table 3); graft failure 4.5% / 7.5% (Table 1);
# Lachman positive 12/66 and 18/66, Pivot-Shift positive 8/66 and 12/66 (Table 1)
BINARY = [
    ("Return-to-Sport Success (1=Yes, 0=No)", {"Early PT": 0.7879, "Delayed PT": 0.6515}),
    ("Graft Failure (1=Yes, 0=No)", {"Early PT": 0.045, "Delayed PT": 0.075}),
    ("Lachman Test (1=Positive, 0=Negative)", {"Early PT": 12 / 66, "Delayed PT": 18 / 66}),
    ("Pivot-Shift Test (1=Positive, 0=Negative)", {"Early PT": 8 / 66, "Delayed PT": 12 / 66}),
]

np.random.seed(42)
raw = {g: {} for g in GROUPS}      # exact normal draws, before rounding to 2 decimals
gen_bin = {g: {} for g in GROUPS}  # 0/1 outcome
draw_bin = {g: {} for g in GROUPS}  # the uniform draw behind it
for g in GROUPS:
    for col, mean, sd in PASS1[g]:
        raw[g][col] = np.random.normal(mean, sd, N)
    for col, p in BINARY:
        u = np.random.random_sample(N)
        draw_bin[g][col] = u
        gen_bin[g][col] = (u < p[g]).astype(int)
for g in GROUPS:
    for col, mean, sd in PASS2[g]:
        raw[g][col] = np.random.normal(mean, sd, N)

# --- compare with the published dataset ------------------------------------------------------
rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
assert len(rows) == 2 * N
by_group = {g: [r for r in rows if r["Group"] == g] for g in GROUPS}
CONT = [c for c, _, _ in PASS1["Early PT"]] + [c for c, _, _ in PASS2["Early PT"]]
BIN = [c for c, _ in BINARY]
COLS = [c for c in rows[0] if c != "Group"]

out, tally, percol = [], {"continuous": [0, 0], "binary": [0, 0]}, {}
for g in GROUPS:
    for i, r in enumerate(by_group[g]):
        rec = {"sheet_row": rows.index(r) + 2, "Group": g}
        for col in COLS:
            if col in CONT:
                gv = float(raw[g][col][i])
                pub = float(r[col])
                ok = pub == float(f"{gv:.2f}")        # printed as round(draw, 2)
                d = pub - gv
                rec[f"{col}_published"], rec[f"{col}_generated"] = r[col], repr(gv)
                rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
                tally["continuous"][0] += ok
                tally["continuous"][1] += 1
            else:
                gv = int(gen_bin[g][col][i])
                pub = int(r[col])
                ok = pub == gv
                rec[f"{col}_published"], rec[f"{col}_generated"] = r[col], gv
                rec[f"{col}_diff"] = "0" if pub == gv else str(pub - gv)
                rec[f"{col}_draw"] = repr(float(draw_bin[g][col][i]))
                tally["binary"][0] += ok
                tally["binary"][1] += 1
            percol[(g, col)] = percol.get((g, col), 0) + ok
        out.append(rec)

fields = ["sheet_row", "Group"]
for col in COLS:
    fields += [f"{col}_published", f"{col}_generated", f"{col}_diff"]
    if col in BIN:
        fields.append(f"{col}_draw")
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fields, extrasaction="ignore")
    w.writeheader()
    w.writerows(out)

for g in GROUPS:
    print(f"{g}: " + ", ".join(f"{c.split(' (')[0]} {percol[(g, c)]}/{N}" for c in COLS))
for kind, (ok, n) in tally.items():
    print(f"{kind}: {ok} of {n} cells reproduced")
ok = sum(v[0] for v in tally.values())
n = sum(v[1] for v in tally.values())
print(f"\n{ok} of {n} published cells reproduced exactly ({tally['continuous'][0]} measurements at 2 "
      f"decimals, {tally['binary'][0]} binary cells).")
sys.exit(0 if ok == n else 1)
