---
name: deep_vs_classical_tradeoffs
description: When to prefer classical (correlation/MF/probabilistic/kernel) vs deep generative or GNN multi-omic models; VAE data-size/compute caveats; when GNN patient-graph classifiers are (not) justified + must-dos if trying
metadata:
  type: stat-fact
---

General (Baiao2025-kl):
- Choice depends on dataset + question; trade-offs = interpretability, scalability, compute, generative capacity.
- Classical (correlation, MF): interpretable, computationally efficient → exploratory joint dim. reduction or foundation step in complex pipelines. Family table → [[method_family_strengths_limitations]].
- VAEs: strong for joint embeddings, imputation, denoising of high-dim sparse noisy data. BUT (a) implementations mostly scRNA-seq + scATAC-seq → limited generalisability to bulk/other omics; (b) more compute (GPU, memory) as depth/loss complexity grows; (c) sensitive to training size — scarcity → unstable training, poor convergence, reduced robustness. Bulk multi-omics cohorts with few samples = risk zone (inference from Baiao p.11).
- Runtime: per-tool benchmarks only, no cross-category comparison ([[benchmark_sources_and_baselines]]); all reviewed approaches feasible on standard research computing.

GNN patient-graph classifiers (GAT/GCN; evidence from MOGAT, Tanvir2024-oq — details [[mogat_use_case]]):
- Evidence base thin (one method, two large cohorts, only GNN comparators, no small-n or external validation → [[mogat_use_case]]); no evidence GNNs beat classical methods.
- Lean away when: n in low 100s; tiny minority classes (unstable macro-F1, [[mcc_vs_f1_metric_choice]]); labels partly encoded in features (e.g. clinical ER/PR/HER2 for PAM50 outcome); need feature-level interpretability; need unsupervised subtyping.
- Lean toward when: large n, several omics, belief local patient neighbourhoods carry label info, willing to tune many hyperparameters (MOGAT grid → [[mogat_implementation]]).
- Must-dos if trying (inference from paper gaps): feature selection + graph construction inside CV folds; never use test nodes for early stopping; compare vs penalized logistic / RF / DIABLO on same splits; repeat splits, report SD over splits. Nested CV → [[nested_cv_supervised_integration]].
- Small-n evidence (Leng2022-ql, TCGA subtype classification, 4-fold CV): all 6 DL classifiers poor on BRCA, smallest set (n = 59). Random subsampling to 20–80% of n degraded non-GNN methods; GNN (moGCN, moGAT) scores fluctuated strongly (sample graph changes with data) → unstable at low n. Simulated data: most methods worse with random vs equal cluster sizes (class imbalance). DL-only benchmark, no classical baseline → [[dl_fusion_benchmark_leng2022]].

**Source:** Baiao2025-kl p.11; Tanvir2024-oq p.7-8, 12 (synthesis of stated limits + unreported items); Leng2022-ql p.11, p.13, p.17
