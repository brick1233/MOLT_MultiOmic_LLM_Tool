---
name: single_omics_imputation_strategies
description: Single-omic missing-value imputation taxonomy — bulk expression (mean, hot-deck KNN, model-based, multiple imputation, cold-deck GO) and LC-MS proteomics (single-digit LOD/RTI, local KNN/LLS/LSA/REM/MBI, global PPCA/BPCA) with strengths/limits; missing rates; expression imputation less accurate than genotype
metadata:
  type: stat-fact
---

Bulk expression (microarray / bulk RNA-seq), 5 statistical strategies (Gong 2018 via Song):
- Mean (row average): simple, low accuracy.
- Hot deck, e.g. KNNimpute (Troyanskaya 2001): simple; K hard to choose. **Modifiable:** K.
- Model-based, e.g. GMCimpute (Gaussian mixture clustering + model averaging): cross-sectional + time series; K choice issue as KNNimpute.
- Multiple imputation, e.g. SEQimpute: vulnerable to outliers.
- Cold deck, e.g. GOKNN / GOLLS: uses Gene Ontology prior knowledge.
- Time series: ARLSimpute (gene correlation + time dependence) beats methods ignoring within-sample correlation; imputeTS also named (R pkg; not installed, calls unverified).
- Caveats: few external reference panels for expression (unlike genotype); true zeros vs dropouts not separable; imputation can under-/over-correct noise → false positives; expression imputation far less accurate than genotype imputation. scRNA imputers (MAGIC, scImpute, SAVER, DCA, scVI…) out of bulk scope.

Label-free LC-MS/MS proteomics:
- Missing rate typically 10–50% of values; 70–90% of peptides/proteins have ≥1 missing value.
- Single-digit replacement: LOD1 = ½ global min intensity; LOD2 = ½ min of that peptide; RTI = random draw from truncated normal. Simple, good if mostly left-censored; poor classification accuracy at peptide/protein level.
- Local similarity: KNN (weighted avg of K most similar peptides; K hard to choose), LLS (least-squares regression, picks K automatically), LSA (weighted LLS; may need to drop high-missing features first), REM (regularized EM; possible biased estimates, convergence issues), MBI (ANOVA model).
- Global structure: PPCA (PCA + EM), BPCA (PCA + Bayesian + EM; parameters automatic; assumes global covariance → possible bias).
- Accuracy: local methods (REM, LSA) best overall; no method dominates — mechanism-dependent.
- Genotype: reference-panel imputation (IMPUTE, BEAGLE, Minimac; Michigan/TOPMed/Sanger servers) = mature standard; accuracy driven by panel size, coverage, ancestry match; reference-free (mean, KNN, SVD, RF) ignores LD/recombination.
- R calls → [[omics_missing_value_imputation_implementation]]; DIABLO-specific recipe → [[diablo_missing_data_imputation]].

**Source:** Song2020-wr p.2-6 (Tables 1, 2, 4)
