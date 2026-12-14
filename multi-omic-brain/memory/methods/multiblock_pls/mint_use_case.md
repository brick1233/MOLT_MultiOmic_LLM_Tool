---
name: mint_use_case
description: MINT P-integration in mixOmics — combine several studies on same variables, correcting between-study/batch variation; reproducible discriminative signatures; mint.plsda/mint.splsda (study arg required), variants, no multilevel arg; use, framework, functions in one atom
metadata:
  type: stat-fact
---

- Use: same variables (homogeneous omics) across >1 independent study/platform; P-integration; enables data re-use, increases statistical power.
- Questions: combine datasets accounting for between-study variation? Discriminate samples by outcome? Which variables discriminate across all studies? Signature predicting class of unseen samples?
- Variants: MINT PCA (unsup.), MINT (s)PLS-DA (classification), MINT (s)PLS (regression), MINT block (s)PLS / (s)PLS-DA (>2 blocks).
- Framework: controls study (batch) effects within standard multivariate analysis ((s)PLS / (s)PLS-DA); sparse variants select features.
- Why single-step: the usual P-integration pipeline (batch-correct studies, then a separate classifier) overfits when predicting new samples (Rohart2017-eg p.13); MINT models study effects and classification in one model.
- Functions (verified installed 6.34.0): `mint.splsda(X, Y, ncomp = 2, study, keepX = rep(ncol(X), ncomp), scale = TRUE, tol = 1e-06, max.iter = 100, near.zero.var = FALSE)` — `study` (membership factor) required, no default; also `mint.plsda()`; `tune()` and `predict()` take `study` / `study.test`; `tune.mint.plsda()`, `tune.mint.splsda()`; `perf.assess()` supports MINT (s)PLS-DA. mint.* functions have NO `multilevel` argument.
- Tuning/assessment = Leave-One-Group-Out CV over studies → [[mixomics_performance_assessment]]. External test set may contain samples from a training study or from a new study (`study.test`).
- Plots: `plotIndiv()`, `plotVar()`, `selectVar()`, `plotLoadings()`. Check: per-study sample plots + per-study `plotLoadings` should give consistent weights across studies.
- Example (stemcells, 4 studies, 125×400): optimal ncomp = 1, 2 kept only for 2D plots. MINT sPLS-DA keepX 6, 16 → BER 0.39 vs 0.37 for non-sparse MINT PLS-DA → sparse signature costs little accuracy. Case studies MINT Stem Cells, MINT Microbial.
- Refs: Rohart et al. 2017 BMC Bioinformatics 18:128; Rohart et al. 2016 PeerJ 4:e1845.

**Source:** mixomics.org/mixmint/, mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10); Rohart2017-eg p.2, p.6, p.8, p.13-15; pkg source github.com/mixOmicsTeam/mixOmics R/mint.splsda.R, NAMESPACE (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
