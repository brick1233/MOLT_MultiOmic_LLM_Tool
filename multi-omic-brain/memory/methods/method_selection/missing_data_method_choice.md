---
name: missing_data_method_choice
description: Choosing integration method by missingness — missing features vs whole modalities; MOFA native NA vs DIABLO complete/imputed (<20% / >30% rules); NIPALS, NEMO, mosaic/deep methods; complete-case trade-offs
metadata:
  type: stat-fact
---

First classify missingness (Baiao2025-kl): randomly missing features vs entire missing modality for some samples (mosaic, [[vertical_horizontal_diagonal_mosaic_integration]]). Then check MAR vs MNAR — imputation biases downstream model if missingness not random (Anagho-Mattanovich2026-ju).

Method tolerance:
- MOFA: handles missing values natively (likelihood over observed only) → [[mofa_framework]].
- DIABLO: needs complete matrices or imputation at fit; missing whole blocks tolerated only at prediction ([[diablo_prediction]]) → imputation recipe [[diablo_missing_data_imputation]].
- mixOmics (s)PCA, (s)PLS, (s)PLS-DA: NIPALS tolerates NAs; impute option → [[mixomics_missing_values_nipals]].
- NEMO: partial samples without imputation → [[nemo_framework]]. Mosaic deep methods (MIDAS, Multigrate etc.) impute missing modalities → [[missing_modality_handling]]; DyAM attention masking → [[early_intermediate_late_integration]].
- Complete-case intersection (MOGAT, Novoloaca supervised benchmark): simplest, loses samples, possible selection bias ([[supervised_integration_preprocessing]]).
- Within-block imputation R steps (MAR vs left-censored split, imputeLCMD/pcaMethods/missMDA) → [[omics_missing_value_imputation_implementation]].

MOFA vs DIABLO decision heuristics (Anagho-Mattanovich2026-ju troubleshooting, protocol's own thresholds; home of these numbers, other atoms point here):
- Layer missing rate <20% → acceptable for DIABLO; exclude worse layers from DIABLO, integrate compatible subsets separately.
- Missing rates >30% across multiple layers → MOFA exclusively; don't force DIABLO.
- 20–30%: no rule in source → judgement call (inference).
- Imputation-error CV high → imputation unreliable → MOFA (mask-and-impute check: [[diablo_missing_data_imputation]]).
- Missing whole omics measurement for some samples lowers power, may hide weak real factors → aim for complete profiles for all replicates.
Feature-level >50% missingness filter (home) + informative-missingness caveat → [[multiomics_filter_log_zscore_pipeline]].

Imputation strategy evidence (other sources):
- Block-wise missing omics (sample has some layers, not others; Song2020-wr): cross-omic imputation only if enough samples have all layers; sample-overlap rule + imputer families → [[integrative_multiomics_imputation]].
- MOFA imputation (Argelaguet2018-to, CLL drug-response view, complete subset N = 121, random masking, MSE on masked values): MOFA beat feature-wise mean, SoftImpute and kNN, both for single missing values and for whole missing assays per sample. More robust than GFA for missing assays. In simulations, factor recovery degraded at high missing proportions → native NA handling is not unlimited. Recipe → [[mofa_downstream_analysis]].
- Random-forest imputation (missForest, Stekhoven & Buhlmann 2012; Ghaemi2019-nb): nonparametric, one RF model per feature per block predicts missing values from other features; used for all 7 blocks in Ghaemi. R package `missForest` NOT installed (re-checked 2026-12-11) → call/defaults unverified. Paper does not state whether imputation ran inside CV folds; imputing on full data before CV leaks test information (inference).

**Source:** Anagho-Mattanovich2026-ju p.6, p.9, p.11; Baiao2025-kl p.1-2, p.10-11; Novoloaca2024-mq p.4; Tanvir2024-oq p.9; Song2020-wr p.6, p.12; Argelaguet2018-to p.2, p.5, p.10; Ghaemi2019-nb p.4
