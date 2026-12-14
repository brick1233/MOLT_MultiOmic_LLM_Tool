---
name: intersim_multiomic_simulation
description: InterSIM — R simulator of three interrelated omics (methylation, mRNA, protein) from TCGA ovarian covariance with imposed sample clusters; distribution-free alternative to Gaussian/MOFA-style generators; InterSIM() args/defaults
metadata:
  type: general-fact
---

- Purpose: ground-truth clusters for benchmarking unsupervised (clustering) or supervised (classification) integration. Starts from real TCGA ovarian methylation, mRNA and protein data. Preserves intra- and inter-omic covariance; clusters made by shifting the means of cluster-associated features.
- Why choose it: no distributional assumption imposed. Gaussian simulators favour Gaussian-assuming methods (contrast [[mofa_based_multiomic_simulation]], which may favour latent-factor models).
- R: CRAN `InterSIM` (current 2.3.0; Cantini used 2.2; not installed locally → user runs `install.packages("InterSIM")`). Signature (CRAN source R/InterSIM.R): `InterSIM(n.sample = 500, cluster.sample.prop = c(0.30, 0.30, 0.40), delta.methyl = 2.0, delta.expr = 2.0, delta.protein = 2.0, p.DMP = 0.2, p.DEG = NULL, p.DEP = NULL, sigma.methyl = NULL, sigma.expr = NULL, sigma.protein = NULL, cor.methyl.expr = NULL, cor.expr.protein = NULL, do.plot = FALSE, sample.cluster = TRUE, feature.cluster = TRUE)`.
- Returns list: `dat.methyl` (beta values 0–1), `dat.expr`, `dat.protein` (samples × features), `clustering.assignment` (truth; sub-element names e.g. `subjects`, `cluster.id` per source, check with `str()`).
- **Modifiable:** `n.sample`; `cluster.sample.prop` (length = number of clusters; equal vs unequal sizes); `delta.*` (effect size = mean shift); `p.DMP` (share of differential CpGs); `p.DEG`/`p.DEP` (NULL → features mapped from differential CpGs/mRNAs become differential); `sigma.*`, `cor.*` (covariance/correlation; NULL = built-in estimates).
- Cantini design: n = 100, 5/10/15 clusters, equal or random sizes, 100 datasets. k factors = number of true clusters. Scored by JI/ARI after consensus k-means ([[jdr_factor_evaluation_protocol]]).
- Leng design: n = 100, 1000 features, 5/10/15 clusters, equal vs random sizes; delta values and random-size generator not reported. Metrics → [[embedding_clustering_evaluation_metrics]].
- Limits: fixed to three omic types from ovarian cancer covariance. Not a proteomics/metabolomics/PRS template. Mean-shift signal is easy: all jDR methods scored JI ≥ 0.6 (Cantini); all 6 DL classifiers reached accuracy 1.0 at 5 equal clusters (Leng). Unbalanced cluster sizes lowered performance for most methods (Leng). To get discriminating scenarios lower `delta.*` and/or unbalance cluster sizes (inference).

**Source:** Cantini2021-zy p.4-5, p.11; Leng2022-ql p.6-7, p.17, p.29; pkg docs InterSIM 2.3.0 (CRAN source R/InterSIM.R, docs only, not installed, verified 2026-12-11)
