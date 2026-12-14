---
name: diablo_prediction
description: DIABLO new-sample prediction — per-block scores, max/centroids/mahalanobis distance, majority/weighted/average vote, ties = NA, missing blocks tolerated; predict()/perf() output names; training-set block weights inflated for noise blocks
metadata:
  type: stat-fact
---

- New sample: predicted scores t_new^(q), h=1..H, per block via estimated loadings a^(q) → projected into latent space.
- Per-block class via distance: Maximum, Centroids or Mahalanobis (Rohart 2017) → Q class memberships. mixOmics `dist = "max.dist" | "centroids.dist" | "mahalanobis.dist"` (pkg docs, verified 2026-12-10).
- Consensus: (1) majority vote; (2) weighted majority vote, each block weighted by correlation between its latent components and outcome on TRAINING set (intended to up-weight predictive, discard uninformative blocks); (3) average of t_new^(q) across blocks per component, then distance.
- Majority-vote tie → prediction NA, counted as misclassification.
- Vote per block → tolerates MISSING WHOLE BLOCKS at prediction: `predict(model, newdata = list(...))`, newdata names must be subset of `names(object$X)`; missing blocks replaced internally (pkg docs, verified). Singh breast cancer test set lacked proteins; model trained with proteins still predicted. Concatenation cannot do this.
- Outputs (pkg docs, verified): `predict()` → `$MajorityVote`, `$WeightedVote`, `$AveragedPredict`, `$WeightedPredict`; `perf()` → `$MajorityVote.error.rate`, `$WeightedVote.error.rate`, `perf$choice.ncomp$WeightedVote`.
- Choices in papers: Singh2019-wx best = centroids distance + weighted vote (breast cancer), maximum distance + average vote (asthma); Novoloaca2024-mq = Mahalanobis + weighted vote.
- Failure mode (Novoloaca2024-mq): training-set weights inflated for blocks with NO signal — uninformative blocks got LARGER weights and more selected variables (noise scenario: median weight 0.73 in largest block). Large number of selected variables signals inability to find predictive features. → block weights not reliable block-importance measure; on real data DIABLO and PIMKL block weights did not correlate well with single-omic RF performance (though both gave same hierarchy).
- Weighted vote also reduces ties when an even number of blocks disagree (the majority-vote failure case) (Rohart2017-eg p.6). Distance choice for N-integration → [[mixomics_prediction_distances]].

**Source:** Singh2019-wx p.3; Novoloaca2024-mq p.3, p.6, p.8; (mixOmics docs) Bioconductor vignette; pkg source github.com/mixOmicsTeam/mixOmics R/predict.R, R/perf.diablo.R (verified 2026-12-10); Rohart2017-eg p.6
