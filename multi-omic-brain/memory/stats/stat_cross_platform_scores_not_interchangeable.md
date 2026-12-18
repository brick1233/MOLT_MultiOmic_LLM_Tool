---
name: stat_cross_platform_scores_not_interchangeable
description: Same-construct scores built on two platforms (e.g. signature predicted on one omic vs measured on another) not interchangeable — measure concordance before substitution
metadata:
  type: stat-fact
  kind: convention
---

Signature/risk score for one construct derived on two platforms (e.g. lasso-predicted on NMR vs measured on MS metabolomics) can agree only weakly (e.g. r ≈ 0.3). Neither validates the other; claim resting on one platform's score = unreplicated on the other. Naming such rows by platform → [[derived_feature_rowdata_provenance]]. Same analyte measured on two platforms (feature level, keep one copy before integration) → [[cross_block_duplicate_features]]; raw values on different platform scales / matching processing stage → [[cross_platform_matched_processing_stage]].

**Why:** Different platforms capture different feature sets + noise; shared name ≠ shared quantity. Weak concordance bounds how far one can proxy the other.
<!-- improve: add your own language or context here -->
**How to apply:** Before substituting one platform's score for another, or pooling them → compute Pearson + Spearman concordance on overlapping samples; report it alongside any claim. Check agreement is stable across sample subsets (e.g. all samples vs baseline-only) before attributing weak agreement to sampling. Low r → keep scores separate, label by platform.
<!-- improve: your shorthand or trigger condition -->
