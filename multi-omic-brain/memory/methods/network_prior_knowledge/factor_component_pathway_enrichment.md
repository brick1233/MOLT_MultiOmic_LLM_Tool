---
name: factor_component_pathway_enrichment
description: Pathway enrichment of MOFA factors / DIABLO components — top-|weight| or selected features, GSEApy or multiGSEA, KEGG + Reactome, BH FDR <0.05, ID matching; MOFA2 run_enrichment native alternative; fixes when no hits (bigger lists, more DBs, FDR 0.1 exploratory, orthologs)
metadata:
  type: stat-fact
---

Recipe (Anagho-Mattanovich2026-ju steps 10 MOFA, 16 DIABLO):
1. Feature list: MOFA → top features per factor by |weight| ([[mofa_implementation]]); DIABLO → selected features per component and layer ([[diablo_implementation]]).
2. Tool: GSEApy (Python) or multiGSEA (R; combines transcript/protein/metabolite layers). multiGSEA vs plain fgsea (user ruling: fgsea default unless metabolomics layer) → [[multigsea_use_case]].
3. Databases: KEGG and Reactome.
4. Multiple testing: Benjamini-Hochberg FDR < 0.05.
5. Plot per factor/component: bar or dot plots.
- IDs must match DB ID type (SYMBOL/ENTREZID/ENSEMBL/UNIPROT genes/proteins; KEGG/HMDB/ChEBI etc. metabolites); only identified metabolites enter. Mismatch → silent failure; symbols work for most DBs, some need Entrez/Ensembl.
- Weighted lists allow prerank GSEA (signed weights) vs ORA on top-N; protocol specifies neither, nor background — for ORA use measured features as background (not stated in source).
- Enrich only MOFA factors w/ coherent (bimodal) weight distributions (check → [[mofa_implementation]]).

No hits (protocol Problem 3; causes = diffuse signal or mismatched DBs):
1. Expand list: top 500 or 1000 features per factor instead of top 1% by weight; enrichment needs overlap w/ gene sets.
2. More DBs: GO Biological Process, WikiPathways. KEGG good for metabolism, poor for signaling. Metabolomics: KEGG metabolic pathways + HMDB metabolite classes complementary.
3. Relax FDR 0.05 → 0.1 for exploratory only (small n puts true hits near threshold); label exploratory.
4. Non-human: organism-specific resources or ortholog mapping (human DBs most complete).
- Caveat: few hits in poorly annotated systems may reflect annotation gaps, not absent biology.

MOFA2-native alternative (R, no external tool, uses all weights, no top-N cut):
- Method (Argelaguet2018-to / Argelaguet2020-gn): per gene set, parametric t-test of mean weight of set members vs non-members (competitive null, PCGSE-like, Frost 2015); BH per factor; papers used Reactome at FDR 1%.
- Call (MOFA2 1.20.2 installed; formals + body verified 2026-12-11, identical to 1.24.0 GitHub source):
```r
run_enrichment(object, view, feature.sets, factors = "all",
  set.statistic = c("mean.diff", "rank.sum"),
  statistical.test = c("parametric", "cor.adj.parametric", "permutation"),
  sign = c("all", "positive", "negative"),
  min.size = 10, nperm = 1000, p.adj.method = "BH", alpha = 0.1, verbose = TRUE)
```
- One view per call. `feature.sets` = binary membership matrix, rows = sets, columns = features (names must match view features). Uses scaled weights (`get_weights(scale = TRUE)` internally). BH applied separately per factor. `nperm` used only for `"permutation"`. The roxygen docs do not describe `"cor.adj.parametric"`.
- `sign = "positive"`/`"negative"`: zeroes opposite-sign weights (negative → absolute values) → run both so up- and down-weighted sets are not mixed.
- **Modifiable:** `sign`, `alpha` (package 0.1 = FDR for the significant-pathway lists vs paper 0.01), `set.statistic`, `statistical.test`, `min.size`.

Other alternatives:
- multiGSEA = prerank GSEA only (fgsea per layer), no ORA mode: input = full named rank vector per layer, not a top-N list (paper's DE rank metric + steps → [[multigsea_implementation]]). Feeding signed factor/component weights as the rank vector = adaptation, not tested in paper.
- Footprint (TF/kinase) and ligand-receptor ULM scoring of weights — closer to activity than pathway-member weights → [[factor_weight_footprint_analysis]]; membership-free activity inference → [[footprint_activity_inference]]; network-level hypotheses per factor → [[moon_use_case]].
- Feature-level (per-omic DE) alternative: limma gene set tests on the fitted design (camera, roast/mroast, romer, goana) → [[limma_gene_set_testing]].
- SomaScan view: gene sets = SomaModules keyed by SeqId ([[somascan_somamodules_gene_sets]]; files, SeqId conversion → [[somamodules_implementation]]). For `run_enrichment`, build the binary `feature.sets` matrix (sets × view features) from the .gmt list. View feature names must be SeqIds. Modules are intracorrelated (mean r ≥ 0.5, Candia2025-ki p.3; construction → [[somamodules_framework]]), so the plain `"parametric"` test assumes independence and gives optimistic p. Prefer `statistical.test = "cor.adj.parametric"`, which passes `cor.adjustment = TRUE` to the internal PCGSE t/WMW test (inference, not in paper). **Modifiable:** statistical.test.

**Source:** Anagho-Mattanovich2026-ju p.5, p.7–11; Argelaguet2018-to p.4, p.9-10; Argelaguet2020-gn p.14; pkg MOFA2 1.20.2 installed formals + body, GitHub 1.24.0 R/enrichment.R (verified 2026-12-11); Canzler2020-vj p.3, p.5, p.9; pkg source github.com/yigbt/multiGSEA devel R/enrichment_functions.R (verified 2026-12-11); Dugourd2024-ik p.3-4, 18; Ritchie2015-qv p.9-10; Candia2025-ki p.3, p.5; pkg docs SomaDataIO 6.6.1 (installed; getSeqId/seqid2apt run, verified 2026-12-13); pkg MOFA2 1.20.2 installed namespace `.pcgse` (verified 2026-12-13); user ruling 2026-12-13 (via [[multigsea_use_case]])
