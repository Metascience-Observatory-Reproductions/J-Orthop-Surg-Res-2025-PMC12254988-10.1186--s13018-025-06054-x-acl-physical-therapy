# Reproducing data in "Impact of early vs. delayed physical therapy on functional recovery, proprioception, and return to sport after anterior cruciate ligament (ACL) reconstruction: a cross-sectional study" with a random number generator

**Summary**

- The supplementary workbook has 132 rows (66 "Early PT", 66 "Delayed PT") and 14 data columns. **All 1,848 cells are reproduced** by one stream of NumPy's legacy generator, `np.random.seed(42)`: 1,320 two-decimal measurements (10 columns) and 528 binary outcomes (4 columns).
- Each measurement column is `np.random.normal(mean, sd, 66)` rounded to 2 decimals, where mean and SD are the "mean ± SD" the paper prints in Tables 1 and 2. Each binary column is a uniform draw compared with the group's printed rate.
- The paper presents the values as measurements on 132 patients. Its text does not say they were simulated.
- The printed means are the generator's parameters, not the workbook's group means (0 of 10 variables match), and the workbook's binary counts differ from the counts in Tables 1 and 3.

## Paper

Alqahtani T. A., Kardm S. M., Alnakhli H. H., Alyazedi F. M., Kandakurti P. K., Reddy R. S. "Impact of early vs. delayed physical therapy on functional recovery, proprioception, and return to sport after anterior cruciate ligament (ACL) reconstruction: a cross-sectional study." *Journal of Orthopaedic Surgery and Research* 2025; 20: 644.
[doi:10.1186/s13018-025-06054-x](https://doi.org/10.1186/s13018-025-06054-x) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12254988).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Electronic supplementary material (`13018_2025_6054_MOESM1_ESM.xlsx`, one sheet) is transcribed in `PMC12254988-acl-physical-therapy.csv`, with the workbook's own column names. The paper does not describe the workbook; its data availability statement says "The data used for this study is publicly available on the ZENODO repository" (doi 10.5281/zenodo.14916250).

What the paper says the data are:

- Abstract: "A cross-sectional study included 132 participants (n = 66 per group) who were evaluated using standardized assessments".
- Variables: "All data were collected by trained physiotherapists and orthopedic specialists at the Department of Orthopedic Surgery and Sports Medicine at KKU Hospital using validated measurement tools and clinical protocols."
- Table 1 caption: "Demographic and clinical characteristics of participants stratified by early and delayed physical therapy initiation following ACL reconstruction".

A search of the article XML for simulation, synthetic, seed, hypothetical, illustration and example finds none of these used about the data.

## Finding

```python
np.random.seed(42)
for group in ("Early PT", "Delayed PT"):
    for mean, sd in TABLE1[group]:       # Age, BMI, Time Since Surgery, Tegner, Y-Balance
        col = np.round(np.random.normal(mean, sd, 66), 2)
    for p in RATES[group]:               # Return-to-Sport, Graft Failure, Lachman, Pivot-Shift
        col = (np.random.random_sample(66) < p).astype(int)
for group in ("Early PT", "Delayed PT"):
    for mean, sd in TABLE2[group]:       # IKDC, Quadriceps, Knee ROM, JPS error, Limits of Stability
        col = np.round(np.random.normal(mean, sd, 66), 2)
```

- **Measurements: 1,320 of 1,320 cells.**
  - Early PT age is `normal(27.4, 3.5)` and Delayed PT age `normal(28.1, 3.7)`, the "27.40 ± 3.50" and "28.10 ± 3.70" of Table 1. The other nine columns take their pairs from Tables 1 and 2 the same way.
  - Every printed value equals the rounded draw. `compare.csv` holds the exact draws and the differences (at most 0.005).
- **Binary outcomes: 528 of 528 cells.**
  - Each column is 1 where a uniform draw is below p. p is the group's printed rate: RTS 78.79% and 65.15% (Table 3), graft failure 4.5% and 7.5% (Table 1), Lachman positive 12/66 and 18/66, Pivot-Shift positive 8/66 and 12/66 (Table 1).
  - The stream fixes p only within an interval, so these cells show that the draws sort the 66 values with a single cut-point and that the printed rate falls inside it (supporting observation 4).
- **One program.** Early PT's five measurements and four binary columns come first, then Delayed PT's, then the second five measurements for Early PT and Delayed PT.

Run `python replay.py` (NumPy only). It writes `compare.csv`, exits non-zero on any mismatch and prints:

    1848 of 1848 published cells reproduced exactly (1320 measurements at 2 decimals, 528 binary cells).

## Published vs generated values

First and last three rows of each group; generated values rounded as printed. All rows are in `compare.csv`.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Age (years)</th><th colspan="2">BMI (kg/m²)</th><th colspan="2">Time Since Surgery (months)</th><th colspan="2">Pre-Injury Activity Level (Tegner Score)</th><th colspan="2">Y-Balance Test Composite Score (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>Early PT</td><td>29.14</td><td>29.14</td><td>24.4</td><td>24.40</td><td>6.61</td><td>6.61</td><td>6.87</td><td>6.87</td><td>94.16</td><td>94.16</td></tr>
<tr><td>3</td><td>Early PT</td><td>26.92</td><td>26.92</td><td>27.41</td><td>27.41</td><td>8.91</td><td>8.91</td><td>5.43</td><td>5.43</td><td>89.68</td><td>89.68</td></tr>
<tr><td>4</td><td>Early PT</td><td>29.67</td><td>29.67</td><td>25.61</td><td>25.61</td><td>6.82</td><td>6.82</td><td>7.23</td><td>7.23</td><td>102.65</td><td>102.65</td></tr>
<tr><td>65</td><td>Early PT</td><td>23.21</td><td>23.21</td><td>23.19</td><td>23.19</td><td>8.78</td><td>8.78</td><td>6.73</td><td>6.73</td><td>98.86</td><td>98.86</td></tr>
<tr><td>66</td><td>Early PT</td><td>30.24</td><td>30.24</td><td>20.26</td><td>20.26</td><td>6.87</td><td>6.87</td><td>2.91</td><td>2.91</td><td>98.11</td><td>98.11</td></tr>
<tr><td>67</td><td>Early PT</td><td>32.15</td><td>32.15</td><td>24.79</td><td>24.79</td><td>8.43</td><td>8.43</td><td>5.57</td><td>5.57</td><td>98.13</td><td>98.13</td></tr>
<tr><td>68</td><td>Delayed PT</td><td>21.92</td><td>21.92</td><td>23.92</td><td>23.92</td><td>8.27</td><td>8.27</td><td>5.93</td><td>5.93</td><td>94.79</td><td>94.79</td></tr>
<tr><td>69</td><td>Delayed PT</td><td>30.11</td><td>30.11</td><td>22.75</td><td>22.75</td><td>6.93</td><td>6.93</td><td>6.33</td><td>6.33</td><td>97.29</td><td>97.29</td></tr>
<tr><td>70</td><td>Delayed PT</td><td>25.65</td><td>25.65</td><td>27.79</td><td>27.79</td><td>12.82</td><td>12.82</td><td>6.8</td><td>6.80</td><td>96.1</td><td>96.10</td></tr>
<tr><td>131</td><td>Delayed PT</td><td>36.5</td><td>36.50</td><td>27.39</td><td>27.39</td><td>10.47</td><td>10.47</td><td>4.66</td><td>4.66</td><td>103.89</td><td>103.89</td></tr>
<tr><td>132</td><td>Delayed PT</td><td>28.77</td><td>28.77</td><td>30.85</td><td>30.85</td><td>8.88</td><td>8.88</td><td>6.89</td><td>6.89</td><td>89.04</td><td>89.04</td></tr>
<tr><td>133</td><td>Delayed PT</td><td>29.02</td><td>29.02</td><td>28.68</td><td>28.68</td><td>8.94</td><td>8.94</td><td>7.19</td><td>7.19</td><td>89.55</td><td>89.55</td></tr>
</table>

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">IKDC Score</th><th colspan="2">Quadriceps Strength (Nm/kg)</th><th colspan="2">Knee ROM (°)</th><th colspan="2">Joint Position Sense Error (°)</th><th colspan="2">Limits of Stability (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>Early PT</td><td>95.64</td><td>95.64</td><td>2.36</td><td>2.36</td><td>136.06</td><td>136.06</td><td>3.12</td><td>3.12</td><td>87.71</td><td>87.71</td></tr>
<tr><td>3</td><td>Early PT</td><td>94.98</td><td>94.98</td><td>2.45</td><td>2.45</td><td>141.88</td><td>141.88</td><td>2.64</td><td>2.64</td><td>83.21</td><td>83.21</td></tr>
<tr><td>4</td><td>Early PT</td><td>81.35</td><td>81.35</td><td>3.26</td><td>3.26</td><td>139.61</td><td>139.61</td><td>3.24</td><td>3.24</td><td>80.26</td><td>80.26</td></tr>
<tr><td>65</td><td>Early PT</td><td>87.08</td><td>87.08</td><td>2.26</td><td>2.26</td><td>130.33</td><td>130.33</td><td>3.38</td><td>3.38</td><td>79.07</td><td>79.07</td></tr>
<tr><td>66</td><td>Early PT</td><td>91.52</td><td>91.52</td><td>1.9</td><td>1.90</td><td>132.08</td><td>132.08</td><td>3.08</td><td>3.08</td><td>76.59</td><td>76.59</td></tr>
<tr><td>67</td><td>Early PT</td><td>88.97</td><td>88.97</td><td>1.86</td><td>1.86</td><td>129.33</td><td>129.33</td><td>3.59</td><td>3.59</td><td>85.82</td><td>85.82</td></tr>
<tr><td>68</td><td>Delayed PT</td><td>75.98</td><td>75.98</td><td>2.2</td><td>2.20</td><td>124.86</td><td>124.86</td><td>2.37</td><td>2.37</td><td>75.91</td><td>75.91</td></tr>
<tr><td>69</td><td>Delayed PT</td><td>93.73</td><td>93.73</td><td>1.67</td><td>1.67</td><td>129.79</td><td>129.79</td><td>4.32</td><td>4.32</td><td>79.16</td><td>79.16</td></tr>
<tr><td>70</td><td>Delayed PT</td><td>85.35</td><td>85.35</td><td>1.74</td><td>1.74</td><td>127.07</td><td>127.07</td><td>2.99</td><td>2.99</td><td>69.92</td><td>69.92</td></tr>
<tr><td>131</td><td>Delayed PT</td><td>88.97</td><td>88.97</td><td>2.48</td><td>2.48</td><td>123.75</td><td>123.75</td><td>2.75</td><td>2.75</td><td>74.93</td><td>74.93</td></tr>
<tr><td>132</td><td>Delayed PT</td><td>81.72</td><td>81.72</td><td>2.04</td><td>2.04</td><td>133.23</td><td>133.23</td><td>3.52</td><td>3.52</td><td>80.5</td><td>80.50</td></tr>
<tr><td>133</td><td>Delayed PT</td><td>70.93</td><td>70.93</td><td>2.74</td><td>2.74</td><td>130.61</td><td>130.61</td><td>4.49</td><td>4.49</td><td>87.99</td><td>87.99</td></tr>
</table>

For the binary columns, the draw u is shown; the value is 1 when u is below the group's rate.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Return-to-Sport Success (1=Yes, 0=No)</th><th colspan="2">Graft Failure (1=Yes, 0=No)</th><th colspan="2">Lachman Test (1=Positive, 0=Negative)</th><th colspan="2">Pivot-Shift Test (1=Positive, 0=Negative)</th></tr>
<tr><th>published</th><th>draw u</th><th>published</th><th>draw u</th><th>published</th><th>draw u</th><th>published</th><th>draw u</th></tr>
<tr><td>2</td><td>Early PT</td><td>1</td><td>0.0912</td><td>0</td><td>0.9504</td><td>0</td><td>0.8767</td><td>0</td><td>0.1845</td></tr>
<tr><td>3</td><td>Early PT</td><td>1</td><td>0.4944</td><td>0</td><td>0.8903</td><td>0</td><td>0.4035</td><td>0</td><td>0.2093</td></tr>
<tr><td>4</td><td>Early PT</td><td>1</td><td>0.0576</td><td>0</td><td>0.4557</td><td>1</td><td>0.1340</td><td>0</td><td>0.3705</td></tr>
<tr><td>65</td><td>Early PT</td><td>0</td><td>0.9012</td><td>0</td><td>0.8522</td><td>0</td><td>0.2769</td><td>0</td><td>0.6686</td></tr>
<tr><td>66</td><td>Early PT</td><td>1</td><td>0.0454</td><td>0</td><td>0.5519</td><td>0</td><td>0.8062</td><td>0</td><td>0.9294</td></tr>
<tr><td>67</td><td>Early PT</td><td>1</td><td>0.2810</td><td>0</td><td>0.5609</td><td>0</td><td>0.7483</td><td>0</td><td>0.5568</td></tr>
<tr><td>68</td><td>Delayed PT</td><td>1</td><td>0.2205</td><td>0</td><td>0.3351</td><td>0</td><td>0.9840</td><td>0</td><td>0.8006</td></tr>
<tr><td>69</td><td>Delayed PT</td><td>1</td><td>0.1864</td><td>0</td><td>0.7435</td><td>0</td><td>0.4093</td><td>0</td><td>0.2002</td></tr>
<tr><td>70</td><td>Delayed PT</td><td>0</td><td>0.7796</td><td>0</td><td>0.1608</td><td>0</td><td>0.8941</td><td>1</td><td>0.1675</td></tr>
<tr><td>131</td><td>Delayed PT</td><td>1</td><td>0.0292</td><td>0</td><td>0.6385</td><td>1</td><td>0.1327</td><td>0</td><td>0.4217</td></tr>
<tr><td>132</td><td>Delayed PT</td><td>0</td><td>0.8258</td><td>0</td><td>0.3976</td><td>0</td><td>0.5675</td><td>0</td><td>0.2768</td></tr>
<tr><td>133</td><td>Delayed PT</td><td>1</td><td>0.1289</td><td>0</td><td>0.2742</td><td>0</td><td>0.6895</td><td>0</td><td>0.5924</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Printed means are the generator's parameters.** None of the 20 group means in the workbook equals its printed mean at 2 decimals, for example Early PT age 26.87 ± 3.19 against "27.40 ± 3.50", IKDC 86.10 ± 6.99 against "85.60 ± 6.80", Limits of Stability 79.30 against "80.20".
2. **Table 1 p-values.** Age, BMI, time since surgery and Tegner score are printed as "< 0.001". A t-test on the printed summaries gives p = 0.266, 0.168, 0.066 and 0.069, and on the workbook 0.198, 0.104, 0.187 and 0.038.
3. **Binary counts.** Table 1 and Table 3 imply positives of 52 and 43 (RTS), 3 and 5 (graft failure), 12 and 18 (Lachman) and 8 and 12 (Pivot-Shift) out of 66. The workbook has 51 and 34, 1 and 6, 19 and 22, and 8 and 11. The printed p-values (0.121, 0.715, 0.299, 0.466) match a continuity-corrected chi-square on the printed counts; the workbook's counts give 0.002 for RTS (uncorrected).
4. **Cut-point intervals.** The 8 columns-by-group are separable by one cut-point in the draws (66 draws each), and each printed rate lies inside its interval, for example Lachman Early PT (0.17701, 0.18188) against 12/66 = 0.18182; the intervals are 0.005 to 0.037 wide.
5. **Values outside the paper's definitions.** All 132 Tegner scores have decimals (2.91 to 11.42; one is above 10), although the Tegner Activity Scale is conventionally a whole-number 0 to 10 scale. Seven of 132 values for time since surgery fall outside the stated 6 to 12 months (4.46 to 12.82), and 12 Y-Balance composite scores exceed 100%.
6. **Table 2 effect sizes.** Cohen's d recomputed from the printed summaries equals the printed values (0.69, 0.74, 0.66, 0.88, -0.61, 0.66). From the workbook it is 0.81, 0.54, 0.47, 0.99, -0.59 and 0.29.
7. **Table 4.** The workbook gives r = 0.13 between IKDC and RTS success against the printed 0.58.

## Not explained

- **Why the printed summaries equal generator parameters** is not explained here.
- **Table 1 Sex and Dominant Leg** have no columns in the workbook, so they cannot be compared.
- **The binary cut-points.** Any p inside the intervals of observation 4 gives the same cells; the printed rates are one consistent choice.
- **Table 4 and Table 1 p-values** do not follow from the workbook (observations 2, 3, 7). "Proprioception" in Table 4 is not defined.

## Open checks

- The Zenodo dataset (doi 10.5281/zenodo.14916250) named in the data availability statement was not fetched; compare it with the workbook.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- NumPy's legacy `normal` uses the polar method, which draws pairs of uniform doubles and rejects some. The screen counts positions in normals. After Early PT's 330 normals the four binary columns use 264 doubles, which the screen's block table records as a jump from position 330 to 520 (and from 850 to 1048 after Delayed PT's first five columns); the table is in the kit section below.

## Related reproductions

Same full author name and King Khalid University in both articles; screen output only, not replayed here.

- Related flagged paper (no reproduction repo yet): Alkhamis B et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): ALMohiza M et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-05683-6](https://doi.org/10.1186/s13018-025-05683-6); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis B et al. 2024, *PLOS ONE*, [10.1371/journal.pone.0298625](https://doi.org/10.1371/journal.pone.0298625); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Anand S et al. 2025, *PLOS One*, [10.1371/journal.pone.0323457](https://doi.org/10.1371/journal.pone.0323457); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Koura G et al. 2026, *Frontiers in Medicine*, [10.3389/fmed.2026.1760680](https://doi.org/10.3389/fmed.2026.1760680); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Kardm S et al. 2025, *Frontiers in Aging Neuroscience*, [10.3389/fnagi.2025.1615399](https://doi.org/10.3389/fnagi.2025.1615399); shared authors Alnakhli, Kardm, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy R et al. 2025, *Frontiers in Neurology*, [10.3389/fneur.2025.1601778](https://doi.org/10.3389/fneur.2025.1601778); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Koura G et al. 2025, *Frontiers in Pediatrics*, [10.3389/fped.2025.1595125](https://doi.org/10.3389/fped.2025.1595125); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis B et al. 2025, *Frontiers in Psychiatry*, [10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894); shared authors Alnakhli, Alyazedi, Kardm, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy R et al. 2024, *Frontiers in Public Health*, [10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882); shared authors Alnakhli, Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani A et al. 2025, *Frontiers in Public Health*, [10.3389/fpubh.2025.1497079](https://doi.org/10.3389/fpubh.2025.1497079); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Reddy R et al. 2024, *PeerJ*, [10.7717/peerj.17630](https://doi.org/10.7717/peerj.17630); shared authors Alnakhli, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy R et al. 2025, *PeerJ*, [10.7717/peerj.20372](https://doi.org/10.7717/peerj.20372); shared authors Alnakhli, Alyazedi, Reddy.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Age (years)' | `np.random.seed(42)`, then `np.random.normal(27.4, 3.5, 66)` | — | 0–65 | 66 of 66 |
| F1B2 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Age (years)' | `np.random.seed(42)`, then `np.random.normal(28.1, 3.7, 586)` | — | 520–585 | 66 of 66 |
| F1B3 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(24.6, 2.8, 132)` | — | 66–131 | 66 of 66 |
| F1B4 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(25.3, 3, 652)` | — | 586–651 | 66 of 66 |
| F1B5 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Time Since Surgery (months)' | `np.random.seed(42)`, then `np.random.normal(8.2, 1.5, 198)` | — | 132–197 | 66 of 66 |
| F1B6 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Time Since Surgery (months)' | `np.random.seed(42)`, then `np.random.normal(8.7, 1.6, 718)` | — | 652–717 | 66 of 66 |
| F1B7 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Pre-Injury Activity Level (Tegner Score)' | `np.random.seed(42)`, then `np.random.normal(6.8, 1.2, 264)` | — | 198–263 | 66 of 66 |
| F1B8 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Pre-Injury Activity Level (Tegner Score)' | `np.random.seed(42)`, then `np.random.normal(6.4, 1.3, 784)` | — | 718–783 | 66 of 66 |
| F1B9 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Y-Balance Test Composite Score (%)' | `np.random.seed(42)`, then `np.random.normal(95.3, 4.5, 330)` | — | 264–329 | 66 of 66 |
| F1B10 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Y-Balance Test Composite Score (%)' | `np.random.seed(42)`, then `np.random.normal(92.1, 4.8, 850)` | — | 784–849 | 66 of 66 |
| F1B11 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'IKDC Score' | `np.random.seed(42)`, then `np.random.normal(85.6, 6.8, 1114)` | — | 1048–1113 | 66 of 66 |
| F1B12 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'IKDC Score' | `np.random.seed(42)`, then `np.random.normal(80.4, 7.3, 1444)` | — | 1378–1443 | 66 of 66 |
| F1B13 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Quadriceps Strength (Nm/kg)' | `np.random.seed(42)`, then `np.random.normal(2.3, 0.4, 1180)` | — | 1114–1179 | 66 of 66 |
| F1B14 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Quadriceps Strength (Nm/kg)' | `np.random.seed(42)`, then `np.random.normal(2, 0.5, 1510)` | — | 1444–1509 | 66 of 66 |
| F1B15 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Knee ROM (°)' | `np.random.seed(42)`, then `np.random.normal(135.2, 4.8, 1246)` | — | 1180–1245 | 66 of 66 |
| F1B16 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Knee ROM (°)' | `np.random.seed(42)`, then `np.random.normal(130.8, 5.2, 1576)` | — | 1510–1575 | 66 of 66 |
| F1B17 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Joint Position Sense Error (°)' | `np.random.seed(42)`, then `np.random.normal(3.1, 0.6, 1312)` | — | 1246–1311 | 66 of 66 |
| F1B18 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Joint Position Sense Error (°)' | `np.random.seed(42)`, then `np.random.normal(3.5, 0.7, 1642)` | — | 1576–1641 | 66 of 66 |
| F1B19 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Limits of Stability (%)' | `np.random.seed(42)`, then `np.random.normal(80.2, 5.4, 1378)` | — | 1312–1377 | 66 of 66 |
| F1B20 | 13018_2025_6054_MOESM1_ESM.xlsx [Sheet1], column 'Limits of Stability (%)' | `np.random.seed(42)`, then `np.random.normal(76.4, 6.1, 1708)` | — | 1642–1707 | 66 of 66 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC12254988-acl-physical-therapy.csv` | the supplementary workbook, transcribed |
| `replay.py` | regenerates every cell with NumPy and compares it; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell, plus the uniform draws of the binary columns |
| `checks.py` | the supporting observations above |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors extend their appreciation to the Deanship of Research and Graduate Studies at King Khalid University for funding this work through the Large Research Project under grant number: GRP.2/22/46."
