---
title: Benchmarks & Datasets for Exam Timetabling
category: project
sources:
  - Web research 2026-12-10 (Carter 1996; Qu et al. 2009; McCollum et al. 2010; Özcan & Ersoy 2005; Parkes & Özcan 2010)
updated: 2026-12-10
tags: [toronto, carter, itc-2007, yeditepe, datasets, instance-generator]
---

# Benchmarks & Datasets

> **Rol:** İngilizce teknik referans. **Asıl veri kaynağı, kullanıcının bildirdiği gerçek kurum verisidir.** Bu verinin sözleşmesi, takma kimliklendirme ve ön kontroller [Gerçek Veri ve Benchmark Sözleşmesi](data-and-benchmarks.md) sayfasında kanoniktir.
> Benchmark'lar ikincil kaynaktır ve dış geçerlilik ile ölçekleme deneyleri içindir:
> - **(1)** literatürle karşılaştırma için birkaç Toronto örneği;
> - **(2)** odalı 2–3 ITC-2007 örneği;
> - **(3)** Türkiye bağlamı için **Yeditepe** örnekleri;
> - **(4)** ölçekleme deneyleri için seed'li sentetik üreteç.

## 1. Toronto (Carter) benchmark: uncapacitated, Carter proximity cost
**Cost:** $\frac{1}{S}\sum_{i<j} w_{ij}\,\omega(\lvert t_i-t_j\rvert)$ with $\omega(d)=2^{5-d}$ for $1\le d\le5$ (16/8/4/2/1), else 0. Hard rule: no clashes. **No rooms.**

| Instance | Origin | Exams | Students | Periods | Density |
|---|---|---|---|---|---|
| car-s-91 | Carleton Univ. | 682 | 16,925 | 35 | 0.13 |
| car-f-92 | Carleton Univ. | 543 | 18,419 | 32 | 0.14 |
| ear-f-83 | Earl Haig C.I. | 190 | 1,125 | 24 | 0.27 |
| hec-s-92 | HEC Montréal | 81 | 2,823 | 18 | 0.42 |
| kfu-s-93 | King Fahd Univ. | 461 | 5,349 | 20 | 0.06 |
| lse-f-91 | LSE | 381 | 2,726 | 18 | 0.06 |
| pur-s-93 | Purdue | 2,419 | 30,029 | 42 | 0.03 |
| rye-s-93 | Ryerson | 486 | 11,483 | 23 | 0.08 |
| sta-f-83 | St Andrews HS | 139 | 611 | 13 | 0.14 |
| tre-s-92 | Trent | 261 | 4,360 | 23 | 0.18 |
| uta-s-92 | Toronto (Arts & Sci.) | 622 | 21,266 | 35 | 0.13 |
| ute-s-92 | Toronto (Eng.) | 184 | 2,749 | 10 | 0.08 |
| yor-f-83 | York Mills C.I. | 181 | 941 | 21 | 0.29 |

- Rows car-s-91 to lse-f-91 were confirmed by web search. The other rows are the standard values recalled from the "version I" table; **check them against Qu et al. 2009 before citing**.
- ⚠ **Version confusion:** several Toronto instances circulate in two versions (I/II) with different data. Qu et al. 2009 documents this. Always state which version you used.
- **Good first targets for a MILP:** `hec-s-92` (81 exams, dense), `sta-f-83`, `ute-s-92`, `yor-f-83`, `ear-f-83`. They are small enough for exact solving or a meaningful gap.
- Best-known results are in Ceschia, Di Gaspero & Schaerf (EJOR 2023) and on OptHub (opthub.uniud.it). Do not quote numbers from memory.

## 2. ITC-2007 Track 1 (Examination): capacitated, realistic
**Hard constraints:**
- no student clash;
- room capacity (several exams **may share** a room);
- period length ≥ exam duration;
- period constraints: AFTER, EXCLUSION, EXAM_COINCIDENCE;
- room constraint: EXCLUSIVE.

**Soft constraints (weighted per instance):**
- TwoInARow (consecutive periods, same day);
- TwoInADay (same day, not consecutive);
- PeriodSpread (closer than $g$ periods);
- NonMixedDurations (different durations in one room);
- FrontLoad (large exams late);
- period penalties and room penalties.

| Instance | Exams | Students | Periods | Rooms |
|---|---|---|---|---|
| exam1 | 607 | ~7,890 | 54 | 7 |
| exam2 | 870 | ~12,740 | 40 | 49 |
| exam3 | 934 | ~16,440 | 36 | 48 |
| exam4 | 273 | ~5,045 | 21 | 1 |
| exam5 | 1,018 | ~9,250 | 42 | 3 |
| exam6 | 242 | ~7,910 | 16 | 8 |
| exam7 | 1,096 | ~14,680 | 80 | 15 |
| exam8 | 598 | ~7,720 | 80 | 8 |

- exam1 and exam8 were confirmed by web search; the other rows are approximate (McCollum et al. 2010). There are 8 public instances and 4 later "hidden" ones (12 in total).
- **Downloads and validator:** the official ITC-2007 site (Queen's University Belfast) and the UniTime site. The winning solver is Müller's open-source **UniTime CPSolver**.
- **Good first targets:** **exam4** (273 exams, 1 room) and **exam6** (242 exams, 16 periods).

## 3. Yeditepe University (Turkey): local relevance
- Introduced by **Özcan & Ersoy (2005)** with the FES tool. Data from the Faculty of Engineering & Architecture over 8 semesters (`yue20011`, `yue20012`, …).
- Later translated into **ITC-2007 format** by **Parkes & Özcan (2010)**.
- **Small–medium size** (up to about 200 exams). Hard rules: clash and aggregated seat capacity. Soft rule: spread.
- **Ideal for the MILP**, and it gives the paper a Turkish university context that fits Akdeniz well.
- **Where to find it:** Parkes' Nottingham pages / OptHub.

## 4. Synthetic "Akdeniz CSE-style" generator (our scaling experiments)
Generator spec (deterministic for a given `seed`):
- **Curriculum structure:** 4 year-levels × about 8 compulsory courses, plus an elective pool. Students of year $y$ take all compulsory courses of year $y$, 1–3 electives, and with probability $p_{\text{retake}}$ a lower-year course. This produces **realistic cliques per cohort**.
- **Rooms:** a mix such as 2 amphitheatres (150), 6 classrooms (60), 4 labs (35). Capacities are parameterised.
- **Calendar:** $D$ days × 4 slots (09:00, 11:00, 13:30, 15:30); weekends are excluded.
- **Size tiers:**

| Tier | Exams | Students | Rooms | Days × slots |
|---|---|---|---|---|
| S | 20 | 150 | 5 | 5×3 |
| M | 60 | 600 | 10 | 10×4 |
| L | 150 | 2,000 | 20 | 12×4 |
| XL | 400 | 6,000 | 30 | 15×4 |

- **Output:** a JSON instance. Optionally export to ITC-2007 format, so one parser handles every data source.
- **Tests (TDD):** the generator with the same seed produces an identical file; there are no exams with zero students; at least one feasible instance per tier is checked by DSATUR.

## Cross-Links
- [Experiment Methodology](experiment-methodology.md)
- [Formulation Deep-Dive](formulation-deep-dive.md)
- [Similar Problems & Literature Map](similar-problems-and-literature.md)
- [References](references.md)
