---
name: supervised_integration_preprocessing
description: Preprocessing before supervised multi-omic classification benchmark — complete-case, regress out confounders, top-1000 most variable features, maximize sample overlap, binary outcome (Novoloaca 2024)
metadata:
  type: stat-fact
---

Same steps on all real datasets before integration (Novoloaca2024-mq):
1. Remove patients with missing clinical data and features with any missing value (complete-case; rationale — compared methods need matched samples, no NA — inference).
2. Regress out potential confounders from normalized omic data (RV144: age, sex, behaviour risk, vaccination site, enrollment date; COVID19: age, gender, ethnicity; TCGA: age, gender, ethnicity) → [[batch_and_confounder_adjustment]].
3. Keep only 1000 most variable features in large blocks → blocks can still differ by orders of magnitude (RV144: 1000 transcripts vs 6 cell types, 9 cytokines, 31 MHC-II alleles) → [[feature_scaling_and_block_size]].
4. Maximize sample overlap: drop blocks measured in few patients (TCGA methylation dropped to keep patients in 4 omics); drop data types unsupported by some methods (binary SNP data).
5. Collapse outcome to binary if methods compared on binary task (TCGA: ductal 396 vs lobular 131, n = 527).
Datasets: RV144 (n=161 after filtering: 140 vaccinees, 21 placebo; case-control; outcome not stated on p.5), COVID19 (49 severe vs 51 less severe; 517 proteins, 646 lipids, 150 metabolites, 13 263 transcripts), TCGA BRCA.
Caveat (inference): unsupervised variance filter on full data = no label leakage; supervised filters (DE, Boruta) must sit inside CV folds ([[nested_cv_supervised_integration]]).

**Source:** Novoloaca2024-mq p.4-5
