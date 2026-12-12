---
title: Project Bibliography (with verification status)
category: project
sources:
  - Web research 2026-12-10
updated: 2026-12-10
tags: [references, bibliography, related-work]
---

# Project Bibliography

> **Rol:** Bu sayfa genişletilmiş bir kaynakçadır. Ayrıntılı incelenmiş 7 kaynak kaydı, [Literatür ve Benzer Problemler](similar-problems-and-literature.md) sayfasında kanoniktir.

> **Legend:**
> - ✅ = authors, title, venue and year confirmed by web search during research. Volume and page numbers were added from memory, so re-check them too.
> - 🔶 = well-known but details (volume, pages) **not yet re-checked**; verify on Google Scholar / DOI before putting it in the IEEE paper.
>
> Never cite a paper you have not opened yourself.

## Surveys & benchmarks
- ✅ M. W. Carter, G. Laporte, S. Y. Lee, "Examination timetabling: Algorithmic strategies and applications," *J. Oper. Res. Soc.*, 47(3):373–383, 1996. Introduced the Toronto benchmark and graph-colouring heuristics.
- ✅ R. Qu, E. K. Burke, B. McCollum, L. T. G. Merlot, S. Y. Lee, "A survey of search methodologies and automated system development for examination timetabling," *J. Scheduling*, 12(1):55–89, 2009. Standard survey; clears up the confusion between Toronto data versions.
- ✅ S. Ceschia, L. Di Gaspero, A. Schaerf, "Educational timetabling: Problems, benchmarks, and state-of-the-art results," *Eur. J. Oper. Res.*, 308(1):1–18, 2023. Most recent survey, with best-known upper and lower bounds.
- 🔶 B. McCollum et al., "Setting the research agenda in automated timetabling: The second International Timetabling Competition," *INFORMS J. Computing*, 22(1):120–130, 2010.
- 🔶 B. McCollum, P. McMullan, A. J. Parkes, E. K. Burke, R. Qu, "A new model for automated examination timetabling," *Annals of OR*, 194:291–315, 2012.
- ✅ E. Özcan, E. Ersoy, "Final exam scheduler – FES," *IEEE CEC*, 2005. Source of the Yeditepe dataset. 🔶 for the exact venue details.
- 🔶 A. J. Parkes, E. Özcan, "Properties of Yeditepe examination timetabling benchmark instances," *PATAT*, 2010.

## Exact / MILP / decomposition
- 🔶 T. Müller, "ITC2007 solver description: A hybrid approach," *Annals of OR*, 172:429–446, 2009. ITC-2007 exam-track winner (UniTime).
- 🔶 T. Arbaoui, J.-P. Boufflet, A. Moukrim, "Preprocessing and an improved MIP model for examination timetabling," *Annals of OR*, 229:19–40, 2015.
- 🔶 G. Lach, M. E. Lübbecke, "Curriculum based course timetabling: new solutions to Udine benchmark instances," *Annals of OR*, 194:255–272, 2012. Exact time→room decomposition via Hall's theorem.
- 🔶 S. M. Al-Yakoob, H. D. Sherali, M. Al-Jazzaf, "A mixed-integer mathematical modeling approach to exam timetabling," *Comput. Manag. Sci.*, 7:19–46, 2010.
- 🔶 J. N. Hooker, G. Ottosson, "Logic-based Benders decomposition," *Math. Programming*, 96:33–60, 2003.
- 🔶 E. K. Burke, J. Mareček, A. J. Parkes, H. Rudová, "A supernodal formulation of vertex colouring with applications in course timetabling," *Annals of OR*, 179:105–130, 2010.
- 🔶 I. Méndez-Díaz, P. Zabala, "A branch-and-cut algorithm for graph coloring," *Discrete Appl. Math.*, 154:826–847, 2006.
- 🔶 M. W. Padberg, "On the facial structure of set packing polyhedra," *Math. Programming*, 5:199–215, 1973.

## Heuristics & metaheuristics
- 🔶 D. Brélaz, "New methods to color the vertices of a graph," *Commun. ACM*, 22(4):251–256, 1979. DSATUR.
- ✅ J. M. Thompson, K. A. Dowsland, "A robust simulated annealing based examination timetabling system," *Computers & OR*, 25(7–8):637–648, 1998. Kempe chains in SA.
- ✅ M. Battistutta, A. Schaerf, T. Urli, "Feature-based tuning of single-stage simulated annealing for examination timetabling," *Annals of OR*, 252:239–254, 2017.
- ✅ R. Bellio, S. Ceschia, L. Di Gaspero, A. Schaerf, "Two-stage multi-neighborhood simulated annealing for uncapacitated examination timetabling," *Computers & OR*, 132:105300, 2021.
- ✅ E. K. Burke, Y. Bykov, "The late acceptance hill-climbing heuristic," *Eur. J. Oper. Res.*, 258(1):70–78, 2017.
- ✅ E. K. Burke, Y. Bykov, J. Newall, S. Petrovic, "A time-predefined local search approach to exam timetabling problems," *IIE Transactions*, 36(6):509–528, 2004. Great Deluge.
- ✅ E. K. Burke, B. McCollum, A. Meisels, S. Petrovic, R. Qu, "A graph-based hyper-heuristic for educational timetabling problems," *Eur. J. Oper. Res.*, 176(1):177–192, 2007.
- 🔶 L. Di Gaspero, A. Schaerf, "Tabu search techniques for examination timetabling," *PATAT 2000*, LNCS 2079, 2001.
- ✅ M. Alzaqebah, S. Abdullah, "An adaptive artificial bee colony and late-acceptance hill-climbing algorithm for examination timetabling," *J. Scheduling*, 17:249–262, 2014.
- ✅ M. Alzaqebah, S. Abdullah, "Hybrid bee colony optimization for examination timetabling problems," *Computers & OR*, 54:142–154, 2015.
- 🔶 N. Leite, F. Melício, A. C. Rosa, "A fast simulated annealing algorithm for the examination timetabling problem," *Expert Syst. Appl.*, 122:137–151, 2019.
- 🔶 S. Ropke, D. Pisinger, "An adaptive large neighborhood search heuristic for the pickup and delivery problem with time windows," *Transportation Science*, 40(4):455–472, 2006. ALNS.

## Fairness, evaluation & statistics
- ✅ A. Muklason, A. J. Parkes, E. Özcan, B. McCollum, P. McMullan, "Fairness in examination timetabling: Student preferences and extended formulations," *Applied Soft Computing*, 55:302–318, 2017. 🔶 confirm venue (some sources list PATAT 2014 / Annals OR).
- ✅ J. Derrac, S. García, D. Molina, F. Herrera, "A practical tutorial on the use of nonparametric statistical tests…," *Swarm Evol. Comput.*, 1(1):3–18, 2011.
- ✅ E. D. Dolan, J. J. Moré, "Benchmarking optimization software with performance profiles," *Math. Programming*, 91:201–213, 2002.
- ✅ R. M. Aiex, M. G. C. Resende, C. C. Ribeiro, "Probability distribution of solution time in GRASP," *J. Heuristics*, 8:343–373, 2002. Time-to-target plots.

## Complexity
- 🔶 R. M. Karp, "Reducibility among combinatorial problems," 1972.
- 🔶 D. Zuckerman, "Linear degree extractors and the inapproximability of max clique and chromatic number," *Theory of Computing*, 3:103–128, 2007.

## Course textbooks (from the syllabus)
Boyd & Vandenberghe 2004; Nocedal & Wright 2006; Winston 2004; Karaboğa 2014 (*Yapay Zeka Optimizasyon Algoritmaları*), the Turkish source for Week 14 metaheuristics. See [Course Overview](../course-overview.md).

## Cross-Links
- [Similar Problems & Literature Map](similar-problems-and-literature.md)
- [Project Blueprint](exam-timetabling-project.md)
