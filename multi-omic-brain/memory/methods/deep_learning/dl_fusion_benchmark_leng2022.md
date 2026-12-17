---
name: dl_fusion_benchmark_leng2022
description: Leng 2022 benchmark of 16 DL multi-omic fusion methods (FCNN/1D-CNN/GCN/GAT classifiers; AE/DAE/VAE/SVAE/MMD-VAE embeddings + k-means), early vs late fusion; verdicts, small-n/imbalance behaviour, design caveats
metadata:
  type: stat-fact
---

Design:
- 16 open-source DL fusion methods; fusion part extracted from each original model, rerun on same data + tasks. Selection rules: open code + separable fusion module. (Novoloaca 2024 cites 15; paper says 16 — see [[supervised_benchmark_verdict]].)
- 6 supervised (classification):
  - efNN, lfNN (FCNN; efNN = DeepSynergy-style, lfNN = MatchMaker-style)
  - efCNN, lfCNN (1D CNN)
  - moGCN = MOGONET (Wang 2021) → [[mogonet_framework]]
  - moGAT = moGCN with GCN → GAT, VCDN kept (Methods p.22; credited to Xing 2022 on p.3). ≠ Tanvir MOGAT ([[mogat_framework]]).
- 10 unsupervised (embedding → k-means): efAE, lfAE, efDAE, lfDAE, efVAE, lfVAE, efSVAE, lfSVAE, efmmdVAE (Hira 2021 MMD-VAE), lfmmdVAE. lfVAE, lfSVAE, lfmmdVAE = authors' own builds.
- ef = concatenate omics → one network; lf = one subnet/AE per omic, outputs/latents concatenated. Naming → [[early_intermediate_late_integration]].
- Architecture:
  - AE/VAE: ReLU hidden layers, tanh decoder output, MSE reconstruction.
  - DAE: noise added to input.
  - SVAE: every hidden layer Gaussian; loss MSE + β·KL, β warm-up from 0 by +k up to 1.
  - mmdVAE: MSE + MMD replacing KL ([[vae_framework]]).
  - Classifiers: ReLU + softmax + cross-entropy.
- Data:
  - Simulation: InterSIM (CRAN) methylation + expression + protein, n=100, 1000 features, 5/10/15 clusters, equal (SS) vs random (RS) cluster sizes.
  - Single-cell scATAC + scRNA, 206 cells, 3 cell lines (pointer only).
  - TCGA expression + methylation + miRNA, complete cases. Classification on 5 cancers with subtype labels: BRCA n=59, GBM 272, SARC 206, LUAD 144, STAD 198; features 6000 / 5000 / 519-1046. Clustering on Rappoport & Shamir 10-cancer set ([[benchmark_sources_and_baselines]]).
- Protocol:
  - Supervised: 4-fold CV (3:1); accuracy, F1 macro, F1 weighted.
  - Unsupervised: embedding dim = number of clusters (5/10/15) for simulation, 2 for single-cell, 10 for cancer (after Bismeijer, Cantini 2021) — fixed, not tuned. k-means run >1000 times; cancer k = 2-6 (true subtypes unknown). **Modifiable:** latent dim, k range.
  - Clustering metrics: Jaccard index vs truth (sim + single-cell only); internal C-index (lower better), silhouette, Davies-Bouldin (lower better).
  - Survival: per-embedding-dim Cox, Bonferroni p < 0.05. Clinical: Kruskal-Wallis (age, days to new tumour event) / Wilcoxon (gender, neoadjuvant history) per dim → selectivity score (Cantini 2021; 1 = each dim tied to exactly one annotation, 0 = all dims to all).
  - Unified score per metric U = −ln(r/(N+1)), r = method rank, N = number of methods; averaged over scenarios.

Results:
- Simulated classification (equal sizes): efNN, moGCN, moGAT acc = 1.0 at 5/10/15 clusters. lfCNN weakest (acc 0.76 at 10 clusters); authors: 1D convolution over the omic vector unsuited to fusion.
- Single-cell: lfNN, efNN, moGCN, moGAT acc 1.0; CNNs 0.96-0.98 → too easy to discriminate methods.
- TCGA classification:
  - moGAT best on BRCA, GBM; moGCN SARC; lfNN LUAD; efNN STAD. lfCNN lowest on 3/5.
  - All methods poor on BRCA (n=59).
  - GBM poor; authors blame TCGA 4-subtype label noise (literature suggests 3).
- Subsampling to 20/40/60/80% of n: non-GNN methods degrade as n drops; GNN methods fluctuate strongly (graph changes with data).
- Simulated clustering: JI best efAE, efDAE, efVAE; C-index best lfmmdVAE; silhouette + DB best efVAE; SVAEs worst. JI lower with random vs equal cluster sizes → imbalance hurts.
- Cancer clustering: efmmdVAE, efVAE, lfmmdVAE in top 3 in 42/41/21 of 50 dataset×k (C-index), 47/42/43 (silhouette), 46/39/48 (DB).
- Survival: lfVAE finds survival-associated dims in 7/10 cancers, efDAE 6/10; strongly cancer-dependent (GBM, KIRC, SARC: half the methods find ≥1 dim).
- Clinical selectivity (mean 0.49): lfSVAE above average in 8/10 cancers; efSVAE, lfAE, lfDAE, efAE, lfmmdVAE 6/10; all methods 0 for kidney. Best clustering ≠ most interpretable embedding.
- Unified-score ranking (Fig. 9): classification moGAT first on all 3 data types; clustering top 3 sim = efVAE, lfmmdVAE, lfAE; single-cell = lfAE, lfDAE, efmmdVAE; cancer = efmmdVAE, lfmmdVAE, efVAE.

Authors' picks:
- Classification → GNN (sample-similarity graph exploits between-sample structure).
- Clustering → efmmdVAE, efVAE, lfmmdVAE.
- Embedding-level clinical/survival association → lfVAE, lfSVAE.
- Stated limit: combining all omics may add redundant noise; check omic compatibility.
- Future work: class-imbalance handling (cost-sensitive, bagging/boosting), graph AE, missing-omic handling, knowledge-embedded explainable DL.

Caveats for transfer:
- DL vs DL only; no classical baseline (penalized regression, RF, DIABLO, MOFA, SNF) → cannot show DL beats classical ([[deep_vs_classical_tradeoffs]]).
- Inferred from Methods:
  - No hyperparameter tuning described; single 4-fold CV, no nested CV ([[nested_cv_supervised_integration]]).
  - No SD over splits for supervised metrics.
  - moGCN/moGAT built on training adjacency A_tr; test-node handling vs CV folds not described.
  - Near-perfect simulated + single-cell accuracies → scenarios too easy to separate classifiers.
  - Internal indices computed in each method's own embedding space → confounds cross-method comparison.
- Most informative real-data result for cohorts of a few hundred: performance collapses at n≈60; GNNs unstable under subsampling.
- Code: Python 3.7, TensorFlow 1.15, scikit-learn 0.20 (outdated), R 3.5.1 for data; github.com/zhenglinyi/DL-mo (Zenodo 10.5281/zenodo.6876344). No R implementation of the DL models. InterSIM not installed locally (checked 2026-12-11).

**Source:** Leng2022-ql p.2-17 (Tables 1-5, Figs 2-9), p.18-26, p.29
