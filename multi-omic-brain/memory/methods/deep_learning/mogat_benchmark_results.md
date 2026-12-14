---
name: mogat_benchmark_results
description: MOGAT results - macro-F1 vs MOGONET/SUPREME (TCGA 3/8 omics, METABRIC 6), leave-one-omic-out ablation, survival risk-score log-rank, PCA/tSNE; all optimistic given verified repo leakage
metadata:
  type: stat-fact
---

Global caveat: reference repo selects GAT embeddings on test-set loss (verified leakage, [[mogat_implementation]]); feature selection on full cohort ([[mogat_preprocessing]]); single 80/20 split in repo. Treat all numbers below as optimistic.

## Comparator benchmark (Table 1) — macro-F1, mean ± SD across omic-subset combinations
- TCGA 3 omics (EXP, MET, MIR; 7 combos): MOGAT 0.804 ± 0.017; SUPREME 0.732 ± 0.019 (+10%); MOGONET 0.550 ± 0.145 (+46%).
- TCGA 8 omics (255 combos): MOGAT 0.797 ± 0.019; SUPREME 0.686 ± 0.062 (+16%). MOGONET not run: "incompatible with eight datatypes" (no detail; UNVERIFIED cause).
- METABRIC 6 omics (63 combos): MOGAT 0.745 ± 0.012; SUPREME 0.733 ± 0.008 (+2%, 0.012 absolute); MOGONET 0.566 ± 0.056 (+32%).
Improvements relative (ratio), not absolute points. SD = across omic combinations, not splits (inference; Table 1 doesn't state).
Stats: Mann-Whitney Wilcoxon, two-sided, Bonferroni; p <= 0.0001 shown. Combos not independent samples → p-values overstate certainty.
Caveats: comparators run by MOGAT authors; their hyperparameters/splits not reported. MOGONET far below SUPREME — may reflect reimplementation setup (UNVERIFIED). Only GNN comparators; no classical baselines (no DIABLO, RF, SVM, logistic). Repo classifier-input deviation → [[mogat_implementation]].

## Leave-one-omic-out ablation (Table 2), 10 runs, mean ± SD
TCGA all: acc 0.861 ± 0.024, weighted-F1 0.861 ± 0.03, macro-F1 0.826 ± 0.069.
- Without EXP lowest: acc 0.837, wF1 0.831, mF1 0.766 → mRNA most informative.
- Without MIR highest: mF1 0.814 → miRNA least informative.
- Others mF1: -CLI 0.790, -CNA 0.775, -COE 0.792, -LNC 0.792, -MET 0.802, -MUT 0.798.
METABRIC all: acc 0.791 ± 0.009, wF1 0.790 ± 0.01, mF1 0.762 ± 0.013.
- Without CLI lowest: acc 0.754, mF1 0.736 → clinical most informative (clinical includes ER/PR/HER2, which largely define PAM50 → likely label proxy; authors don't discuss).
- Without COE least drop (mF1 0.759).
Authors conclude every omic contributes. Caveat: most drops smaller than SD (TCGA mF1 SD 0.069) → "each contributes" not statistically shown.

## Survival risk stratification from embeddings vs raw features
Procedure (each feature set separately): 1. LASSO with overall survival as output (alpha grid [0.001,0.002,0.005,0.01,0.05,1.0], GridSearchCV). 2. Multivariate Cox-PH on LASSO-kept vars; keep p < 0.05. 3. RiskScore = Σ(X_i * Coef_i); median split → high vs low risk. 4. Kaplan-Meier + log-rank; hazard ratios.
Variable counts (Table 6): TCGA raw 3577 → 276 → 57; embeddings 4096 → 2247 → 542. METABRIC raw 4335 (text; 3345 elsewhere — inconsistency) → 21 → 8; embeddings 3072 → 21 → 6.
Log-rank p: TCGA raw 7.85e-3 vs GAT 2.10e-30; METABRIC raw 2.46e-16 vs GAT 2.03e-27.
Caveats: selection, Cox fit and evaluation on same patients (no held-out set, no C-index) → heavily optimistic. 542 Cox predictors with ~920 patients (TCGA few deaths — general knowledge, not stated in source) → overfit. Embeddings trained on subtype labels, which are prognostic. Not evidence of generalisable prognosis.

## Visualization
PCA and tSNE of concatenated embeddings vs raw features (TCGA, METABRIC): embeddings show clearer subtype clusters. Qualitative, no cluster metric. Circular: embeddings trained supervised on same labels → does not validate unsupervised structure.

**Source:** Tanvir2024-oq p.4-7, 14-15, Tables 1, 2, 6, Fig.3
