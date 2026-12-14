---
name: moon_implementation
description: cosmosR MOON R pipeline on MOFA weights — input thresholds, PKN cleanup/filter/controllable-observable pruning, compress_same_children, moon() + filter_incohrent_TF_target loop, decompress, reduce_solution_network, TF→ligand run, merge, pathway control; verified signatures, decision points, failure modes
metadata:
  type: stat-fact
---

Install: cosmosR, decoupleR, MOFA2 (Bioc); liana from GitHub only. Package facts → [[cosmosr_package_current]]. Footprint inputs → [[factor_weight_footprint_analysis]]. Algorithm → [[moon_framework]].

Verified signatures (pkgdown reference, 2026-12-11):
- `moon(upstream_input = NULL, downstream_input, meta_network, n_layers, n_perm = 1000, downstream_cutoff = 0, statistic = "ulm", return_levels = F)`; statistic ∈ "ulm", "wmean", "norm_wmean".
- `meta_network_cleanup(meta_network)`; `compress_same_children(df, sig_input, metab_input)` → list(compressed_network, node_signatures, duplicated_signatures).
- `filter_incohrent_TF_target(decouplRnival_res, TF_reg_net, meta_network, RNA_input)` (typos are real names).
- `decompress_moon_result(moon_res, meta_network_compressed_list, meta_network)`.
- `reduce_solution_network(decoupleRnival_res, meta_network, cutoff, upstream_input, RNA_input = NULL, n_steps = 10)` → list(SIF, ATT).
- `get_moon_scoring_network(upstream_node, meta_network, moon_scores, keep_upstream_node_peers = F)` → list(SIF, ATT).
- Internal (`cosmosR:::`, unexported, may change): `filter_pkn_expressed_genes(genes, meta_pkn =)`, `filter_input_nodes_not_in_pkn(inputs, pkn)`, `keep_controllable_neighbours(pkn, n_steps, input_names)`, `keep_observable_neighbours(pkn, n_steps, input_names)`.

Steps (tutorial MOFA_to_COSMOS = paper NCI60 factor 4):
1. Inputs from chosen factor k: RNA, protein, metabolite weights; TF + LR ULM scores.
2. RNA_input for coherence check (tutorial): gene → 0 if RNA |w| < 0.2, or (if protein measured) protein |w| < 0.05; else sign × 10; expressed-but-unweighted genes → 0. The paper's p.23 wording ("less than 0.2 for their RNA weight and less than 0.05 for their protein weight were set to 0") literally reads as zeroing only when both are small. **Default = OR (tutorial) reading** (user ruling 2026-12-11): matches stated aim of genes consistent at both RNA and protein level; AND reading = documented alternative. Thresholds "estimated from visual inspection of the weight distributions" (p.23). **Modifiable.**
3. Metabolites: map names → HMDB (manual in paper, p.22); `prepare_metab_inputs(metab_inputs, compartment_codes = c("m","c"))`; exclude |w| < 0.2 from PKN; downstream metab inputs = `scale(W_metab[,k], center = F)`. **Modifiable:** compartments, cutoff.
4. TF downstream inputs = `scale(TF_scores, center = F)`. Receptor inputs = mean LR score per receptor (name after "___"). **Default: no pre-filter** of non-regulated TFs/genes/metabolites (paper p.30: not excluded for MOON, scores relative to background distribution; exclusion shrinks ULM background) — user ruling 2026-12-11. Optional QC variant (tutorial-only): drop TFs with −0.5 < score < 3.5 from PKN, keep LR > 2.5 or < −0.5 (asymmetric) — possibly use to check results hold under realistic-value filtering; report if used. **Modifiable.**
5. PKN: `meta_network_cleanup()` → drop excluded TFs/metabolites → `filter_pkn_expressed_genes()` → filter inputs to PKN → `keep_controllable_neighbours(pkn, n_steps, names(upstream))` → refilter downstream → `keep_observable_neighbours(pkn, n_steps, names(downstream))` → refilter upstream. n_steps = 6 (paper: within 6 steps, p.30; Cytosig used 10, p.31). **Modifiable:** n_steps.
6. `compress_same_children(pkn, sig_input = upstream, metab_input = downstream)` → `$compressed_network` → `meta_network_cleanup()`.
7. Loop run 1 (receptors → TFs + metabolites): `while (n_edges changes & i < 10) { moon_res <- moon(upstream_input, downstream_input, meta_network, n_layers = n_steps, statistic = "ulm"); meta_network <- filter_incohrent_TF_target(moon_res, collectri_regulon, meta_network, RNA_input) }`. i reaching 10 → "Convergence uncertain".
8. `decompress_moon_result(moon_res, compressed_list, meta_network)` → `reduce_solution_network(decoupleRnival_res = moon_res[, c(source, score)], meta_network = meta_network_filtered, cutoff = 1.5, upstream_input, RNA_input, n_steps)`. cutoff = |ULM t| (p.30). **Modifiable:** cutoff.
9. Run 2 (TF → ligand, transcriptional only): CollecTRI as PKN, upstream = TFs |score| > 2, downstream = scaled mean ligand scores, n_steps = 1, same loop + reduce (cutoff 1.5) (p.30-31).
10. Merge: union of SIF edges; ATT averaged per node; add LR edges (sign 1) linking ligands in network to receptors; translate HMDB IDs (`translate_res`, `HMDB_mapper_vec`).
11. Pathway control (p.33-34): nodes |score| > 1.5 (text; pseudocode says > 2) → nodes within 2 steps downstream via `keep_controllable_neighbours` → ORA `piano::runGSAhyper` vs background, NABA + KEGG → node × pathway p-value matrix. Function not in cosmosR reference index; code github.com/saezlab/Factor_COSMOS. piano args unverified. **Modifiable:** threshold, steps, gene sets.
12. Inspect any node: `get_moon_scoring_network(node, meta_network, moon_scores)` → cross-check edges ([[moon_framework]]).

Failure modes: inputs not in PKN silently dropped (check counts after each filter); nodes unreachable within n_steps get no score; MOFA feature suffixes (`_RNA`, `_proteo`) break ID matching; metabolite ID/compartment mismatch; loop non-convergence; internal ::: functions may change across versions.

**Source:** Dugourd2024-ik p.7-8, 22-31, 33-34; pkg docs cosmosR saezlab.github.io/cosmosR reference + vignettes/MOFA_to_COSMOS.md (verified 2026-12-11)
