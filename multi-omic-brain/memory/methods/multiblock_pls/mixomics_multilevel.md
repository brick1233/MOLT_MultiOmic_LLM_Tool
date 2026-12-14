---
name: mixomics_multilevel
description: mixOmics multilevel decomposition for repeated measures / paired designs — X = Xw + Xb, model within-subject part; multilevel arg (pca, spca, pls, spls, plsda, splsda, tune*) or withinVariation(); not in mint.*
metadata:
  type: stat-fact
---

- Purpose: repeated measurements / paired data on same individuals; between-individual variation can obscure treatment effect → extract within-individual variation first. Improves feature selection and classification accuracy, supervised and unsupervised.
- Decomposition: X = Xw + Xb (within-subject + between-subject; Westerhuis 2010, Liquet 2012); model Xw. 2 timepoints → Xw ~ per-subject net difference (Singh2019-wx).
- Routes: `multilevel` argument (individual ID) directly in `pca`, `spca`, `pls`, `spls`, `plsda`, `splsda`, `tune*`; or manual `withinVariation()` then run model on output (e.g. for DIABLO, [[diablo_multilevel_and_modules]]). `mint.*` functions have NO `multilevel` argument (pkg docs, verified 2026-12-10).
- Example data `vac18`; case studies Multilevel Vac18, Multilevel Liver Toxicity.
- Ref: Liquet, Lê Cao, Hocini, Thiébaut 2012 BMC Bioinformatics 13:325.

**Source:** mixomics.org/methods/multilevel/ (accessed 2026-12-10); Singh2019-wx p.6; pkg source github.com/mixOmicsTeam/mixOmics R/, NAMESPACE (verified 2026-12-10)
