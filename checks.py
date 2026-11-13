"""Consistency checks between the supplementary dataset and the paper's own tables (no generator).

1. Printed mean ± SD (Tables 1 and 2) vs the dataset's group means and SDs.
2. Printed p-values and Cohen's d vs the same tests run on the dataset, and vs the same tests run
   on the printed summaries (n = 66 per group).
3. Binary columns: counts in the dataset vs counts in Tables 1 and 3; chi-square p-values.
4. Binary columns: the range of cut-points p that reproduce each column from the stream, vs the
   rate the paper prints (needs the uniform draws saved in compare.csv by replay.py).
5. Values outside the paper's own definitions: Tegner score, time since surgery, Y-Balance %.
6. Table 4 correlations vs the dataset.
7. Columns in Table 1 that the dataset does not contain.

Run:  python checks.py      (numpy and scipy; run replay.py first so compare.csv exists)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "PMC12254988-acl-physical-therapy.csv", encoding="utf-8")))
E = [r for r in rows if r["Group"] == "Early PT"]
D = [r for r in rows if r["Group"] == "Delayed PT"]
n = 66


def col(grp, name):
    return np.array([float(r[name]) for r in grp])


# printed: variable -> (early mean, early sd, delayed mean, delayed sd, printed p, printed d or None)
PRINTED = {
    "Age (years)": (27.40, 3.50, 28.10, 3.70, "< 0.001", None),
    "BMI (kg/m²)": (24.60, 2.80, 25.30, 3.00, "< 0.001", None),
    "Time Since Surgery (months)": (8.20, 1.50, 8.70, 1.60, "< 0.001", None),
    "Pre-Injury Activity Level (Tegner Score)": (6.80, 1.20, 6.40, 1.30, "< 0.001", None),
    "Y-Balance Test Composite Score (%)": (95.30, 4.50, 92.10, 4.80, "0.001 (Table 2), < 0.001 (Table 1)", 0.69),
    "IKDC Score": (85.60, 6.80, 80.40, 7.30, "< 0.001", 0.74),
    "Quadriceps Strength (Nm/kg)": (2.30, 0.40, 2.00, 0.50, "0.001", 0.66),
    "Knee ROM (°)": (135.20, 4.80, 130.80, 5.20, "< 0.001", 0.88),
    "Joint Position Sense Error (°)": (3.10, 0.60, 3.50, 0.70, "< 0.001", -0.61),
    "Limits of Stability (%)": (80.20, 5.40, 76.40, 6.10, "< 0.001", 0.66),
}


def cohen_d(m1, s1, m2, s2):
    sp = np.sqrt(((n - 1) * s1 ** 2 + (n - 1) * s2 ** 2) / (2 * n - 2))
    return (m1 - m2) / sp


def fmt_p(p):
    return "< 0.001" if p < 0.001 else f"{p:.3f}"


print("1-2. Printed mean ± SD, p and Cohen's d vs the dataset and vs the printed summaries")
print(f"{'variable':42s} {'printed E':>12s} {'sheet E':>12s} {'printed D':>12s} {'sheet D':>12s}"
      f" {'p printed':>10s} {'p sheet':>8s} {'p printed-summ.':>15s} {'d prt':>6s} {'d sheet':>7s}")
for name, (me, se, md, sd, pp, dp) in PRINTED.items():
    a, b = col(E, name), col(D, name)
    p_sheet = stats.ttest_ind(a, b).pvalue
    p_summ = stats.ttest_ind_from_stats(me, se, n, md, sd, n).pvalue
    d_sheet = cohen_d(a.mean(), a.std(ddof=1), b.mean(), b.std(ddof=1))
    short = pp.split(" (")[0]
    print(f"{name[:42]:42s} {me:6.2f}±{se:4.2f} {a.mean():6.2f}±{a.std(ddof=1):4.2f}"
          f" {md:6.2f}±{sd:4.2f} {b.mean():6.2f}±{b.std(ddof=1):4.2f}"
          f" {short:>10s} {fmt_p(p_sheet):>8s} {fmt_p(p_summ):>15s}"
          f" {dp if dp is not None else '':>6} {d_sheet:7.2f}")
same = sum(1 for name, v in PRINTED.items()
           if round(col(E, name).mean(), 2) == v[0] and round(col(D, name).mean(), 2) == v[2])
print(f"-> variables whose two dataset group means both equal the printed means at 2 decimals: {same} of {len(PRINTED)}")
within = sum(1 for name, v in PRINTED.items() if abs(col(E, name).mean() - v[0]) < 0.005 or abs(col(D, name).mean() - v[2]) < 0.005)
print(f"-> variables where at least one group mean equals the printed mean at 2 decimals: {within} of {len(PRINTED)}")
print(f"-> Cohen's d from the printed summaries: " + ", ".join(
    f"{k.split(' (')[0].split()[0]} {cohen_d(v[0], v[1], v[2], v[3]):.2f}" for k, v in PRINTED.items() if v[5] is not None))

print("\n3. Binary columns: dataset vs paper (positives out of 66)")
BIN = [("Return-to-Sport Success (1=Yes, 0=No)", "RTS success", (52, 43), "Table 3: 78.79% and 65.15%"),
       ("Graft Failure (1=Yes, 0=No)", "graft failure", (3, 5), "Table 1: 4.5% and 7.5%; Table 3 graft integrity 95.45% and 92.42%"),
       ("Lachman Test (1=Positive, 0=Negative)", "Lachman positive", (12, 18), "Table 1: 12/54 and 18/48"),
       ("Pivot-Shift Test (1=Positive, 0=Negative)", "Pivot-Shift positive", (8, 12), "Table 1: 8/58 and 12/54")]
PRINTED_P = {"RTS success": 0.121, "graft failure": 0.715, "Lachman positive": 0.299, "Pivot-Shift positive": 0.466}
for name, short, (pe, pd), where in BIN:
    ce, cd = int(col(E, name).sum()), int(col(D, name).sum())
    # table counts as 2x2: RTS success and graft failure printed as rates only
    tab_paper = [[pe, n - pe], [pd, n - pd]]
    tab_sheet = [[ce, n - ce], [cd, n - cd]]
    pc = stats.chi2_contingency(tab_paper, correction=False)[1]
    pcc = stats.chi2_contingency(tab_paper, correction=True)[1]
    ps = stats.chi2_contingency(tab_sheet, correction=False)[1]
    print(f"{short:22s} paper {pe}/{n} vs {pd}/{n} ({where}); dataset {ce}/{n} vs {cd}/{n}\n"
          f"{'':22s} chi-square p: printed {PRINTED_P[short]}, paper counts {pc:.3f} (Yates {pcc:.3f}), dataset {ps:.3f}")

print("\n4. Cut-point p that reproduces each binary column from the stream (value = 1 when draw < p)")
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
RATES = {"Return-to-Sport Success (1=Yes, 0=No)": (0.7879, 0.6515), "Graft Failure (1=Yes, 0=No)": (0.045, 0.075),
         "Lachman Test (1=Positive, 0=Negative)": (12 / 66, 18 / 66), "Pivot-Shift Test (1=Positive, 0=Negative)": (8 / 66, 12 / 66)}
for name, _, _, _ in BIN:
    for gi, g in enumerate(("Early PT", "Delayed PT")):
        sel = [r for r in cmp_rows if r["Group"] == g]
        y = np.array([int(r[f"{name}_published"]) for r in sel])
        u = np.array([float(r[f"{name}_draw"]) for r in sel])
        lo = u[y == 1].max() if y.any() else 0.0
        hi = u[y == 0].min() if (y == 0).any() else 1.0
        rate = RATES[name][gi]
        print(f"  {name.split(' (')[0]:28s} {g:10s} p in ({lo:.5f}, {hi:.5f}) width {hi - lo:.4f}"
              f"  separable: {lo < hi}  printed rate {rate:.4f} inside: {lo < rate <= hi}")

print("\n5. Values against the paper's own definitions")
teg = col(rows, "Pre-Injury Activity Level (Tegner Score)")
print(f"  Tegner score: {int((teg != np.round(teg)).sum())} of {len(teg)} values are not whole numbers; "
      f"range {teg.min():.2f}-{teg.max():.2f}; {int((teg > 10).sum())} above 10")
t = col(rows, "Time Since Surgery (months)")
print(f"  Time since surgery (inclusion: 6 to 12 months): {int(((t < 6) | (t > 12)).sum())} of {len(t)} outside "
      f"({int((t < 6).sum())} below 6, {int((t > 12).sum())} above 12); range {t.min():.2f}-{t.max():.2f}")
age = col(rows, "Age (years)")
print(f"  Age (inclusion: 18 to 40): {int(((age < 18) | (age > 40)).sum())} of {len(age)} outside; "
      f"range {age.min():.2f}-{age.max():.2f}")
yb = col(rows, "Y-Balance Test Composite Score (%)")
print(f"  Y-Balance composite (%): {int((yb > 100).sum())} of {len(yb)} above 100; max {yb.max():.2f}")

print("\n6. Table 4 correlations (printed r = 0.58 IKDC vs RTS, r = 0.46 IKDC vs proprioception)")
ik, rts = col(rows, "IKDC Score"), col(rows, "Return-to-Sport Success (1=Yes, 0=No)")
r1 = stats.pearsonr(ik, rts)
print(f"  IKDC vs RTS success: dataset r = {r1[0]:.2f} (p = {r1[1]:.3f})")
for nm in ("Joint Position Sense Error (°)", "Y-Balance Test Composite Score (%)", "Limits of Stability (%)"):
    r = stats.pearsonr(ik, col(rows, nm))
    print(f"  IKDC vs {nm}: dataset r = {r[0]:.2f} (p = {r[1]:.3f})")
print("  ('proprioception' in Table 4 is not defined; three candidate measures shown)")

print("\n7. Table 1 variables absent from the dataset")
print("  Table 1 prints Sex (40/26 and 38/28) and Dominant Leg (55/11 and 53/13); the workbook has no such columns.")
print(f"  Workbook columns: {len(rows[0])} ({', '.join(rows[0])})")
