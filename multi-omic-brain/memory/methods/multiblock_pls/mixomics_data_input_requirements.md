---
name: mixomics_data_input_requirements
description: mixOmics package-wide input rules — data types, samples×features, matched samples (N) vs shared variables (P), Y types, centering/scaling defaults per function (PLS family scale=TRUE, pca scale=FALSE, rcc none), <10K pre-filter, install, citation, architecture
metadata:
  type: general-fact
---

- mixOmics = R/Bioconductor package for single- and multi-omics exploration, integration, feature selection, prediction on test data; in development since 2009 (Lê Cao lab).
- Input: any omics (transcriptomics, metabolomics, proteomics, microbiome/metagenomics…) and non-omics (spectral imaging, clinical). Matrices samples rows × features columns ([[mofa_diablo_matrix_orientation]]).
- Supervised DA methods: outcome `Y` = categorical vector/factor; PLS regression: `Y` continuous matrix/vector.
- N-integration: samples matched across blocks (same samples, different variables). P-integration (MINT): same variables across studies + study membership ([[mint_use_case]]).
- Centering/scaling defaults (verified installed 6.34.0): PLS family (`pls`, `spls`, `plsda`, `splsda`, `block.*`, `mint.*`) `scale = TRUE` (centre + unit variance). `pca()` `center = TRUE, scale = FALSE`; `spca()` `center = TRUE, scale = TRUE`. `rcc()` has no scale argument.
- Normalization/log-transform expectations and minimum n NOT stated on selection page; data expected pre-normalized per platform (Singh2019-wx for DIABLO: each block normalized for its platform, no distributional assumption).
- Data types beyond omics: must be continuous. Counts OK after library-size correction + log. Continuous clinical variables OK. Bi-allelic SNPs coded as minor-allele count (0/1/2) = implicit additive model; SNPs as categorical (dummy-coded) NOT supported in sparse models.
- Pre-filter to <10K predictors per block before tuning. Purpose = cut tuning compute, not accuracy. RNA-seq → rank by Median Absolute Deviation; microbiome → drop consistently low counts; any block → remove near-zero-variance predictors. **Modifiable:** cutoff (10K), filter statistic. Calls: `nearZeroVar(x, freqCut = 95/5, uniqueCut = 10)`; tune/fit functions take `near.zero.var = FALSE` (default).
- Microbiome: dedicated mixMC preprocessing (mixomics.org/mixmc/mixmc-preprocessing/; not fetched).
- Architecture: Rohart2017-eg says 18 projection methods (v6.0.0) but lists 12 `(mint).(block).(s)pls(da)` + 5 others = 17 (inconsistent in source). The 12 wrap one hidden generic function extending sGCCA (Tenenhaus 2014) → same S3 calls for every method (`predict`, `perf`, `auroc`, `plotIndiv`, `plotVar`, `plotLoadings`, `plotArrow`, `cim`, `network`, `circosPlot`). Other 5: PCA, sPCA, IPCA, rCCA, rGCCA. `wrapper.rgcca` / `wrapper.sgcca` come from the RGCCA pkg with modified arguments. mixOmics `block.pls` / `block.plsda` + sparse variants ≠ classic multiblock PLS (Wangen & Kowalski 1989; Westerhuis & Smilde 2001).
- Install: `BiocManager::install("mixOmics")` (installed locally: 6.34.0); dev version GitHub mixOmicsTeam/mixOmics. Cite: Rohart et al. 2017 PLoS Comput Biol; `citation("mixOmics")`.

**Source:** mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10); Singh2019-wx p.3; Rohart2017-eg p.4, p.5, p.15-16; pkg source github.com/mixOmicsTeam/mixOmics R/pca.R, R/pls.R, R/spca.R (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
