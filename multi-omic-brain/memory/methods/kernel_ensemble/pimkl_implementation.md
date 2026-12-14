---
name: pimkl_implementation
description: PIMKL setup — Python script 0.1.1; inputs = blocks + interaction network + pathway DB; benchmark used full-block kernels, all-pairs network, regularization default 0.5
metadata:
  type: stat-fact
---

- Implementation: Python script (0.1.1) (PIMKL, Manica et al.; repo not given in paper).
- Inputs: block matrices + interaction network + pathway database (feature sets). Without priors: kernels on full datasets.
- Benchmark settings (Novoloaca): full-block kernels (to match dataset-level work of other methods); all features within a modality connected pairwise in interaction network; regularization parameter left at default 0.5. Note: this full-block setup is the configuration authors warn against for sparse signal ([[pimkl_use_case]]).

**Source:** Novoloaca2024-mq p.3, p.6
