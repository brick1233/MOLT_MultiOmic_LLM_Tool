---
name: multigsea_implementation
description: multiGSEA R workflow: DE per layer → initOmicsDataStructure → rankFeatures → getMultiOmicsFeatures (dbs/layer/ID types) → multiGSEA (fgseaMultilevel) → extractPvalues → combinePvalues (stouffer default) → p.adjust BH; defaults, ID traps, code quirks
metadata:
  type: general-fact
---

Package: Bioconductor `multiGSEA` 1.24.0 (Bioc 3.24), GPL-3; imports graphite, fgsea, metap, AnnotationDbi, metaboliteIDmapping. NOT installed locally (only fgsea 1.36.2, AnnotationDbi, org.Hs.eg.db) → user runs `BiocManager::install("multiGSEA")` (also pulls graphite, metap, metaboliteIDmapping). Repo github.com/yigbt/multiGSEA.
Steps:
0. DE per layer, outside multiGSEA (e.g. limma) → per feature: ID, logFC, p-value. Paper: "pre-processing step has to be done externally".
1. Load ID-mapping pkg for organism: `library(org.Hs.eg.db)` (rat `org.Rn.eg.db`, mouse `org.Mm.eg.db`; list via `getOrganisms()`). Metabolite mapping (`metaboliteIDmapping`) is organism-independent; only needed if metabolome is used.
2. `omics_data <- initOmicsDataStructure(layer = c("transcriptome","proteome","metabolome"))` → named list of empty lists. Layer names partial-matched, case-insensitive; invalid → error.
3. Per layer: `omics_data$proteome <- rankFeatures(logFC, pvalues, base = 10)` = sign(logFC) * -log10(p), unsorted; then `names(omics_data$proteome) <- <IDs>`. Unnamed vector → no overlap with pathways. **Modifiable:** any other rank metric (e.g. moderated t) can go in directly; the paper warns metric choice strongly affects results (Zyla 2017).
4. `pathways <- getMultiOmicsFeatures(dbs = "all", layer = "all", returnTranscriptome = "SYMBOL", returnProteome = "SYMBOL", returnMetabolome = "HMDB", organism = "hsapiens", useLocal = TRUE)` (defaults shown). **Modifiable:** `dbs` (any of `graphite::pathwayDatabases()` for the organism, e.g. `c("kegg","reactome")`); return ID types must equal the IDs used as names in step 3. Gene IDs allowed: SYMBOL, ENTREZID, UNIPROT, ENSEMBL, REFSEQ. Metabolite IDs allowed: HMDB, ChEBI, KEGG, CAS, DTXCID, DTXSID, SID, CID, Drugbank. Output = list per layer of flat pathway lists named "(KEGG) ...", "(REACTOME) ...". `useLocal = TRUE` reuses a cached mapping; `FALSE` recomputes (minutes for large DBs, e.g. PathBank).
5. `enrichment_scores <- multiGSEA(pathways, omics_data, eps = 0)` → `fgsea::fgseaMultilevel(pathways[[omics]], ranks[[omics]], eps = eps)` per layer. Only `eps` is passed through, so fgseaMultilevel defaults apply: minSize = 1, maxSize = length(stats)-1, nPermSimple = 1000, scoreType "std" (fgsea 1.36.2). Gene-set size filters CANNOT be set via the wrapper; to filter, prune `pathways` lists beforehand or call fgsea directly. Layer names of `pathways` and `omics_data` must match (no check).
6. `df <- extractPvalues(enrichmentScores = enrichment_scores, pathwayNames = names(pathways[[1]]))` → one row per pathway, columns `<layer>_pval`, `<layer>_padj`; pathway missing in a layer → NA. Pathways absent from the first layer are dropped.
7. `df$combined_pval <- combinePvalues(df, method = "stouffer", col_pattern = "pval", weights = NULL)`. **Modifiable:** method "stouffer" | "fisher" | "edgington" (→ metap `sumz` / `sumlog` / `sump`); choice → [[multigsea_framework]]. Combine raw p (`col_pattern = "pval"`); vignette: combining padj violates method assumptions (padj only reproduces old results).
8. `df$combined_padj <- p.adjust(df$combined_pval, method = "BH")`. The package has no built-in adjustment; whether to adjust is the user's choice (paper: lowering type I error raises type II error).
Quirks / failure modes (pkg source):
- Stouffer branch keeps only p strictly in (0,1); 1 non-NA value → returned as is (single-layer pathways keep their own p). <2 values → no combination.
- `weights` used only for Stouffer and silently ignored for fisher/edgington. Length not checked; must equal the number of non-NA layers per row, so unsafe when NAs are present.
- HMDB IDs: old 5-digit IDs must be converted to the 7-digit format (vignette: `gsub("HMDB","HMDB00", ids)`).
- Graphite DB set has changed since the paper: Biocarta, NCI, HumanCyc dropped; WikiPathways, PathBank present (current graphite). Check `graphite::pathwayDatabases()`.
- Custom gene sets (e.g. msigdbr Hallmark): `pathways <- list(transcriptome = <named list of ID vectors>)`; across layers, set names must be identical and in the same order.
- SomaScan proteome layer: graphite DBs return gene IDs, not SeqIds. Use SomaModules instead: `pathways$proteome <- fgsea::gmtPathways("<ID>.gmt")` (hyphen build) with the rank vector named by SeqId (`10346-5`). The set names will not match other layers' sets, so cross-layer combination does not apply: run that layer alone or call fgsea directly (inference, not in paper). Files and steps → [[somamodules_implementation]].
**Source:** Canzler2020-vj p.3, p.5, p.7–10; pkg docs multiGSEA 1.24.0 (Bioc vignette + source github.com/yigbt/multiGSEA devel R/enrichment_functions.R, R/feature_processing.R) and fgsea 1.36.2 formals (verified 2026-12-11); Candia2025-ki p.5; pkg docs fgsea 1.36.2 (installed; gmtPathways toy run with hyphenated SeqIds, verified 2026-12-13)
