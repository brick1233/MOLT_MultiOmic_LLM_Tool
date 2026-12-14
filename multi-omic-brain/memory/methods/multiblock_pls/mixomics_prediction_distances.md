---
name: mixomics_prediction_distances
description: mixOmics class-prediction distances (max.dist, centroids.dist, mahalanobis.dist) — what each is computed on, assumptions, when each wins, prediction-area plot; applies to all supervised (mint/block)(s)PLS-DA models
metadata:
  type: stat-fact
---

- Supervised models dummy-code Y (N × K indicator matrix), fit PLS, then `predict()` gives H predicted scores + K predicted dummy values per new sample. The class comes from a distance; all distances use all H components of the model.
- `max.dist`: applied to predicted dummy values → class with the largest value. Best when predictions sit near 0/1 (single-omics, easy problems).
- `centroids.dist`: applied to the H predicted scores; one centroid per class from training components; class = nearest centroid by Euclidean distance. Assumes a spherical class distribution.
- `mahalanobis.dist`: same centroids, Mahalanobis distance → suits ellipsoidal classes.
- Centroid-based distances suit complex problems where samples should be compared in the multi-dimensional component space. For N-integration (DIABLO) centroids and especially Mahalanobis were more accurate than max (Rohart2017-eg). DIABLO block voting → [[diablo_prediction]].
- Choose by CV: `perf()` / `predict()` default `dist = "all"`; tune.* default `dist = "max.dist"` → set explicitly ([[mixomics_parameter_tuning]]). **Modifiable:** dist.
- Prediction-area plot (shows how the distance partitions the component space): `plotIndiv(model, background = background.predict(model, comp.predicted = 2, dist = "centroids.dist"))`; `background.predict(object, comp.predicted = 1, dist = "max.dist", xlim = NULL, ylim = NULL, resolution = 100)` (pkg docs mixOmics 6.34.0).
- Distances = implicit fixed cutoff → AUC on dummy values is only a complement ([[mixomics_performance_assessment]]).

**Source:** Rohart2017-eg p.5-7 (Fig 2 p.7); pkg docs mixOmics 6.34.0 (verified 2026-12-11)
