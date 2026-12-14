---
name: metabolon_cleaned_assay_equiv_logcounts
description: Metabolon "cleaned" assay = same processing stage as Nightingale "logcounts" but different platform → different scale, not directly comparable on raw values
metadata:
  type: general-fact
---

Metabolon `cleaned` assay (logcounts → imputed → cleaned) is the same processing stage / analytic role as Nightingale `logcounts` (script comment confirms). Pull `cleaned` for Metabolon, `logcounts` for Nightingale.

BUT different assay on a different platform → NOT the same numeric scale (Metabolon rows tagged Nightingale=FALSE; Units `Calculated_Signature` / `relativeSignal_massSpec`). Raw values not directly comparable across platforms. Script sidestepped scale via scale-invariant correlation (Pearson/Spearman) + identity-line scatterplot, not by rescaling — any raw-value cross-platform comparison needs standardization first. Same-construct scores across platforms → [[stat_cross_platform_scores_not_interchangeable]].

Metabolon `Timepoint` column is `TIMEPOINT` (caps), renamed to `Timepoint`; level `Average_Baseline` renamed on import to the study's Nightingale baseline label (study-specific, e.g. `averageBaseline_<study>`).

**Why:** picking the matching processing stage keeps the platforms comparable in analytic role; the scale caveat prevents treating raw Metabolon and Nightingale values as if on one scale.
<!-- improve: add the standardization method if a raw-scale comparison is ever needed -->
**How to apply:** cross-platform pull → `cleaned` (Metabolon) vs `logcounts` (Nightingale); compare via rank/linear correlation, or standardize before any raw-value comparison. Normalize `TIMEPOINT`/`Average_Baseline` to the Nightingale convention before binding.
When merging cross-platform data, confirm with the user that the merged data are compatible before proceeding.
<!-- improve: your shorthand -->
