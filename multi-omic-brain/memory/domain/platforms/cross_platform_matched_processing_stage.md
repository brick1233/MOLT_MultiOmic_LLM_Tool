---
name: cross_platform_matched_processing_stage
description: Cross-platform comparison — pull each platform's assay at the same processing stage, expect different units/scale (raw values not comparable), compare via scale-invariant correlation or standardise first, harmonise design column names/levels before binding, confirm compatibility with the user
metadata:
  type: general-fact
  kind: data_practice
---

When comparing platforms (e.g. mass-spec vs NMR metabolomics), pull each platform's assay at the same processing stage / analytic role (e.g. log-transformed, imputed, QC-cleaned) — `<platform_A_assay>` vs `<platform_B_assay>`, even if the assays are named differently.

BUT different assay on a different platform → different units, NOT the same numeric scale. Raw values not directly comparable across platforms. Cross-platform agreement: scale-invariant correlation (Pearson/Spearman) + identity-line scatterplot, or standardise before any raw-value comparison. Same-construct scores across platforms → [[stat_cross_platform_scores_not_interchangeable]].

Platform exports often differ in design column names and factor-level labels (case, label of the baseline level). Before binding platforms, harmonise `<time_column>` / `<baseline_level>` and other design columns across exports.

**Why:** picking the matching processing stage keeps the platforms comparable in analytic role; the scale caveat prevents treating raw values from two platforms as if on one scale; unharmonised design columns/levels break joins and binding silently.
<!-- improve: add the standardization method if a raw-scale comparison is ever needed -->
**How to apply:** cross-platform pull → same processing stage on each platform; compare via rank/linear correlation, or standardise before any raw-value comparison. Harmonise `<time_column>` / `<baseline_level>` across platforms before binding.
When merging cross-platform data, confirm with the user that the merged data are compatible before proceeding.
<!-- improve: your shorthand -->
