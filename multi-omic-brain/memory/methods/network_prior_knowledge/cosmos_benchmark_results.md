---
name: cosmos_benchmark_results
description: COSMOS validation — co-regulation TPR vs random incl. layer hiding, PKN edge-shuffling robustness, CPTAC ccRCC replication, fluxomics consistency, known ccRCC signatures
metadata:
  type: stat-fact
---

Co-regulation validation:
- Idea: nodes sharing a parent in COSMOS network should be co-regulated → single-sample activities correlated (z-scored features → viper; correlation method not stated; tumor samples only).
- Ground truth: |r| above threshold swept 0→1 step 0.01; TP = predicted co-regulation w/ |r| > threshold; compare TPR to random baseline (correlations can be spurious → many FPs).
- Full COSMOS TPR 0.55→0 (n = 269 pairs), consistently > random. TFs hidden: max TPR 0.62 (n = 21 only). Kinases/phosphatases hidden: max TPR 0.58 (n = 228).
- Network size: 367 edges full vs 294 (kinases hidden) vs 135 (TFs hidden); edge/node 1.67 vs 1.54 vs 1.19.
- Conclusion: robust to dropping one layer for signaling–metabolism links; more layers → more hypotheses, not better precision; low n → inconclusive.
- 367 edges here ≠ 449 of main merged network (p.5); unexplained in paper, possibly different run/forward-only. UNVERIFIED.
- Biological sanity: known ccRCC signatures recovered (HIF1A, EPAS1, STAT1/2, MYC, CDK2/7 up; HNF4A down); top network ORA = IFNγ response.
PKN perturbation (shuffle 2, 10, 20, 30, 40, 50% edges, independent shuffles, same params):
- Forward: median |edge-weight diff| vs original = 10, 14, 23, 50, 28, 35 (non-monotonic). At 2%: 4% of edges flipped (0 vs 100 weight).
- Backward (mostly single solution): % edges w/ zero weight diff = 61, 31, 18, 12, 8, 8%.
- Solution sizes similar across PKNs (min 142, max 342, mean 263, SD 63 edges); optimization consistently excludes common set covering vast majority of > 56,000-edge network.
Replication: CPTAC ccRCC (Clark 2020; 110 tumor, 75 healthy; RNA + phospho) → 480-edge network; top hallmarks consistent w/ own cohort (PI3K-AKT-MTOR, G2M checkpoint, TNFA via NFKB, IFNγ response, WNT β-catenin, IL6-JAK-STAT3; P < 0.02).
Fluxomics (Katzir 2019 MCF7, glutamine deprivation): TCA/glycolysis/PPP predicted down, HIF1A master regulator of glycolysis — consistent w/ original study.

**Source:** Dugourd2021-oo p.3, 5–7, 14
