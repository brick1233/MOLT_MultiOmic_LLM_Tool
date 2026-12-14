---
name: cca_use_case
description: When to pick CCA / regularised CCA (rCCA) — unsupervised integration of two datasets on same samples maximizing correlation; classical CCA only if total variables < samples, rCCA for high-dimensional/collinear; vs PLS
metadata:
  type: stat-fact
---

- 2 datasets, same samples, unsupervised N-integration.
- Questions: does information from both datasets agree and reflect biological condition? What is overall correlation between them? Joint dimension reduction + information extraction on paired genomic data (e.g. copy number vs expression, mutation) (Baiao2025-kl).
- Classical CCA only when total number of variables < number of samples; high-dimensional or collinear → rCCA (mixOmics docs) or sparse CCA (why → [[cca_framework]]).
- mixOmics rCCA does not select variables (no sparse variant) → variable selection with 2 blocks: sparse PLS canonical mode ([[pls_use_case]]) or PMA penalised CCA ([[cca_implementation]]).
- >2 blocks → sGCCA/rGCCA ([[sgcca_use_case]]).
- Case study: rCCA Nutrimouse (`nutrimouse` data).

**Source:** mixomics.org/methods/rcca/ (accessed 2026-12-10); Baiao2025-kl p.2
