---
name: factor_weight_footprint_analysis
description: Footprint (TF/kinase) and ligand-receptor scoring of MOFA factor weights with decoupleR run_ulm, clinical annotation of factors via ULM on Z, RNA-protein weight sanity check, per-sample reconstruction Z×W; gene-count vs TF-coverage choice
metadata:
  type: stat-fact
---

Why: pathway/LR scoring of weights reflects expression, not activity; footprints (targets of a TF/kinase) are closer to activity (p.3-4). LR score = prioritisation; LR co-expression ≠ biochemical activation (p.3).

Steps (R; package refs → [[moon_implementation]], decoupleR calls/defaults → [[decoupler_implementation]]):
1. Gene filter with TF coverage in mind: keep top-N most variable genes; choose N by counting TFs with ≥ 10 CollecTRI targets left as N drops. NCI60 (8354 expressed genes): N = 6000 → >100 TFs, mean >90 targets/TF; N = 3000 → >55 TFs (p.12, 21-22). **Modifiable:** N, min targets.
2. Fit MOFA → weights W per view ([[mofa_implementation]]): `weights <- MOFA2::get_weights(model, views = "all", factors = "all")`; strip view suffix from feature names (`gsub("_RNA", "", ...)`).
3. Resources: `collectri_regulon <- decoupleR::get_collectri()`; LR: `liana::decomplexify(liana::select_resource("Consensus")[[1]])` → `cosmosR::format_LR_ressource()` (paper: liana 0.1.5, decoupleR 2.5.2; liana installed from GitHub `remotes::install_github('saezlab/liana')`).
4. TF scores per factor: `decoupleR::run_ulm(mat = as.matrix(W_rna), network = collectri_regulon, minsize = 10)` → `cosmosR::wide_ulm_res()`. LR: `run_ulm(mat = as.matrix(W_rna), network = ligrec_geneset, .source = set, .target = gene, minsize = 2)`. ULM t = regression of weights on target membership × mor vs background of all other weights. Kinases analogously from phospho weights (p.5). **Modifiable:** minsize (tutorial 10 TF / 2 LR; pkg default 5).
5. Read: TF score = TF driving the transcriptional programme captured by the factor. Factor most consistent with PK (strongest TF/LR scores, variance in all views) → candidate for network step ([[moon_use_case]]) (p.13-14).
6. Clinical annotation of factors: discretise continuous metadata (e.g. age > 50 vs ≤ 50), binarise categories, build sample–category edge table, ULM of Z (factor scores) on category membership; keep |t| > 2 (p.13, 23). **Modifiable:** |t| threshold.
7. Cross-omic sanity: Pearson corr of RNA vs protein weights per factor; ~0.3-0.4 on factors genuinely capturing RNA→protein, ~0 elsewhere. Compare to bulk RNA-protein baseline (NCI60: 0.41 ± 0.04 per sample across genes; 0.29 ± 0.24 per gene across samples) (p.13).
8. Sample level: per-sample reconstruction X̂[s,·,k] = Z[s,k] × W[·,k] (features × factors) → footprint on it, scale ULM t by Z. Or reconstruct one factor across all samples (W_k Z_kᵀ) → per-sample TF/LR/MOON scores show which samples a factor's hypotheses apply to (p.16-17, 35-36).

Caveat: scores are only as good as regulon coverage of retained features. Factors with large weights but a tiny variance share in one view only → low priority (p.13).

**Source:** Dugourd2024-ik p.3-5, 12-17, 21-23, 35-36; cosmosR vignettes/MOFA_to_COSMOS.md (verified 2026-12-11)
