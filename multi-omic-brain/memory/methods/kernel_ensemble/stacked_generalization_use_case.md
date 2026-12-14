---
name: stacked_generalization_use_case
description: When stacked generalization / super learner (late integration) — per-block base learners fused by meta-learner; average benchmark performance; sensitive to small n and imbalance; needs large n
metadata:
  type: stat-fact
---

Late-integration ensemble: one base classifier per block, predictions fused by meta-learner (general late fusion → [[ensemble_late_fusion]]).
- Benchmark: average performance; lower MCC than RF_Concat and RF_Max_Single_View in most scenarios — unexpected, since RF_Max_Single_View is special case (all weight on one block).
- Sensitive to small n (sharp drop at n/5) and imbalance (~0.1 drop at 1:7).
- Use when n large enough to fit meta level reliably (theory → [[stacked_generalization_framework]]).
Cross-method MCC numbers → [[supervised_benchmark_verdict]].
- Counter-evidence at small n (Ghaemi2019-nb): 7 blocks (cfRNA, plasma/serum Luminex, microbiome, CyTOF, metabolomics, SomaLogic), 17 subjects x 3 timepoints = 51 samples, continuous outcome (gestational age); per-block EN + EN meta-learner beat every single block under leave-one-subject-out CV. Differs from Novoloaca setting: regression, EN base learner, no null scenario reported.
- Stated rationale for two-layer late integration: blocks differing in size and modularity (#features, correlation structure) → stacking prevents high-dimensional blocks overwhelming final model; per-block predictive power reported separately.
- Block contribution (iterative block removal + meta-learner refit; redundancy, assay-cost trade-offs) → [[late_integration_block_ablation]].
- Recipe (glmnet, grouped folds) → [[stacked_elastic_net_implementation]].

**Source:** Novoloaca2024-mq p.4, p.6; Ghaemi2019-nb p.2, p.3, p.5, p.6, p.7
