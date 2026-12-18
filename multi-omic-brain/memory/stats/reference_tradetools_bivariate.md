---
name: reference_tradetools_bivariate
description: TRADEtools bivariate = preferred way to correlate two studies' per-feature effect estimates (corrects sampling error both sides); outputs, no p/SE -> permutation null, signal-fraction check, quirks
metadata:
  type: stat-fact
  kind: reference
---

Comparing two studies' per-feature effects (treatment vs disease signature, any omics) -> use TRADE (Nadig 2025 Nat Genet, 10.1038/s41588-025-02169-3; R `TRADEtools`, `devtools::install_github("ajaynadig/TRADEtools")`), not naive Spearman/Deming. `TRADE(mode = "bivariate", results1, results2)`; each input data.frame with `log2FoldChange` + `lfcSE`, identical rownames/order.
- Outputs: `TI_correlation` = noise-corrected rho; `cor_raw` = naive; `covariance_matrix` = 2x2 true-effect cov (diag = per-study true-effect variance). Rho meaningful only if both diag > 0.
- No SE/CI/p for rho -> permutation null: shuffle one study's rows across features (effect + SE paired), other study fixed, re-run; `p = (1 + #(|null| >= |obs|)) / (n_valid + 1)`; BH across contrasts. Report as n-1 permutations (observed = one arrangement).
- Signal fraction = diag(covariance_matrix) / var(observed effect) (own construct, not TRADE output): near 0 -> rho unstable, noise correction inflates |rho| toward ±1 -> filter low. > 1 handling depends on SE provenance, not on whether SE was back-calculated: unknown provenance (SE/t from someone else's results, preprocessing + model guessed) -> SE reliability unknown -> > 1 suspect, drop. Known provenance (own model's t, or SE published with the estimates) -> true fraction near 1 for well-powered effects, estimate scatters either side -> keep > 1 (least-corrected, most reliable contrasts).
- SEs drive correction: understated SE -> inflated true variance + |rho|; validate own-study SEs (e.g. subject-level bootstrap) before trusting. limma SE = logFC / t → [[limma_toptable_reading]].
- Quirks: errors unless `DESeq2` loaded; `svd` crashes in forked `mclapply` workers if BLAS multithreaded -> 1 BLAS thread/worker (`OMP_NUM_THREADS`/`OPENBLAS_NUM_THREADS`/`MKL_NUM_THREADS=1`); macOS (Accelerate) additionally needs `VECLIB_MAXIMUM_THREADS=1` -> forked workers then run fine locally. Slow (minutes per call on old CPUs) -> permutations need HPC ([[strategy_slurm_chunked_array]]).
- Runtime scales with features / fitted mixture components, not just call count: signatures with more features / heavier tails fit more mixture components (e.g. ~250-350-feature signatures vs smaller ones) -> per-call cost can differ by an order of magnitude between contrast types in one batch. Time one full permutation block per contrast type before sizing cores/wall time; never extrapolate from a cheap contrast type. HPC footprint: size by measured core-hours, cap concurrent cores/memory (throttle, fewer workers + resubmits) rather than one worker per block.
- Many contrasts -> point-estimate screen first (cheap array, one call each), permute only selected subset; report selection rule, FDR acknowledges full screened set.
- Caveat: TRADE treats features independent; row-shuffle null does not preserve feature correlation -> may be anti-conservative vs label-permutation null ([[rho_across_correlated_features_needs_permutation]]), which needs individual data. Derived features (ratios/%, functions of measures already in set) worsen both -> prefer non-redundant feature set (ukbnmr-computed rows → [[ukb_nightingale_panel_diff]]); small panels (e.g. Nightingale 249) magnify this. TIs compared side by side must share identical feature set. Same-publication contrasts = one family.

**Why:** Sampling error in both studies biases naive rho toward 0; TRADE removes it.
<!-- improve: add your own language or context here -->
**How to apply:** Cross-study effect comparison -> TRADE bivariate + low signal-fraction filter (> 1 cut only when SE provenance unknown) + permutation p + BH. Slope = rho × sd1/sd2 only when both on same scale (e.g. log2FC); cross-study magnitude caveats → [[stat_sdnorm_cross_study_denominators]].
<!-- improve: your shorthand or trigger condition -->
