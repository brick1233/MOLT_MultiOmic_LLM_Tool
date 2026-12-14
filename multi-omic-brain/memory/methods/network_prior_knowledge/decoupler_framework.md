---
name: decoupler_framework
description: decoupleR methods and benchmark — 11 activity methods, how ULM/MLM/WSUM/consensus score, method agreement, top performers, effect of weights, robustness to edge noise, speed, limits
metadata:
  type: stat-fact
---

Methods (p.1): the paper lists 11: AUCell, fgsea, GSVA, ORA, ULM (adapted from Teschendorff & Wang 2020), VIPER, others (Supp Table S1, not read). Package source files also list MLM, WSUM, WMEAN, UDT, MDT.
Scoring (pkg source 2.19.1):
- ULM: per sample, Pearson r between feature values and one source's weights (`mor`; features not targeted by that source = 0 per docs) → t = r·sqrt(df/((1−r)(1+r))), df = n features shared by mat and network − 2; two-sided t p-value. One source at a time.
- MLM: per sample, one linear model `lm(values ~ mor_mat)` on ALL sources' weights jointly (intercept fitted, then dropped from output); activity = t of each source coefficient. Accounts for target overlap between regulators; fails on collinear sources.
- WSUM: weighted sum (mor × value). `norm_wsum` = z vs a permutation null (row shuffles, `times`); `corr_wsum` = wsum × −log10(p).
- Consensus: paper calls it a "mean z-score across methods" (p.2). In code, each method's scores are scaled by SD within sign (no centring) and averaged per source × condition; then p = 2·pnorm(−|score|).
Benchmark (p.2): recover the perturbed regulator in single-gene perturbation sets.
- RNA-seq: TFs with DoRothEA (Holland 2020 collection). Phospho: kinases with a kinase–substrate network (Hernandez-Armenta 2017).
- Focus is sensitivity.
- Robustness: add or delete a % of resource edges.
Results (p.2):
- Score distributions differ by method (Supp Fig S1).
- Agreement: median Spearman between methods 0.52 (RNA), 0.65 (phospho); top-5% overlap Jaccard 0.23 / 0.21.
- Top 3: consensus, MLM, ULM.
- Weight-aware methods do better WITH weights (one-sided Wilcoxon P < 2.2e-16).
- Edge noise: activities correlate with originals at Spearman 0.84 after adding edges vs 0.77 after deleting. Both lower predictive performance, and deletion is worse (Tukey HSD adj. P < 2.2e-16). → Resource completeness (missing true edges) matters more than false edges.
- Speed: median 1.44 ms (R) vs 0.44 ms (Python) per sample × regulator (i7-8550U).
Limits:
- Benchmark covers only TF and kinase perturbation recovery (sensitivity), not specificity or clinical phenotype association.
- Activities are only as good as the resource (biased to well-studied regulators).
- Method disagreement is large → pre-specify the method.
- Single-sample scores are relative to the input scaling; `center` changes their meaning (inference).
Assumption (all footprint methods): target abundance changes reflect upstream regulator activity → [[footprint_activity_inference]].

**Source:** Badia-I-Mompel2022-mf p.1-2; pkg source decoupleR 2.19.1 GitHub devel R/statistic-ulm.R, statistic-mlm.R, statistic-wsum.R, decoupleR-consensus.R (verified 2026-12-11)
