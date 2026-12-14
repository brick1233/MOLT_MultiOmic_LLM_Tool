---
name: diablo_design_matrix
description: DIABLO design matrix C — null (0) vs full (1) vs intermediate (0.1 default, 0.05, 0.5–0.7); correlation vs discrimination tradeoff, why it exists, how to choose (prior knowledge, PLS threshold 0.8), biased-selection warning
metadata:
  type: stat-fact
---

- C: Q × Q over omics blocks, values in [0,1], diag 0; sets which blocks' components should be correlated (assumed connection strength). Outcome link always on separately ([[diablo_framework]]).
- C_null (off-diagonal 0): blocks independent; focuses on discriminatory variables, ignores most between-block correlation; behaves like other supervised methods (high discrimination, sparse networks). Novoloaca2024-mq used null design when goal = discrimination over cross-omic correlation (per authors' guidance).
- C_full (off-diagonal 1): highly correlated AND discriminatory variables; panels resemble unsupervised methods' (dense networks, few modules, most enriched gene sets) at slight cost to discrimination. Vignette: full design "will favour [correlation], but at the expense of classification accuracy" (mixOmics docs, verified 2026-12-10).
- Intermediate weights allowed → compromise (Rohart 2017). 0.1 all off-diagonal = weak correlation assumption = default when goal is prediction on test samples (mixOmics vignette; Anagho-Mattanovich2026-ju protocol default). Small weights → more predictive signature.
- Troubleshooting values (Anagho-Mattanovich2026-ju): 0.5 or 0.7 when biological signal expected consistent across layers; 0.05 when layers show independent patterns.
- Choosing C: (a) prior biological knowledge; (b) data-driven: pairwise PLS between blocks, if correlation between first components of two blocks > threshold (e.g. 0.8) set c_ij = 1 (Singh2019-wx; Novoloaca: threshold correlation between first components of each block).
- Why tradeoff exists (authors' hypothesis, supported by covariance simulation): covariance constraint forces extraction of COMMON variation across blocks instead of independent block-specific discriminative variation. Simulation: raising between-block covariance significantly raised DIABLO_full error, not DIABLO_null; adding 2nd component set (room for independent info) made both designs similar → if using full design, consider >=2 components (inference from supp Fig S3) (numbers → [[diablo_benchmark_results]]).
- Choose per question, keep fixed between tuning and final model. Revisiting design to improve test performance = biased selection criterion (mixOmics vignette, verified).

**Source:** Singh2019-wx p.3, p.4, p.7; supp p.13-14; Anagho-Mattanovich2026-ju p.7, p.10; Novoloaca2024-mq p.3; (mixOmics docs) Bioconductor vignette DIABLO "Design matrix" (github mixOmicsTeam/mixOmics vignettes/vignette.Rmd, verified 2026-12-10)
