---
name: convention_zero_scale_longitudinal
description: Per-subject baseline subtraction for longitudinal SCE — for loop over subject ID key (e.g. subject_id) subtracts own baseline into a separate zero_scaled assay (logcounts preserved); canonical style
metadata:
  type: stat-fact
---

Standard `zero_scaled` assay build. Copy `logcounts` into a new `zero_scaled` assay, then subtract each subject's own baseline per subject ID key (e.g. `subject_id`), written to that separate assay, logcounts untouched:

```r
# create the "zero_scaled" assay
assay(sce, "zero_scaled") <- assay(sce, "logcounts")

# for each pt, subtract each assay from it's baseline
selected_assay <- "zero_scaled"
baseline_tp <- "your_baseline_timepoint"  # confirm label from study data
for(subject_id in unique(sce$subject_id)){
  # get the assays of the bloke(ett)
  prezero_assay <- assay(sce, selected_assay)[ , which(sce$subject_id == subject_id)]
  baseline_assay <- assay(sce, selected_assay)[ , which(sce$subject_id == subject_id & sce$Timepoint == baseline_tp)]
  
  # baseline assay
  zeroed_assay <-  prezero_assay - baseline_assay
  
  # replace the zeroed assay in the sce!
  assay(sce, selected_assay)[ , which(sce$subject_id == subject_id)] <- zeroed_assay
}
```

**Why:** Per-patient differencing — each timepoint minus that patient's own baseline — removes between-patient baseline-level differences so the model captures within-patient change, not absolute level differences. Targets a different variance component than repeated-measures handling: `duplicateCorrelation()` blocked on subject ID separately accounts for remaining within-patient correlation across repeated timepoints. Complementary, not the same step — zero-scaling does not enable or substitute for the blocking; each addresses a distinct source of variance. Also a style reference — readable, simple, concise `for`-loop SCE manipulation; explicit per-patient logic, no unnecessary abstraction ([[style_no_helper_functions]]). Scaling a `zero_scaled` assay: SD only, never center → [[scale_assay_before_modeling]].
<!-- improve: add your own language or context here -->
**How to apply:** Any longitudinal SCE → copy `logcounts` to a new named assay, set `baseline_tp` to study's actual baseline Timepoint label, loop over subject ID, subtract, write into the separate `zero_scaled` assay (not logcounts). Trigger: zero_scale the assay, subtract baseline from each timepoint.
<!-- improve: your shorthand or trigger condition -->
