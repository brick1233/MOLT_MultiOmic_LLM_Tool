---
name: convention_coldata_baseline_covariate
description: Add per-subject baseline feature level (logcounts row) to colData(sce) as a covariate — subject ID key (e.g. subject_id) in lookup rownames, instantiate column NA, fill per subject, stopifnot no NA
metadata:
  type: general-fact
---

Per-subject baseline feature from `logcounts` (the level, NOT `zero_scaled`) added to `colData(sce)` as a covariate. Example `Initial_gly_Nightingale`, subject key `subject_id`, baseline label = study's baseline `Timepoint` level (confirm from study data):

```r
# baseline glycine from the logcounts assay (the LEVEL), keyed by subject_id in the ROWNAMES
sce_baseline <- sce[ , sce$Timepoint == "your_baseline_timepoint"]
baseline_gly_by_subject_key <- t(assay(sce_baseline, "logcounts")["Gly", , drop = FALSE])
rownames(baseline_gly_by_subject_key) <- sce_baseline$subject_id
stopifnot(!any(duplicated(rownames(baseline_gly_by_subject_key))))

# instantiate the initial-gly column then fill by subject_id
sce$Initial_gly_Nightingale <- NA
for(pt_subject_id in unique(sce$subject_id)){
  #get the pt's initial [gly] signal and fill in their colData
  baseline_gly <- as.numeric(baseline_gly_by_subject_key[pt_subject_id, "Gly"])
  sce[ , sce$subject_id == pt_subject_id]$Initial_gly_Nightingale <- baseline_gly
}

# check if any are missing
stopifnot(!any(is.na(sce$Initial_gly_Nightingale)))
```

Same loop builds sibling `Initial_alaGly_Nightingale` from the `ala_gly_ratio` row. Both baseline LEVELS → legitimate covariates/moderators per [[stat_baseline_not_change_covariate]] — used as moderator term in treatment-interaction designs. Cross-platform analogue (scaled feature from another SCE) → [[cross_platform_feature_as_scaled_predictor]].
<!-- improve: note any other baseline metabolite you'd want carried this way -->
