---
name: cosmosr_package_current
description: Current cosmosR package — Bioc version, licence, solvers (CPLEX/cbc/lpSolve), CARNIVAL options, preprocess/run/format functions + args, ID formats, MOON
metadata:
  type: general-fact
---

(current docs) Bioconductor `cosmosR` v1.22.0 (Bioc 3.24), R >= 4.1; imports CARNIVAL, decoupleR, igraph, visNetwork, GSEABase. Repo github.com/saezlab/cosmosR; also `devtools::install_github("saezlab/cosmosR")`. Code GPL-3; meta PKN CC-BY-NC 4.0 (non-commercial). PKN: `data(meta_network)`. Cite COSMOS+ preprint (10.1101/2024.07.15.603538) + MSB 2021.

Solver: CPLEX preferred "for most real case applications"; cbc open source but significantly worse; lpSolve bundled, "should ONLY be used for TESTS" (small networks). CPLEX/cbc need `solverPath`, also `threads`, `mipGAP`.

Tutorial workflow:
```r
CARNIVAL_options <- default_CARNIVAL_options(solver = "lpSolve")  # "cplex"/"cbc" for real runs
CARNIVAL_options$timelimit <- 3600   # pre-optimisation; forward main 14400; backward 28800
CARNIVAL_options$mipGAP <- 0.05
CARNIVAL_options$threads <- 2
test_for <- preprocess_COSMOS_signaling_to_metabolism(meta_network = ..., tf_regulon = ..., signaling_data = ..., metabolic_data = ..., diff_expression_data = ..., maximum_network_depth = ..., remove_unexpressed_nodes = TRUE, filter_tf_gene_interaction_by_optimization = TRUE, CARNIVAL_options = CARNIVAL_options)
res_for <- run_COSMOS_signaling_to_metabolism(data = test_for, CARNIVAL_options = CARNIVAL_options)
fmt_for <- format_COSMOS_res(res_for)
test_back <- preprocess_COSMOS_metabolism_to_signaling(..., remove_unexpressed_nodes = FALSE)
res_back <- run_COSMOS_metabolism_to_signaling(data = test_back, CARNIVAL_options = CARNIVAL_options)
fmt_back <- format_COSMOS_res(res_back)
# merge: union forward+backward, keep weight>0, dedupe, check sign incoherence on shared nodes
display_node_neighboorhood(central_node = "Metab__D-Glucitol_c", sif = full_sif, att = full_attributes, n = 7)
extract_nodes_for_ORA(sif = sif_forward, att = att_forward)  # solution nodes + PKN background for ORA
```
Arg semantics (roxygen `preprocess_COSMOS_core`): `signaling_data` named numeric, names = PKN signaling nodes, discretized by `sign()` to 1/0/-1; `metabolic_data` named numeric, continuous (log2FC or t); `diff_expression_data` optional named numeric (logFC or t), NA = not expressed; `diff_exp_threshold` default 1 (binarizes); `maximum_network_depth` default 8 (tutorial: ~4–6 first guess); `tf_regulon` data.frame cols `tf`,`sign`,`target` (tutorial builds from CollecTRI: `source`, `mor`, `target`).

IDs: metabolites `Metab__HMDB<id>_<compartment>` (e.g. `Metab__HMDB0000190_c`) or BIGG id; compartments BIGG codes r,c,e,x,m,l,n,g; map own metabolite IDs to PKN IDs. Genes: symbols in signaling part; reaction part `Gene####__symbol`. UNVERIFIED: roxygen says diff_expression names are Entrez IDs prefixed "X" — conflicts w/ symbol-based tutorial; check current version.

Newer: MOON (COSMOS+) = layer-by-layer decoupleR ULM scoring from downstream inputs (TFs, metabolites) upward to receptors/kinases; greedy, no ILP solver → [[moon_framework]]; verified calls/args + MOFA-to-COSMOS pipeline → [[moon_implementation]]. COSMOS_basic repo for basic differential/single-sample use. Python MOON: github.com/saezlab/networkcommons.

**Source:** bioconductor.org/packages/cosmosR; github.com/saezlab/cosmosR README + vignettes/tutorial.Rmd + R/preprocess_COSMOS.R; saezlab.github.io/cosmosR (current docs, fetched 2026-12); Dugourd2024-ik p.4, 7, 23-24, 36; pkg docs cosmosR saezlab.github.io/cosmosR reference/moon.html (verified 2026-12-11)
