---
name: limma_gene_set_testing
description: limma gene set tests on a fitted design — goana ORA (length-bias), geneSetTest/wilcoxGST (optimistic), camera competitive w/ inter-gene correlation, roast/mroast/fry self-contained rotation w/ directional weights, romer rotation-GSEA; ids2indices, alias2SymbolTable, barcodeplot
metadata:
  type: general-fact
---

All operate within the linear model/contrast, so covariates, blocking and weights carry through (p.4, p.9-10).
- `goana(de, coef = ncol(de), geneid = rownames(de), FDR = 0.05, trend = FALSE)` (MArrayLM method; `de` = fitted eBayes object): GO ORA on DE list auto-extracted from fit; can adjust for gene length/abundance bias (RNA-seq). Needs a significance cut-off (p.10; defaults pkg docs).
- `geneSetTest(index, statistics, alternative = "mixed", ranks.only = TRUE, nsim = 9999)` / `wilcoxGST`: rank-based, no cut-off; assume inter-gene independence → OPTIMISTIC P (p.10).
- `camera(y, index, design, contrast = ncol(design), inter.gene.cor = 0.01, ...)`: competitive; variance inflation factor from inter-gene correlation → honest P, lower power (p.10). `cameraPR(statistic, index, inter.gene.cor = 0.01)` takes precomputed stats (pkg docs, not in paper).
- `roast` / `mroast(y, index, design, contrast, gene.weights = NULL, nrot = 1999, adjust.method = "BH")`: self-contained (is any worthwhile subset DE?). Rotation = smoothed permutation in residual space, other coefficients held fixed; good power in small complex designs. ONLY test using directional/magnitude `gene.weights` (signed prior signatures, cross-study similarity) (p.10). `fry` = fast approximation for many sets (pkg docs, not in paper).
- `romer(y, index, design, contrast, nrot = 9999)`: GSEA-style competitive ranking, significance by rotation not permutation (p.10).
- Pick (inference from p.10): ranked panel of many pathways → camera; directional prior signature / few sets → roast/mroast; GSEA-like → romer; avoid geneSetTest P-values for inference.
- IDs: `ids2indices(gene.sets, identifiers, remove.empty = TRUE)` builds the index (paper writes "id2indices", wrong name); `alias2Symbol`/`alias2SymbolTable` update aliases (p.10; pkg docs). WEHI MSigDB R collections (http://bioinf.wehi.edu.au/software/MSigDB) cited (p.10; URL currency unverified).
- Display: `barcodeplot(statistics, index, index2, gene.weights)` shows ranked stats with set members, up/down sets and weights (p.9-10).
- Proteomics/metabolomics (inference): usable when features map to set IDs; metabolite sets need matching IDs ([[factor_component_pathway_enrichment]]).
- Intra-correlated sets (e.g. SomaModules, mean within-set r ≥ 0.5 by construction, Candia2025-ki p.3; [[somamodules_framework]]): `camera(y, index, design, inter.gene.cor = NA)` estimates the correlation per set (output adds a `Correlation` column). The default 0.01 understates it, which gives smaller, optimistic p (seen in a toy run). `cameraPR` cannot estimate it: `inter.gene.cor = NA` → error "NA inter.gene.cor not allowed" → pass a plausible value (e.g. 0.5). **Modifiable:** inter.gene.cor value for cameraPR (inference, not in paper).

**Source:** Ritchie2015-qv p.4, p.9-10; pkg docs limma 3.66.0 (verified 2026-12-11; installed formals + toy run verified 2026-12-13); motivation Candia2025-ki p.3
