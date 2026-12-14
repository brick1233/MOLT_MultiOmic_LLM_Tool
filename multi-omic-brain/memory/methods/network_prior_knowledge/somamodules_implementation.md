---
name: somamodules_implementation
description: SomaModules in R — OSF osf.io/wemcs .gmt builds (MSigDB v2024.1/v2025.1, MitoCarta3.0; hyphen vs _u SeqIds), SeqId conversion via SomaDataIO, rank = sign×−log10 p from limma or lmer LRT, GSEA preranked classic (fgsea gseaParam = 0), size limits, parent/child choice, failure modes
metadata:
  type: general-fact
---

Packages verified installed: fgsea 1.36.2, limma 3.66.0, SomaDataIO 6.6.1, clusterProfiler 4.18.4, lme4 2.1.0. Paper used R 4.4.0, fgsea 1.30.0 (gmt import), limma 3.56.1, lme4 1.1.35.5, and the GSEA command line `gsea-cli.sh` 4.3.3 (p.6-7).
Steps:
1. Get sets from OSF osf.io/wemcs (DOI 10.17605/OSF.IO/WEMCS), folder DATA/ (OSF API listing verified 2026-12-13):
   - `SomaModules_MSigDB.v2024.1.Hs.seqid_11K_v1` = paper build.
   - `SomaModules_MSigDB.v2025.1.Hs.seqid_11K_v1` = newer, posted after the paper.
   - `SomaModules_MitoCarta.3.0.seqid_11K_v1`.
   - `pathways_<source>.seqid_11K` = SeqId translations of the original sets only.
   - Per collection: `<ID>.gmt` (hyphen SeqIds), `<ID>_u.gmt` (same sets, underscore SeqIds), `<ID>_dict.txt` (columns Pathway, MSigDb, ID, Size; e.g. `BC.9.1_AKT  BIOCARTA_AKT_PATHWAY  BC.9.1  15`) (verified on BC files). IDs per Table 1 (p.4): H, POS, CGP, BC, K (KEGG MEDICUS), KL (KEGG legacy), PID, R, WP, MIR, MIRL, TFT, TFTL, 3CA, CGN, CM, GOBP, GOCC, GOMF, HPO, ONC, IMM, VAX, CT. Table 1 sizes count parents + children (BC.gmt = 281 sets = Table 1).
   - GSEA desktop rejects hyphens in IDs → paper ships the underscore build (p.5).
   - **Modifiable:** build/MSigDB version (log it), collections.
2. Load in R: `pw <- fgsea::gmtPathways("<ID>.gmt")` → named list of SeqId vectors (the description column = MSigDB name is dropped; map back via `_dict.txt`). Or `clusterProfiler::read.gmt()` → term/gene data.frame for `GSEA(TERM2GENE = )`. Hyphenated SeqIds load and match fine in R (toy run), so use the hyphen `.gmt`.
3. Feature IDs = SeqId (`10346-5`): SOMAmer-unique. Gene symbols are not: 11K v5.0 = 10,776 human SOMAmers → 9,608 unique Entrez symbols, 10,923 SeqId-symbol pairs. Some genes have 2+ SOMAmers (STAT3: `10346-5`, `10354-57`), some SOMAmers map to 2+ genes (p.2-3). SomaDataIO feature names `seq.10346.5` → `SomaDataIO::getSeqId(x)` → `10346-5`; reverse `seqid2apt()` (verified).
4. Per-SOMAmer rank metric (eq. 3, p.6): `r = sign × -log10(p)`.
   - Case-control: `lmFit` → `eBayes` → `topTable`, condition + sex + age + race, sign = sign(logFC) (p.6) → [[limma_implementation]].
   - Longitudinal continuous outcome (p.6-7): per SOMAmer, `lme4::lmer(outcome ~ (1|subject) + sex + age + log10RFU, REML = FALSE)`. LRT vs null `outcome ~ (1|subject) + sex + age` via `anova()`. Protein = predictor, outcome = response. Sign presumably from the SOMAmer coefficient (inference).
   - **Modifiable:** metric (e.g. moderated t), covariates.
5. Enrichment, paper settings (p.5): GSEA Preranked, 1000 gene-set permutations, classic/unweighted statistic (p = 0). Weighted p = 1, 1.5, 2 gave similar results (p.7, p.9). A cited RNA-seq benchmark (ref 66) found unweighted comparable or better (p.5).
   - fgsea equivalent: `fgsea(pw, stats, minSize = 10, gseaParam = 0)` (runs, toy). fgsea defaults (fgseaMultilevel): `gseaParam = 1` (= weighted p = 1), `minSize = 1`, `maxSize = length(stats) - 1` (already admits sets up to 1697), `nPermSimple = 1000`, `eps = 1e-50`. Default gseaParam ≠ paper → set `gseaParam = 0` to reproduce.
   - `clusterProfiler::GSEA` defaults `exponent = 1`, `minGSSize = 10`, `maxGSSize = 500`, `by = "fgsea"`, `pvalueCutoff = 0.05` → silently drops sets >500 SOMAmers (sets go to 1697) and hides non-significant sets. Raise `maxGSSize` (≥1697), set `exponent = 0`, `pvalueCutoff = 1`.
   - **Modifiable:** gseaParam/exponent, minSize/maxSize, tool (ORA or camera also valid).
6. Parent vs child: set names = `<collection>.<pathway index>.<k>_<short name>`. `k = 0` = SeqId-translated parent, `1`, `2`, … = child modules (e.g. `BC.9.0_AKT`, `BC.9.1_AKT`; paper's `R.144.0`/`R.144.1`, p.3; format verified on OSF BC files). Parents: `pw[grepl("\\.0_", names(pw))]`; children: the complement.
   - **Modifiable:** test children only (paper's comparisons), parents only, or both. Both → heavily overlapping, correlated tests (inference).
7. Multiple testing: BH within the tested collection(s) (inference; paper reports nominal GSEA p/NES per set).
8. Correlation-aware check: children have mean within-set r ≥ 0.5 by construction (p.3). Gene-permutation GSEA and default camera (`inter.gene.cor = 0.01`) treat members as independent → optimistic p. Confirm key sets with `limma::camera(y, index, design, inter.gene.cor = NA)` ([[limma_gene_set_testing]]) (inference + toy run).
9. Rebuild (exception path: default = Candia's published modules, no rebuild unless needed, e.g. new panel/version → rule [[somascan_somamodules_gene_sets]]; other thresholds or user gene sets only on explicit user decision): OSF SCRIPTS/ has `pathway_mapping_MSigDB.R`, `pathway_mapping_MitoCarta.R`, `somamer_clean.R`, `somamodule_MSigDB.R`, `somamodule_MSigDB_convert.R`, `somamodule_MSigDB_merge.R`, `somamodule_MSigDB_stats.R`, `somamodule_MitoCarta.R`, `somamodule_MitoCarta_convert.R`, `pathway_overlap_Venn.R` (+ case-example GSEA_*/Mito_* scripts). Names from the OSF listing; contents not read, run requirements unverified.
   - Needs your own SomaScan matrix (one sample per participant, p.3) and gene-symbol → SeqId mapping with HGNC aliases (p.2).
   - **Modifiable:** min size (10) and intracluster r (0.5) (p.3-4; alternatives in Table S1, supp unread).
Failure modes:
- GSEA desktop + hyphen SeqIds → use the `_u` build and underscore the rank file IDs too (p.5).
- Ranking by gene symbol instead of SeqId → duplicated/ambiguous symbols, lost members. Rank by SeqId.
- 7K data on 11K-built sets: unmeasured members drop out (p.5) → sets may fall below minSize (inference).
- Silent size filtering by wrapper defaults (step 5).
- Mixing builds (v2024.1 vs v2025.1) across analyses.

**Source:** Candia2025-ki p.2-7, p.9; OSF API listing osf.io/wemcs DATA/ + SCRIPTS/ and BC.gmt/BC_u.gmt/BC_dict.txt contents (verified 2026-12-13); pkg docs fgsea 1.36.2, limma 3.66.0, SomaDataIO 6.6.1, clusterProfiler 4.18.4, lme4 2.1.0 (verified 2026-12-13); user ruling 2026-12-13 (via [[somascan_somamodules_gene_sets]])
