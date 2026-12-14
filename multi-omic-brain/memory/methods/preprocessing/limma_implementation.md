---
name: limma_implementation
description: limma R pipeline — plotMDS → normalize/voom → design → arrayWeights/voomWithQualityWeights → duplicateCorrelation → lmFit → contrasts.fit → eBayes(trend, robust) → plotSA → topTable/decideTests/treat; verified defaults limma 3.66.0, failure modes
metadata:
  type: general-fact
---

Package: limma 3.66.0 (Bioconductor), edgeR 4.8.2 for RNA-seq normalization (installed; verified 2026-12-11). Orientation features × samples (transpose of mixOmics) → [[mofa_diablo_matrix_orientation]].

Ordered steps:
1. Input: numeric matrix / EList / ExpressionSet of log-scale values (proteomics/metabolomics log2 intensities, normalized arrays) (p.6). RNA-seq: RAW counts matrix or edgeR DGEList — not RPKM/CPM, else voom cannot estimate mean-variance trend (p.5). Counts from featureCounts/Rsubread, HTSeq, RSEM (p.5). voom: counts non-negative, no NAs; filter low-count rows first (`edgeR::filterByExpr`) (pkg docs).
2. Explore: `plotMDS(x, top = 500, gene.selection = "pairwise")`; distance = leading log2FC (RMS logFC of top features separating each pair) → spot batch/unexpected structure → add to design (p.7; Fig.3C: 30 biologically identical arrays showed strong batch, p.5). **Modifiable:** `top`. `plotRLDF` = supervised (regularized LDA) view of known groups (p.7).
3. Normalize: arrays/single-channel matrix `normalizeBetweenArrays(x, method = NULL)` → NULL resolves to "quantile" for matrix; choices "none","scale","quantile","cyclicloess" (pkg docs). `method = "vsn"` errors in 3.66 → `normalizeVSN`. **Modifiable:** method. Weighted loess (upweight controls/housekeeping) for assays with high DE proportion, incl. protein arrays, MS proteomics (p.7). RNA-seq: TMM factors via edgeR (`normLibSizes`/`calcNormFactors`) then voom with `normalize.method = "none"`, or `voom(normalize.method=)` (p.5, p.7; pkg docs).
4. Design: `design <- model.matrix(~ 0 + group + batch + covariates)`; batch/nuisance in design, not pre-removed (p.7).
5. Weights (optional): sample weights `arrayWeights(x, design, prior.n = 10, method = "auto")` (p.7-8); RNA-seq `voom(counts, design = NULL, lib.size = NULL, normalize.method = "none", block = NULL, correlation = NULL, weights = NULL, span = 0.5, adaptive.span = TRUE, plot = FALSE)` — `adaptive.span = TRUE` (default) picks span from number of genes; `span` used only if `adaptive.span = FALSE` (pkg docs). `design = NULL` + matrix input → all samples treated as replicates → always pass design. `voomWithQualityWeights(...)` = observation + sample weights (p.8). Non-count log data with intensity-dependent variance: `vooma(y, design)` or `voomaLmFit` (pkg docs; vooma named p.4). `plot = TRUE` gives voom mean-variance plot (p.5 Fig.3A).
6. Correlated samples: `dc <- duplicateCorrelation(x, design, block = subject)` (trim = 0.15 default) → pass `block = subject, correlation = dc$consensus.correlation` to `lmFit` (and `voom`, which has block/correlation args) (p.8; args pkg docs).
7. Fit: `fit <- lmFit(x, design, weights = NULL, method = "ls")`; **Modifiable:** `method = "robust"` (p.7).
8. Contrasts: `cm <- makeContrasts(B - A, levels = design)`; `fit2 <- contrasts.fit(fit, cm)` (p.7).
9. Moderate: `efit <- eBayes(fit2, proportion = 0.01, trend = FALSE, robust = FALSE)`. **Modifiable:** `trend = TRUE` when plotSA shows mean-variance trend (non-voom data); `robust = TRUE` for hypervariable/outlier features (p.3, p.8).
10. Diagnose: `plotSA(efit)` residual SD vs average log-expression (p.7).
11. Results: `topTable(efit, coef = , number = 10, adjust.method = "BH", sort.by = "B")` — default returns only 10 rows → set `number = Inf`; multiple/NULL coef → moderated F (`coef = NULL` drops only intercept → F also tests covariates; name group coefs → [[supervised_integration_method_selection_guideline]]). `decideTests(efit, method = "separate", adjust.method = "BH", p.value = 0.05, lfc = 0)`; method "global"/"nestedF" for joint control across contrasts (p.8; defaults pkg docs). **Modifiable:** p.value, adjust.method.
12. Fold-change threshold: `tfit <- treat(fit2, fc = 1.2, trend = FALSE, robust = FALSE)` (fc linear scale; or `lfc =`) → `topTreat(tfit, coef = 1)` (p.8). **Modifiable:** fc.
13. Extras: `propTrueNull(p, method = "lfdr", nbins = 20)` (p.9); `genas(efit, coef = c(1, 2), subset = "all")` logFC biological correlation of 2 contrasts (p.9); `volcanoplot`, `plotMD`, `vennDiagram` displays (p.8-9). Plot-only batch removal → `removeBatchEffect` ([[batch_and_confounder_adjustment]]). Gene set tests on the fit → [[limma_gene_set_testing]].

Failure modes:
- voom on RPKM/CPM/TPM → wrong trend; RPKM only after voom by subtracting log gene length (p.5-6).
- `topTable` default `number = 10` silently truncates.
- EB priors from significance-selected subset distort moderation → [[limma_fit_full_panel_never_sig_subset]].
- Complementary stats atoms (not duplicated here): `topTable(sort.by = "none")` before positional bind with rowData, SE = logFC / t, logFC = fitted coefficient per-unit of predictor, significance overview via `summary(decideTests(efit))` → [[limma_toptable_reading]]; sva surrogate variables into design + derived-feature-free basis for arrayWeights/duplicateCorrelation/sva → [[sva_limma_workflow]].
- `eBayes`/`treat(legacy = NULL)`: new hyperparameter estimation (introduced limma 3.61.8) used when residual df unequal (e.g. NAs in proteomics/metabolomics matrix), original method otherwise; `legacy = FALSE` forced if `span` non-NULL → results can differ from older limma releases; set `legacy` explicitly for reproducibility (pkg docs).
- Inference (p, `adj.P.Val`, `decideTests`, EB priors/trend, downstream GSEA ranks) is based on unscaled log values. Per-feature scaled (z-scored) input usable only when unscaled unavailable, with caveats: `logFC` = SD units, not log2FC → no log2 magnitude claims, `treat(fc=/lfc=)` thresholds and cross-study magnitudes don't apply; total var 1 per feature erases the between-feature variance heterogeneity the EB prior models → shrinkage and p/FDR differ from the unscaled fit (derivation, not empirically tested); `AveExpr` ≈ 0 → `trend = TRUE` inert; `robust = TRUE` sees only residual-fraction outliers; GSEA ranks inherit these, a `logFC`-only rank weighs low-raw-variance features equally (prefer p/t ranks), NES not comparable to log2FC-ranked GSEA. Scaled vs unscaled roles → [[scale_assay_before_modeling]].
- Docs: per-function help, subject help pages, `limmaUsersGuide()` (>120 pp, 10 case studies) (p.11).

**Source:** Ritchie2015-qv p.3-11; pkg docs limma 3.66.0, edgeR 4.8.2 (verified 2026-12-11); unscaled-inference caveat: user ruling 2026-12-13 + internal project observation (z-scored input)
