---
name: mofa_implementation
description: MOFA2 R workflow — create_mofa (features x samples) → default data/model/training options → prepare_mofa → run_mofa(use_basilisk = TRUE) → variance explained, weights; num_factors, spikeslab_weights, drop_factor_threshold, maxiter, convergence_mode; guards; restarts; SVI; non-convergence fixes
metadata:
  type: stat-fact
---

Package: Bioconductor `MOFA2` 1.20.2 (installed locally, Bioc 3.22; verified 2026-12-11; GitHub master = 1.24.0) w/ Python backend `mofapy2`. Protocol: R ≥4.0 (tested 4.2.2), `BiocManager::install("MOFA2")`, ~1–3 h; protocol does not mention Python backend.
- Backend trap: `run_mofa(object, outfile = NULL, save_data = TRUE, use_basilisk = FALSE)`. Default FALSE needs `mofapy2` in the reticulate Python; locally not present → stops 'mofapy2 is not detected'. Use `use_basilisk = TRUE`: builds conda env `mofa_env` (python 3.12.12, mofapy2==0.7.3) on first call → needs network once, then offline. Alternative: `reticulate::use_python(..., force = TRUE)` on a Python with `pip install mofapy2`.
- `outfile` NULL → model saved to `tempdir()` (lost after session) → set `outfile` to the analysis results dir. Existing file is overwritten.

Input:
- Named list of views, each matrix features as rows × samples as columns; NA allowed. Orientation pitfall vs mixOmics → [[mofa_diablo_matrix_orientation]].
- Protocol input already filtered (low abundance / >50% missing), log2, z-scored per feature (Anagho-Mattanovich2026-ju).
- Feature filtering (Argelaguet2020-gn): highly variable features per view → less feature imbalance, simpler interpretation, faster training. Larger views contribute more to latent space just by carrying more variation → keep per-view feature counts within same order of magnitude. **Modifiable:** N per view (paper applications top 2500–5000; protocol troubleshooting top 2000–5000 per layer).
- Normalise to match likelihood, usually Gaussian (Argelaguet2020-gn): counts → size-factor normalisation + variance-stabilising transform (or log); methylation rates → M-values. Regress technical covariates out of each view before fitting, or model batch as group → [[mofa_multigroup]].
- CLL per-view decisions (Argelaguet2018-to, transferable): RNA-seq → DESeq2 `estimateSizeFactors` + `varianceStabilizingTransformation`, filter low counts, top 5000 most variable genes; methylation → M-values, top 1% most variable CpGs; exclude Y-chromosome genes (mRNA) and sex-chromosome CpGs (methylation) (rationale not stated; inference: avoids sex-driven factor); binary mutations kept if present in ≥3 samples (likelihood per view not stated p.10; Bernoulli inferred from p.2 "combined likelihood models"); drug response thresholded at 1.1 "to remove outliers"; keep samples with ≥2 views (N = 200; ~40% had ≥1 view missing). **Modifiable:** feature counts, sample inclusion rule.

Steps (Anagho-Mattanovich2026-ju steps 5–10):
```r
data_list <- list(Transcriptomics = t(tx), Proteomics = t(px), Metabolomics = t(mx))
MOFAobject <- create_mofa(data_list)
data_opts  <- get_default_data_options(MOFAobject)
model_opts <- get_default_model_options(MOFAobject); model_opts$num_factors <- 5
train_opts <- get_default_training_options(MOFAobject)
train_opts$convergence_mode <- "fast"; train_opts$seed <- 42   # both already defaults → no-op
MOFAobject <- prepare_mofa(object = MOFAobject, data_options = data_opts,
                           model_options = model_opts, training_options = train_opts)
MOFAobject <- run_mofa(MOFAobject, outfile = "<results_dir>/mofa_model.hdf5", use_basilisk = TRUE)
r2 <- calculate_variance_explained(MOFAobject)
plot_variance_explained(MOFAobject, plot_total = TRUE)
plot_factors(MOFAobject, factors = 1:5)
weights <- get_weights(MOFAobject, views = "all", factors = "all", as.data.frame = TRUE)
plot_weights(MOFAobject, view = "Transcriptomics", factors = 1, nfeatures = 10)
```
- `plot_weights` formal arg = `factors` (protocol's `factor =` works only via R partial matching). Sample scores `get_factors()` → [[mofa_downstream_analysis]].
- `prepare_mofa` guards (warnings): any group < 10 samples; any view < 15 features; any view > 10000 features (stricter selection advised); `num_factors` > 50 (slow); total N < 4 × `num_factors` → suggests max ~floor(N/4).

Model options (`get_default_model_options`):
- `num_factors`: base 10, overridden by sample-size heuristic N ≤ 25 → 5, N ≤ 1e3 → 15, N ≤ 1e4 → 20, N > 1e4 → 25. Protocol starts at 5; too many can hamper convergence.
- `likelihoods` per view ("gaussian", "bernoulli", "poisson"; default all gaussian).
- `ard_weights = TRUE` (view-wise ARD); `spikeslab_weights = FALSE` (feature-level spike-and-slab; default FALSE since Bioc 3.18, TRUE up to ≥ RELEASE_3_14; roxygen on master still says TRUE — contradicts code) → set `model_opts$spikeslab_weights <- TRUE` for feature-level sparsity. `ard_factors` FALSE (TRUE auto when groups > 1), `spikeslab_factors = FALSE`.

Training options (`get_default_training_options`) + defaults: `maxiter` 1000, `convergence_mode` "fast", `drop_factor_threshold` -1, `verbose` FALSE, `startELBO` 1, `freqELBO` 5, `stochastic` FALSE, `gpu_mode` FALSE, `gpu_device` NULL, `seed` 42, `outfile` NULL, `weight_views` FALSE, `save_interrupted` FALSE.
- Factor pruning: protocol claims auto-pruning — CORRECTED: `drop_factor_threshold = -1` = no dropping; ARD shrinks unused factors toward zero but they stay. Drop: `train_opts$drop_factor_threshold <- 0.01` (factors < 1% variance). Passed to mofapy2 as `dropR2` (verified in `.run_mofa_reticulate`).
- Convergence: `convergence_mode` "fast"/"medium"/"slow" = deltaELBO thresholds 0.0005% / 0.00005% / 0.000005%; anything else → error. No numeric tolerance field; protocol's "elbo_opts" does not exist in MOFA2.

Number of factors:
- ARD learns effective number; user sets only starting `num_factors`, then filters factors below a variance-explained cut-off (per view or across views). **Modifiable:** cut-off by aim: K < 10 enough for overview of major sources; imputation needs lower cut-off to keep small factors. Paper applications kept factors ≥ 1% variance (Argelaguet2020-gn).
- MOFA v1 (R `MOFAtools`, github.com/bioFAM/MOFA, superseded) pruned during training: init K = 25, drop below 2% variance in ≥1 view (Argelaguet2018-to) — likely source of protocol's "auto-prune" claim. MOFA2 equivalent: `train_opts$drop_factor_threshold <- 0.02`. v1 with fixed K → threshold ignored. **Modifiable:** initial K, threshold.
- Robustness check (Dugourd2024-ik, NCI60, n = 58 cell lines): fit over a range of max factors (Methods: 5–15, 20, 58 = n; Results: 4–15), Pearson-correlate weight matrices across models (Supp Fig S4), keep setting where factors stop changing. Paper inconsistent: Results say 9 factors for any cap ≥ 9; Methods keep 10-max-factor model. **Modifiable:** factor range.
- NCI60 run (mofapy2 via Python): spikeslab_weights = True, ard_weights = True, Gaussian ×3, scale_views = scale_groups = False, dropR2 = 0.001 (R: `drop_factor_threshold = 0.001`), iter = 1000, seed = 1. Inputs: top 6000 most variable genes, top 60% most variable proteins, 139 metabolites (preprocessing → paper Methods 4.1).

Restarts (ELBO non-convex; paper restart counts + PC-initialisation claim → [[mofa_framework]]). MOFA2: refit with different `train_opts$seed`, collect list `models`, then
```r
compare_factors(models)            # |Pearson r| heatmap of factors across runs; block-diagonal = robust
compare_elbo(models, log = FALSE)  # bar chart of final ELBO
best <- select_model(models, plot = FALSE)  # highest ELBO
```
**Modifiable:** number of restarts. Caveat: PC initialisation (no random component; mofapy2 behaviour unverified) → seed restarts may give near-identical fits → use subsampling for stability.

Variance explained:
- `calculate_variance_explained(object, views = "all", groups = "all", factors = "all")`; R²_gmk = 1 − Σ(Y_gm − W_mk Z_gk)² / Σ Y_gm² per group × view × factor. Code: denominator = raw (uncentred) sum of squares of intercept-removed data, missing ignored, negatives clipped to 0 → meaningful only with centred data (default `center_groups = TRUE`).
- `plot_variance_explained(object, x = "view", y = "factor", split_by = NA, plot_total = FALSE, factors = "all", min_r2 = 0, max_r2 = NULL, legend = TRUE, use_cache = TRUE, ...)`; x/y/split_by take "view"/"factor"/"group". `plot_variance_explained_per_feature(object, view, features = 10, ...)` = per-feature R².

Reading output:
- Active factors = explain relevant variance in ≥1 layer; threshold context-specific (protocol).
- `plot_variance_explained` → layers per factor (shared vs layer-specific). `plot_factors` → factors separate conditions/time points, or reflect batch/outliers?
- Top features: protocol uses |weight| > 0.9 or top 10. `get_weights(object, views, factors, abs = FALSE, scale = FALSE, as.data.frame = FALSE)` default raw weights → 0.9 cutoff meaningful only with `scale = TRUE` or on `plot_weights` output (default `scale = TRUE`, max |w| of plotted data). `get_weights(scale = TRUE)` divides by max |w| PER VIEW with default `as.data.frame = FALSE`, but by max over ALL returned views with `as.data.frame = TRUE` (as in Steps code) → weights not comparable across views; for within-view scaling keep list output or call per view.
- Protocol observation: weight plots often linear at extremes w/ many features > 0.9 → broad coordinated change, not sparse signal.
- Coherence check before enrichment: bimodal weights (clear positive + negative extremes) → likely coherent process w/ up/down regulation; uniform weights → probably not coherent, enrichment less meaningful.
- Post-fit recipe → [[mofa_downstream_analysis]].

Non-convergence fixes (protocol Problem 1, in order; causes = over-complex model or poor data quality):
1. Reduce initial `num_factors` (ARD shrinkage; pruning only if `drop_factor_threshold` > 0).
2. Raise `train_opts$maxiter` to 5000 or 10000 (default 1000).
3. Stricter filtering: top 2000–5000 most variable features per layer.
4. Verify z-scoring on every layer; extreme outliers / mis-scaled data block convergence.
5. Factors < 5% variance after a few hundred iterations → fitting noise.
6. Near-convergence not reaching threshold → tighter `convergence_mode` ("medium"/"slow"); protocol's "lower tolerance via elbo_opts" removed (option does not exist).

Stochastic VI (SVI) — not for bulk cohorts of ~100s:
- Efficient only when n samples >> n features (Argelaguet2020-gn). `train_opts$stochastic = TRUE` → message recommending N > 1e4 + GPU; with N < 1e4 → warning. Clinical cohorts: keep `stochastic = FALSE`.
- Enable: `train_opts$stochastic <- TRUE`; optional `prepare_mofa(..., stochastic_options = so)`, `so <- get_default_stochastic_options(MOFAobject)` (defaults filled if omitted). Stochastic options with `stochastic = FALSE` → error.
- Defaults: `batch_size = 0.5` (must be one of 0.05, 0.10, 0.15, 0.20, 0.25, 0.50), `learning_rate = 1.0` (starting τ, (0,1]), `forgetting_rate = 0.5` (κ, (0,1]), `start_stochastic = 1`. Paper: forgetting rate 0.25 → package default differs.
- Step size ρ_t = τ / (1 + κ t)^(3/4); larger batch → more precise gradient, slower. Hyperparameters fairly robust in simulation, but authors advise grid-search model selection. **Modifiable:** batch_size, learning_rate, forgetting_rate.

**Source:** Anagho-Mattanovich2026-ju p.4, p.6–10; Baiao2025-kl p.4; Argelaguet2018-to p.2, p.9-11; Argelaguet2020-gn p.4, p.6, p.8, p.11-15; Dugourd2024-ik p.11, 21-23, 50-51; cosmosR vignettes/MOFA_to_COSMOS.md (verified 2026-12-11); pkg MOFA2 1.20.2 installed (formals, defaults, prepare_mofa/run_mofa/.run_mofa_reticulate/calculate_variance_explained source, mofa_env; verified 2026-12-11; get_weights body + default options re-checked 2026-12-13); bioc/MOFA2 RELEASE_3_14 (spikeslab history, 2026-12-10)
