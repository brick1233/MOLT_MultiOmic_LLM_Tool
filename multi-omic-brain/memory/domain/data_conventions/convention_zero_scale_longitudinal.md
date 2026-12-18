---
name: convention_zero_scale_longitudinal
description: Per-subject baseline subtraction for longitudinal SCE — copy log assay into a new named assay, loop over subject key subtracting each subject's own baseline (original log assay preserved); complements, does not replace, duplicateCorrelation blocking
metadata:
  type: stat-fact
  kind: data_practice
---

Baseline-subtracted assay build. Copy the log-scale assay (e.g. `logcounts`) into a new assay `<change_assay>`, then subtract each subject's own baseline per subject key, written to that separate assay, original untouched:

```r
# new assay = copy of the log-scale assay
assay(sce, "<change_assay>") <- assay(sce, "logcounts")

# per subject: subtract that subject's baseline column from all its columns
for(key in unique(sce$<subject_key>)){
  subj_cols <- which(sce$<subject_key> == key)
  base_col  <- which(sce$<subject_key> == key & sce$<time_column> == "<baseline_level>")
  assay(sce, "<change_assay>")[ , subj_cols] <- assay(sce, "<change_assay>")[ , subj_cols] - assay(sce, "<change_assay>")[ , base_col]
}
```

**Why:** Per-patient differencing — each timepoint minus that patient's own baseline — removes between-patient baseline-level differences so the model captures within-patient change, not absolute level differences. Targets a different variance component than repeated-measures handling: `duplicateCorrelation()` blocked on subject key separately accounts for remaining within-patient correlation across repeated timepoints. Complementary, not the same step — baseline subtraction does not enable or substitute for the blocking; each addresses a distinct source of variance. Loop style: explicit per-subject logic, no unnecessary abstraction ([[style_no_helper_functions]]). Scaling the baseline-subtracted assay: SD only, never center → [[scale_assay_before_modeling]].
<!-- improve: add your own language or context here -->
**How to apply:** Any longitudinal SCE → copy the log assay to a new named assay, set `<baseline_level>` to the data's actual baseline label in `<time_column>`, loop over subject key, subtract, write into the separate assay (never overwrite the log assay). Trigger: zero-scale the assay, subtract baseline from each timepoint.
<!-- improve: your shorthand or trigger condition -->
