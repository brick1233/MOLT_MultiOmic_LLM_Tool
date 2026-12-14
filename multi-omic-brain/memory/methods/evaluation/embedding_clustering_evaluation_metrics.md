---
name: embedding_clustering_evaluation_metrics
description: Evaluating fused embeddings / clusterings - Jaccard (external), C-index, silhouette, Davies-Bouldin (internal), per-dimension Cox survival association, clinical selectivity score, rank-based unified score; definitions, directions, R calls
metadata:
  type: stat-fact
---

Use: compare integration methods that output a low-dim embedding (MOFA factors, AE/VAE latents, sGCCA components) when labels are absent or partial. Leng2022-ql protocol follows Cantini 2021 (protocol steps → [[jdr_factor_evaluation_protocol]]); this atom holds the metric definitions + R calls.

Metrics:
- Jaccard index (JI), external, needs ground truth. Range [0,1], higher = better.
  - Leng defines it as set |A∩B|/|A∪B|; how clusters are matched to classes is not stated.
  - Pair-counting Jaccard in R: clusterCrit::extCriteria(part1, part2, "Jaccard"). Equivalence to Leng's version unverified.
- C-index (clustering, Hubert-Levin), internal, range [0,1], lower = better. NOT Harrell's survival C-index (higher = better); keep the names distinct in reports.
  - C = (S_W − S_min)/(S_max − S_min).
  - S_W = sum of the N_W within-cluster pair distances; S_min / S_max = sum of the N_W smallest / largest of all N(N−1)/2 pair distances.
- Silhouette, internal, range [−1,1], higher = better; negative = poor.
  - Per sample: (b − a)/max(a,b), with a = mean distance to own cluster and b = mean distance to nearest other cluster. Averaged over samples.
- Davies-Bouldin, internal, range [0,∞), lower = better.
  - Mean over clusters of max_j (s_i + s_j)/d_ij; s = mean distance to centroid, d = distance between centroids.
- Survival association: Cox PH per embedding dimension, Bonferroni-corrected p < 0.05. Score = number of survival-associated dims; more = better.
- Clinical selectivity S = (N_c + N_f)/(2L), range [0,1]. N_c = annotations associated with ≥1 dim; N_f = dims associated with ≥1 annotation; L = total associations.
  - S = 1 when each dim maps to exactly one annotation; 0 when all dims map to all annotations. Rewards one-to-one, interpretable dims. Leng's cross-method average 0.49 on TCGA.
- Unified score (Synapse challenge rank aggregation): per metric U = −ln(r/(N+1)), with r = method rank (direction-aware) and N = number of methods. Summed over metrics, averaged over scenarios; higher = better.

Caveats:
- Internal indices favour compact, spherical, k-means-like clusters.
- Embeddings differ in scale and dimension across methods, so internal indices are not strictly comparable. Consider scaling embeddings first (inference; Leng does not state any scaling).
- Good clustering scores and high selectivity/survival association disagreed in Leng (SVAE) → report both.
- Survival association is strongly cohort-dependent.

R steps:
1. `emb` = samples × dims matrix of the fused embedding. **Modifiable:** latent dim (Leng: 10 for cancer).
2. `for k in 2:6`: `km <- stats::kmeans(emb, centers = k, nstart = 25)`. Defaults: iter.max = 10, nstart = 1, algorithm "Hartigan-Wong". Leng ran k-means >1000 times; whether as restarts or repeats is not stated. **Modifiable:** k range, nstart.
3. Silhouette: `sil <- cluster::silhouette(km$cluster, dist(emb)); mean(sil[, "sil_width"])`. Arguments: x = integer cluster vector, dist (or dmatrix).
4. C-index, DB and silhouette together: `clusterCrit::intCriteria(traj = as.matrix(emb), part = as.integer(km$cluster), crit = c("C_index", "Davies_Bouldin", "Silhouette"))`. The partition must have no empty clusters. clusterCrit is not installed (CRAN 1.3.0); signature checked from CRAN docs; whether traj must be double storage is unverified.
5. Survival: for each dim j, `survival::coxph(Surv(time, status) ~ emb[, j])` → Wald/LRT p. Then `p.adjust(p, method = "bonferroni") < 0.05`. Coxph ties default "efron". Leng implies univariate per dim (unverified). **Modifiable:** covariate adjustment, FDR instead of Bonferroni.
6. Clinical: `kruskal.test` / `wilcox.test` per dim × annotation (annotation choice → [[jdr_factor_evaluation_protocol]]) → association matrix → selectivity formula (write a helper; no package function known). **Modifiable:** p cutoff (Leng does not state one).
7. Cross-method ranking: rank per metric, then U.

**Source:** Leng2022-ql p.6-8, p.13-16, p.26-29; pkg docs cluster 2.1.8.1, survival 3.8.3, stats (R 4.5) (verified 2026-12-11); clusterCrit 1.3.0 CRAN reference manual (docs only, not installed, verified 2026-12-11)
