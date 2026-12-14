---
name: decoupler_implementation
description: decoupleR in R — install, resource retrieval (get_collectri/get_dorothea/get_progeny/get_ksn_omnipath), run_ulm/run_mlm/run_wsum/run_viper/decouple + consensus, exact signatures/defaults, output format, failure modes
metadata:
  type: general-fact
---

Package: Bioconductor `decoupleR`. Source checked: 2.19.1 (GitHub devel). NOT installed in tool R library (4.5); also missing: OmnipathR, viper, GSVA, AUCell; fgsea 1.36.2 installed. Install by user via `!`: `BiocManager::install(c("decoupleR","OmnipathR"))`. Imports are light (dplyr, tidyr, purrr, Matrix, BiocParallel, broom...). Per-method backends are only Suggests (viper, fgsea, GSVA, AUCell, glmnet, OmnipathR, ranger, rpart) → install the backend before calling `run_viper`/`run_gsva`/etc.
Steps:
1. Input `mat`: numeric matrix, target features in rows, samples or contrasts in columns. `rownames(mat)` must intersect `network$target`; ID type must match the resource (gene symbols for OmniPath human resources: inference, check). **Modifiable:** per-sample normalized values (e.g. VSN/log-CPM) → per-sample activities; or one column per contrast of limma t / logFC (p.1-2).
2. Network (needs OmniPath web access; the sandbox has no network → fetch once outside the sandbox, `saveRDS`, load locally):
   - `get_collectri(organism = 'human', split_complexes = FALSE, ...)` → cols `source`, `target`, `mor` (signed TF regulons, expansion of DoRothEA).
   - `get_dorothea(organism = 'human', levels = c('A','B','C'), weight_dict = list('A'=1,'B'=2,'C'=3,'D'=4))` → `source`, `confidence`, `target`, `mor`. **Modifiable:** `levels` (confidence).
   - `get_progeny(organism = 'human', top = 500)` → `source`, `target`, `weight`, `p_value`; pass `.mor = weight` when running. **Modifiable:** `top` (genes per pathway).
   - `get_ksn_omnipath(...)` → kinase–substrate `source`, `target`, `mor` (phosphorylation/dephosphorylation only). Phosphosite target ID format unverified → match the phospho rownames to it.
   - Others: `show_resources()`, `get_resource(name, organism = 'human', ...)`.
3. Single method (top performers, p.2):
   - `run_ulm(mat, network, .source = source, .target = target, .mor = mor, .likelihood = likelihood, sparse = FALSE, center = FALSE, na.rm = FALSE, minsize = 5L)`.
   - `run_mlm(...)`: same args, `minsize = 5`.
   - `.likelihood` deprecated (always 1). **Modifiable:** `minsize` (min targets per source present in mat), `center` (row-centre mat by rowMeans first).
   - `run_viper(...)` wrapper defaults: `pleiotropy = TRUE`, `eset.filter = FALSE`, `minsize = 5` (needs `viper` backend).
4. Ensemble: `decouple(mat, network, .source = source, .target = target, statistics = NULL, args = list(NULL), consensus_score = TRUE, consensus_stats = NULL, include_time = FALSE, show_toy_call = FALSE, minsize = 5)`.
   - `statistics = NULL` → runs mlm, ulm, wsum; consensus over mlm, ulm, norm_wsum.
   - **Modifiable:** `statistics` (e.g. add 'viper'), `consensus_stats`.
   - `args` = list of argument-lists, same length as `statistics` (or length 1); exact naming convention unverified.
   - Standalone: `run_consensus(df, include_time = FALSE, seed = NULL)` (`seed` deprecated).
5. `run_wsum(..., times = 100, seed = 42, sparse = TRUE, randomize_type = 'rows', minsize = 5)` returns 3 statistics: wsum, norm_wsum, corr_wsum. Empirical p is clamped by `times` → p resolution is coarse at 100. **Modifiable:** raise `times` before FDR.
6. Output: long tibble `statistic`, `source`, `condition`, `score`, `p_value` (+ `run_id` from decouple). Wide matrix: `tidyr::pivot_wider(id_cols = source, names_from = condition, values_from = score)`. p_values are per source × condition and unadjusted → apply BH yourself (inference).
Failure modes:
- `run_mlm` stops when sources are collinear after intersecting with mat: "Cannot fit a linear model with colinear covariables, please remove them." → run `decoupleR::check_corr`, drop or merge correlated sources.
- Sources with < `minsize` measured targets are dropped silently → small proteomics/phospho panels lose many regulators.
- Non-finite consensus inputs are dropped with a warning.
- NA in mat: `na.rm` affects only centring; NA handling elsewhere unverified → impute or filter first.
Code for the paper's benchmark: github.com/saezlab/decoupleR_manuscript; data zenodo.org/record/5645208.

**Source:** Badia-I-Mompel2022-mf p.1-2; pkg source decoupleR 2.19.1 GitHub devel (DESCRIPTION, R/statistic-ulm.R, statistic-mlm.R, statistic-wsum.R, statistic-viper.R, decoupleR-decouple.R, decoupleR-consensus.R, utils-omnipath.R, utils-decoupler-formats.R) (verified 2026-12-11; not installed locally)
