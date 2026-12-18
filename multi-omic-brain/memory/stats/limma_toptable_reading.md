---
name: limma_toptable_reading
description: Reading limma output — logFC = fitted coefficient (per unit of the PREDICTOR; interaction = difference of slopes); SE = logFC / t; topTable(sort.by = "none") + rowname check before positional bind with rowData; significance overview = summary(decideTests(efit))
metadata:
  type: stat-fact
  kind: reference
---

**logFC = coefficient.** `topTable` labels effect column `logFC`. On log-scale data (`logcounts` / a baseline-subtracted assay) it carries log-FC meaning, but as a fitted coefficient, not a simple two-group FC: continuous predictor → slope (logFC per unit of predictor); interaction term (e.g. `<dose_linear>:<moderator_bin>`) → difference of slopes (how per-unit logFC shifts with moderator). Slope in moderator-positive group = main-effect logFC + interaction logFC.
<!-- improve: your phrasing for the per-unit vs two-group distinction -->

**Per unit of WHAT is set by the predictor, not the model.** Coefficients from different predictors comparable only if predictors share a scale. Never infer that from covariate names — a design mixing covariates in different native units (e.g. a length, a 0/1 grade, a log score) *looks* incomparable but may be uniformly z-scored upstream. Trace predictor back to the assay/transform it was built from before asserting comparability or its absence; a colData column can be filled from a scaled assay far from where the model is written ([[cross_platform_feature_as_scaled_predictor]]).
- Predictor pre-scaled AND outcome row z-scored → cells = SD-outcome per SD-predictor, standardized and comparable matrix-wide; magnitude summaries (RMS, projection, Euclidean clustering on raw coefficients) valid, and per-row rescale before plotting destroys the comparability the design bought. Otherwise magnitude is per-predictor-unit; only scale-free summaries (correlation) compare across predictors.
- Check: `apply(as.data.frame(colData(sce))[, predictor_cols], 2, sd, na.rm = TRUE)` — all ≈1 → pre-scaled. Outcome-side counterpart → [[scale_assay_before_modeling]].

**SE.** `topTable()` emits no SE column. `SE <- logFC / t` — exact, since moderated t = coefficient / moderated SE. Use for SE-weighted downstream (errorbars, `weights = 1/SE^2`; [[weighted_trend_on_scaled_effects]]).

**Feature order before positional bind.** Default `topTable` sorts by p-value → positional `cbind(res, rowData)` silently pairs stats with WRONG annotation. Force `sort.by = "none"`; flag alone not relied on → explicit reorder + identity guard:

```r
res <- topTable(efit, coef = "<coef_of_interest>", number = Inf, sort.by = "none")
res <- res[rownames(sce), ]
stopifnot("ERROR: res row order does not match sce rownames!" = identical(rownames(res), rownames(sce)))
res <- cbind(res, as.data.frame(rowData(sce)))
```

Sort by p-value AFTER the bind if needed. Alternative: merge by rowname / `match()` instead of positional cbind. Optional for log2 data: add percent change = `(2^logFC - 1) * 100` for interpretability. Reindex idiom → [[style_rowname_reindex_align]]; guard style → [[style_defensive_checks]].

**Significance overview** → `summary(decideTests(efit))`: Down/NotSig/Up for EVERY coefficient in one call. Rejected (user): hand-rolled threshold count (`adj.P.Val < 0.05` summed + `cat()`).

```r
# how many sig?
summary(decideTests(efit))
```

**Why:** Misreading coefficient units → false comparability claims across predictors. p-sorted topTable misaligns positional binds silently. `decideTests` applies limma's own adjustment + threshold across all coefficients, so adjustment covariates get eyeballed alongside the coefficient of interest; hand-rolled `cat()` re-implements a threshold limma owns, reports one coefficient, hides direction.
<!-- improve: add your own language or context here -->
**How to apply:** Interpreting/comparing logFC → trace predictor scale first. Need SE → `logFC / t`. Any topTable → rowData bind → `sort.by = "none"` + reorder + `stopifnot` (percent change optional). Post-`eBayes` significance summary → `summary(decideTests(efit))`; manual count only when user asks for one specific number. Defaults (`number = 10` truncation, `decideTests` args) → [[limma_implementation]].
<!-- improve: your words on when a manual count IS wanted, and whether decideTests args (p.value=, lfc=, adjust.method=) ever get set non-default -->
