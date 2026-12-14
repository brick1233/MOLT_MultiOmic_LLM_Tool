---
name: plsda_use_case
description: When to pick (s)PLS-DA — supervised classification of one omics into categorical groups; discriminative signature predicting class of external samples; random-label overfitting caveat
metadata:
  type: stat-fact
---

- 1 dataset X + categorical outcome y; supervised classification, single omics.
- Questions: can samples be discriminated by outcome category? Which variables discriminate? Do they form molecular signature predicting class of external samples (sPLS-DA)?
- Multiclass supported.
- Several omics + categorical outcome → DIABLO ([[diablo_use_case]]); several studies, same variables → MINT (s)PLS-DA ([[mint_use_case]]).
- Caveat: supervised DA can show group separation on training data even with random labels → validate with cross-validation / permuted-label checks (site case study "SRBCT sPLS-DA (Permuted Labels)" under "Cases where the methods fail").
- Also used as single-omics classifier in concatenation / ensemble integration baselines (Singh2019-wx, [[diablo_benchmark_results]]).
- Case study: sPLS-DA SRBCT (`srbct` data).

**Source:** mixomics.org/methods/spls-da/, mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10); Singh2019-wx p.2
