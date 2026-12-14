---
name: early_intermediate_late_integration
description: Fusion strategy taxonomy — early (concatenation), intermediate (joint model / joint latent), late (per-block models combined, ensembles, attention fusion); known weaknesses of concatenation and ensemble vs joint models
metadata:
  type: stat-fact
---

Definitions:
- Early = concatenation: bind all omics matrices column-wise, fit one single-omics model (e.g. sPLS-DA, elastic net, RF) ignoring which omics each variable comes from (Singh2019-wx; Novoloaca2024-mq p.1 only names taxonomy, no definition).
- Intermediate = joint model over all blocks (e.g. DIABLO, MOFA, sGCCA); deep variant: per-omic encoders/subnetworks, representations concatenated or combined in latent layer (MOLI; MVAE concatenation/MoE/PoE; Baiao Fig. 3a concatenation at 2nd hidden layer).
- Late = per-block models, predictions combined by average or majority vote (Gunther 2012, cited by Singh2019-wx). Attention-weighted late fusion (DyAM): per-modality logistic regression, per-patient dynamic attention weights; missing modality → zero attention, no imputation. Other late-fusion examples (Sammut 2022, Carrillo-Perez 2022) → [[ensemble_late_fusion]].
- Kernel/network methods integrate in shared sample (similarity) space → [[mkl_framework]].
- Baiao2025-kl does not define early/intermediate/late explicitly (cites Reel 2021, Picard 2021 for taxonomies).

Weaknesses of early + late multi-step integration (Singh2019-wx):
- Can be biased toward certain omics types; neither models relationships between omics layers (Aben 2016; Ma 2016).
- Evidence: TCGA breast cancer — concatenated sPLS-DA picked mRNA only; DIABLO more balanced across blocks, smaller train–test gap (panel numbers → [[diablo_benchmark_results]]).
- Concatenation cannot handle a block absent in test set; DIABLO can ([[diablo_prediction]]).
- Prior-knowledge classifiers (stSVM, GELnet, GRridge) are single-omics → still need concatenation/ensemble for several types.
Counterpoint: when main effect strong in all blocks, concatenated RF matches/beats intermediate methods → [[supervised_integration_method_selection_guideline]].
- Terminology clash in DL papers: Leng2022-ql 'early fusion' (ef) = concatenate omics → one network; 'late fusion' (lf) = one subnetwork/AE per omic, latents or outputs concatenated before downstream head → Leng's 'late' ≈ 'intermediate' in this atom. Check each paper's definition before comparing verdicts ([[dl_fusion_benchmark_leng2022]]).
Rappoport2018-mj clustering taxonomy:
- Intermediate split into (i) sample-similarity integration (SNF, MKL, multi-view spectral), (ii) joint dimension reduction (JIVE, CCA/MCCA, PLS, MCIA, NMF variants), (iii) statistical models (iCluster family, PARADIGM, Bayesian). Categories not clear-cut (iCluster = early + probabilistic DR).
- Late clustering: cluster each omic with its best-suited algorithm, then integrate solutions → loses signals weak in every single omic. COCA: consensus clustering on concatenated binary cluster-indicator vectors; works from labels alone when raw data unavailable. PINS: averages per-omic connectivity (co-clustering) matrices, picks k by robustness to Gaussian-noise perturbation → needs raw data.
- Second axis: general (any omic) vs omic-specific algorithms (exploit known relations, e.g. CNV–expression); hybrid = omic-specific feature learning (e.g. pathway scores) then general clustering.
- Concatenation biases named by Ghaemi2019-nb: differential block sizes, modularities, scalings, batch effects. Listed remedies: kernel and graph transformations, latent space projections (e.g. DIABLO); with an external outcome, mixture-of-experts late combination (voting, Bayesian posterior integration) or stacked generalization ([[stacked_generalization_use_case]]).

**Source:** Singh2019-wx p.2, p.6; supp p.10-11, p.15; Baiao2025-kl p.1, p.4-5, p.11; Novoloaca2024-mq p.1; Leng2022-ql p.3, p.19-26; Rappoport2018-mj p.2, p.4-5; Ghaemi2019-nb p.2-3
