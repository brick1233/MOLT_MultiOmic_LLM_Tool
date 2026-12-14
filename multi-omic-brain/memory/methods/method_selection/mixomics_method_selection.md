---
name: mixomics_method_selection
description: mixOmics method picker — map #modalities (1, 2, >2), #studies (1 vs >1; N- vs P-integration), supervised (categorical/continuous Y) vs unsupervised to (s)PCA, (s)IPCA, (s)PLS-DA, (s)PLS, (r)CCA, block (s)PLS, DIABLO, sGCCA, MINT variants
metadata:
  type: stat-fact
---

Four questions before choosing (mixOmics guide):
1. One modality or more? One (e.g. transcriptomics) → single 'omics. Several modalities on same samples (e.g. transcriptomics + metabolomics) → **N-integration**. Some N-integration methods take only 2 modalities; others >2 ("multiomic").
2. One study or more? Same type of data/variables collected in >1 study (e.g. transcriptomics on 10 samples, then again on 20 other samples) → **P-integration** (MINT).
3. Outcome variable? Yes → supervised. Exploratory, no outcome → unsupervised.
4. Outcome categorical → classification; continuous (e.g. protein level) → regression.

| Model | # omics | # studies | Integration | Supervised? |
|---|---|---|---|---|
| (s)PCA | 1 | 1 | none | unsupervised |
| (s)IPCA | 1 | 1 | none | unsupervised |
| (s)PLS-DA | 1 + categorical outcome | 1 | none | classification |
| (s)PLS | 2 | 1 | N | unsupervised (canonical mode) and supervised regression |
| (r)CCA | 2 | 1 | N | unsupervised |
| block (s)PLS | >2 | 1 | N | regression |
| block (s)PLS-DA (DIABLO) | >2 + categorical outcome | 1 | N | classification |
| (sparse) Generalised CCA | >2 | 1 | N | unsupervised |
| MINT PCA | 1 | >1 | P | unsupervised |
| MINT (s)PLS-DA | 1 + categorical outcome | >1 | P | classification |
| MINT (s)PLS | 2 | >1 | P | regression |
| MINT block (s)PLS | >2 | >1 | P | regression |
| MINT block (s)PLS-DA | >2 + categorical outcome | >1 | P | classification |

- N-integration = same samples, different variable sets (modalities). P-integration = same variables, different sample sets (studies) — MINT corrects study/batch variation.
- Most models have sparse variant ("s" prefix, e.g. sPCA) → selects and uses only most important variables (lasso on loadings).
- Repeated measures / paired design: add multilevel decomposition (`multilevel` arg or `withinVariation()`) → [[mixomics_multilevel]]. Caveat: `mint.*` functions (`mint.splsda`, `mint.block.splsda`) have no `multilevel` arg (pkg docs mixOmics 6.34.0, verified 2026-12-11).
- Missing values: NIPALS-based methods ((s)PCA, (s)PLS, (s)PLS-DA) tolerate NAs → [[mixomics_missing_values_nipals]]; cross-method choice → [[missing_data_method_choice]].
- Microbiome counts → mixMC framework within mixOmics.
- Tip: run PCA on each omics block first to see largest variation sources before any other model.
- Not stated on fetched pages: minimum sample size, normalization/log-transform requirements. Centering/scaling defaults differ by function (verified) → [[feature_scaling_and_block_size]].
- Per-method detail: [[diablo_use_case]], [[diablo_implementation]]; non-mixOmics alternatives → [[method_family_strengths_limitations]].

**Source:** mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10); mixomics.org/methods/spca/; mixomics.org/methods/missing-values/; mixomics.org/methods/multilevel/; pkg docs mixOmics 6.34.0 (installed; verified 2026-12-11)
