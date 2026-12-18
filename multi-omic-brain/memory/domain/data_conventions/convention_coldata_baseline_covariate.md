---
name: convention_coldata_baseline_covariate
description: Add per-subject baseline feature LEVEL (log-scale assay row, not a baseline-subtracted assay) to colData(sce) as a covariate — subject key in lookup rownames, assert no duplicate keys, instantiate column NA, fill per subject, assert no NA
metadata:
  type: general-fact
  kind: data_practice
---

Per-subject baseline feature taken from the log-scale assay (e.g. `logcounts`) — the LEVEL, NOT the baseline-subtracted assay — added to `colData(sce)` as a covariate `<baseline_feature_col>`:

```r
# baseline LEVEL from the log-scale assay, keyed by <subject_key> in the ROWNAMES
sce_baseline <- sce[ , sce$<time_column> == "<baseline_level>"]
baseline_by_key <- t(assay(sce_baseline, "logcounts")["<feature>", , drop = FALSE])
rownames(baseline_by_key) <- sce_baseline$<subject_key>
stopifnot(!any(duplicated(rownames(baseline_by_key))))

# instantiate the column NA, then fill per subject
sce$<baseline_feature_col> <- NA
for(key in unique(sce$<subject_key>)){
  sce[ , sce$<subject_key> == key]$<baseline_feature_col> <- as.numeric(baseline_by_key[key, "<feature>"])
}

# none missing
stopifnot(!any(is.na(sce$<baseline_feature_col>)))
```

Same loop builds sibling baseline columns from any other row, incl. derived rows (`<derived_feature_row>`, e.g. a ratio). Baseline LEVELS → legitimate covariates/moderators per [[stat_baseline_not_change_covariate]] — e.g. as moderator term in treatment-interaction designs. Cross-platform analogue (scaled feature from another SCE) → [[cross_platform_feature_as_scaled_predictor]].
<!-- improve: note any other baseline feature you'd want carried this way -->
