---
name: mofa_diablo_matrix_orientation
description: Pitfall — MOFA2 create_mofa expects features × samples, mixOmics DIABLO samples × features; protocol transposes for MOFA, passes untransposed to DIABLO; orientation of other integration packages
metadata:
  type: stat-fact
---

- MOFA2 `create_mofa(data_list)`: list of matrices, features as rows, samples as columns (pkg docs, verified 2026-12-10).
- mixOmics `block.splsda(X = list(...))`: samples as rows, features as columns (protocol step 11b; pkg docs, verified 2026-12-10).
- Anagho protocol code: `data_list <- list(Transcriptomics = t(transcriptomics_data), ...)` for MOFA, untransposed `transcriptomics_data` for DIABLO → working objects are samples × features at that point, although "prepare datasets" step 3 formats features × samples. Inconsistency in source; follow code.
- Check before each call: `dim()`, rownames = sample IDs? Wrong orientation silently swaps samples/features (may run without error).
- DIABLO: all blocks identical row (sample) order; `Y` aligned to same order.
- Other packages (pkg docs, verified 2026-12-10): `r.jive::jive` data list features × samples; `NEMO::nemo.clustering` omics.list features × samples; `IntNMF::nmf.mnnals` dat samples × features (non-negative).
- More packages (pkg docs, verified 2026-12-11):
  - `omicade4::mcia(df.list)`: features × samples, same number of columns, same sample order (no name check).
  - `nipalsMCIA::nipals_multiblock`: MultiAssayExperiment input.
  - `RGCCA::rgcca` blocks: samples × features (momix transposes).
  - `InterSIM` output: samples × features.

**Source:** Anagho-Mattanovich2026-ju p.4, p.6–7; MOFA2, mixOmics, r.jive, NEMO, IntNMF source (pkg docs, verified 2026-12-10); Cantini2021-zy p.10; momix scripts/runfactorization.R; pkg docs omicade4 (bioc devel R/mcia.R, man/mcia.Rd), InterSIM (CRAN source R/InterSIM.R) (verified 2026-12-11)
