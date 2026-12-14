---
name: late_integration_block_ablation
description: Block ablation for stacked late integration — iteratively remove most (or least) important block, retrain meta-learner, track performance and re-weighted block coefficients; measures redundancy, informs assay-cost trade-offs
metadata:
  type: stat-fact
---

- Procedure (Fawcett & Hoos 2016 ablation, applied by Ghaemi2019-nb): rank blocks by stack weight; iteratively remove most important block (forward) or least important (reverse); RETRAIN stack each iteration; record performance + new coefficients.
- Read-out: remaining blocks re-weighted to partly compensate (Ghaemi: immune block weight rose after removing proteomics + metabolomics); reverse order → minimal performance loss while top block kept.
- Use: quantify block redundancy; choose cheaper assay subsets in resource-limited settings (replace expensive assay by 2 cheaper ones).
- Must run inside same grouped CV as main model, else ablation performance optimistic (inference). Fixed-model leave-one-omic-out without retraining (MOGAT style, [[mogat_benchmark_results]]) answers different question (reliance, not replaceability).

**Source:** Ghaemi2019-nb p.5, p.6, p.7
