---
name: pimkl_use_case
description: When PIMKL (Pathway-Induced MKL) — supervised, interpretable pathway-level integration; good when signal spread over many correlated features; poor when few discriminant features among noise
metadata:
  type: stat-fact
---

Supervised MKL; one kernel per feature set (pathway) per block, linearly combined; weights = pathway/block importance → interpretability. Uses prior knowledge (interaction network + pathway database); falls back to kernels on full blocks.
- Pick when: goal = mechanism (pathway importance); signal spread across many correlated, gene-set-like features. Best gain when fraction of signal features raised to 30%; strong on COVID19, near top on TCGA.
- Avoid when: few discriminant features among noise/confounders (no feature selection inside kernels → [[pimkl_framework]]). Lowest reference-sim MCC (tied netDx); degraded under high confounder overlap; performance tracks dimensionality (p×5 / p/5). Improved MCC at 1:7 imbalance in sims.
- Remedy: build kernels at pathway level as authors recommend, not whole blocks.
- Pathway/block weights: interpretability caveat → [[pimkl_framework]].
Cross-method MCC numbers → [[supervised_benchmark_verdict]].

**Source:** Novoloaca2024-mq p.3, p.6, p.8
