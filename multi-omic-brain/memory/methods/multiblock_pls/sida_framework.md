---
name: sida_framework
description: SIDA objective — rho-weighted trace of LDA between-class covariance plus CCA cross-covariance, within-class constraint, block L1/L2 penalty, Lagrangian eigenvectors, prediction on concatenated latent variables
metadata:
  type: stat-fact
---

For K classes, 2 views: find A ∈ R^{p1 × (K-1)}, B ∈ R^{p2 × (K-1)} maximizing
rho * tr(A^T Sb1 A + B^T Sb2 B) + (1 - rho) * tr(A^T S12 B B^T S12^T A)
s.t. tr(A^T Sw1 A)/(K-1) = tr(B^T Sw2 B)/(K-1) = 1.
- Sbq / Swq = between / within class covariance of view q; S12 = cross-covariance between views; rho controls LDA vs CCA (default 0.5).
- LDA part: maximal between-class, minimal within-class separation; CCA part: maximal pairwise correlation between views.
- Eigenvectors estimated with Lagrangian multipliers; block L1/L2 (group) penalty on eigenvectors → variable selection. SIDANet puts network prior into same penalty.
- Prediction: new sample classified by similarity to training classes in latent space, using ALL latent variables concatenated across views (vs DIABLO per-block vote, [[diablo_prediction]]) → one reason it depends on largest views.
- Needs within-class covariance estimation → sensitive to small n and class imbalance.
- Linear.
- rho=1 → objective reduces to plain per-view LDA. rho=0 → reduces to CCA (squared-correlation form). This is why the authors chose this objective over decompositions of S12 into between- and within-class parts, which do not reduce this way (p.5). Authors fix rho=0.5 (p.10).
- Nonsparse solution: coupled generalized eigenproblems (Theorem 1) solved alternately (fix B, solve A; fix A, solve B). Needs S_w ≻ 0 (p.5-6).
- Sparse version (Dantzig-selector style, after Safo et al. 2018): minimize sum_i ||gamma_i||_2 (row-wise l1/l2) s.t. ||(eigensystem using the nonsparse solution) Gamma - Lambda Gamma||_inf <= tau_d. tau_d = sparsity tuning. Biconvex: convex in one view given the others, solved with off-the-shelf convex solver (CVXR in the R pkg). Gram-Schmidt orthogonalization after the solve. Initialized at per-view LDA solutions for faster convergence (p.7-8, p.10).
- Needs only covariance matrices (summary data) → usable when individual-level views cannot be shared (p.3, p.15).
- >2 views: extension in Supporting Information. Package weights the association term 2(1-rho)/(D(D-1)) summed over all view pairs (pkg source).
- Prediction detail (pkg `sidaclassify`): 'Joint' = concatenated per-view projections, nearest class centroid (Euclidean). No class probabilities.
- Limit: complete data only, no missing values (p.15).
- Covariates: add as an extra view with tau = 0, i.e. no sparsity, never dropped. They still shape the other views' directions through the cross-covariance (p.8 Remark 1). Package: `withCov=TRUE` sets the last view's Tau to 1e-4 (pkg source).
- SIDANet penalty per view: eta * sum_i ||(L_n Gamma)_i||_2 + (1-eta) * sum_i ||gamma_i||_2. L_n = normalized graph Laplacian of the prior variable-variable network (weighted, undirected). First term smooths so connected variables are selected or dropped together, with unequal coefficients allowed. Second term prunes weak nodes within the network (p.9).
- SIDANet limit: Laplacian smoothing pushes connected variables in the SAME direction. Connected variables with opposite-sign effects → may fail. Would need a sign-aware penalty, |beta_i| ≈ |beta_j| (p.15).

**Source:** Novoloaca2024-mq p.3, p.6; Safo2022-pf p.3, p.5-10, p.15; pkg docs SIDA 1.0 (GitHub source R/sidaclassify.R, R/myhelperfunctions.R incl. sidainner; verified 2026-12-11; package not installed)
