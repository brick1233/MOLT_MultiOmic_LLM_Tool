---
name: integrative_multiomics_imputation
description: Integrative (cross-omic) imputation of missing values or whole missing omics — 3 families (ML regression incl. TWAS GReX, transfer learning, multi-view MF: MI-MFA, LF-IMVC, MOFA); sample-overlap rule; R availability
metadata:
  type: stat-fact
---

Principle: use correlation between omics measured on the SAME samples to fill values/blocks of another omic; paper presents it as more informative than single-omic imputation ([[single_omics_imputation_strategies]]) — no head-to-head accuracy claim.
Three families:
- ML regression:
  - Genotype→expression (TWAS GReX): train cis-SNP weights (±1 Mb) on paired reference (GTEx etc.), predict expression in genotyped samples. PrediXcan (elastic net), S-PrediXcan (GWAS summary stats), FUSION (ENet/LASSO/BSLMM), TIGAR (Dirichlet process regression; ENet and BSLMM special cases), CoMM (joint imputation + association, propagates uncertainty), EpiXcan (weighted ENet, epigenomic SNP priors), multi-tissue UTMOST/MultiXcan. Limits: cis only, tissue availability (proxy tissue bias), reference ancestry/size; prefer trait-relevant tissue unless less-related tissue gives much larger n.
  - Lin 2016 ensemble: iterative self-imputation (within omic) + cross-imputation (other omics: miRNA, mRNA, methylation), combined by least-squares regression.
  - TOBMI: KNN-weighted imputation of trans-omics block missing data (RNA-seq from methylation).
- Transfer learning (DNN): TDimpute, cTP-net, Seurat v3 → pointer [[missing_modality_handling]].
- Multi-view matrix factorization:
  - MI-MFA (Voillet 2016): hot-deck multiple imputation of missing rows per table → MFA on each completed set → STATIS compromise configuration. R: no MI-MFA function in missMDA 1.23 (installed; exports checked 2026-12-11: MI functions = MIPCA, MIMCA, MIFAMD; plus imputeMFA); missMDA::imputeMFA = single regularized-iterative MFA imputation → [[omics_missing_value_imputation_implementation]].
  - LF-IMVC: late-fusion incomplete multi-view clustering; jointly learns consensus clustering + imputes incomplete base matrices.
  - MOFA: reconstruct from factors → [[mofa_framework]].
Sample-overlap rule (home of this rule):
- Train only on samples with all relevant omics; partial overlap → fit on overlap, predict missing blocks of others.
- Few overlapping samples → don't build cross-omic imputer (weak correlation across unmatched individuals) → single-omics analysis. **Modifiable:** what counts as enough overlap (paper gives no number).
Validation requirements + accuracy drivers (mechanism, rate, n, overlap, noise) → [[imputation_benchmark_design]].

**Source:** Song2020-wr p.6-12 (Table 5); pkg docs missMDA 1.23 (installed, NAMESPACE exports verified 2026-12-11)
