---
name: gat_framework
description: Graph attention layer math (as used in MOGAT) - LeakyReLU(0.2) attention over neighbours, softmax-normalized, weighted sum of projected features; GAT vs GCN
metadata:
  type: stat-fact
---

Per target node i, neighbour j ∈ N_i, m input features, embedding size p:
- c_ij = LeakyReLU( a^T [W x_i || W x_j] ), W ∈ R^(p x m), a ∈ R^(2p x 1), shared across nodes; || = concatenation.
- alpha_ij = softmax_j(c_ij) = exp(c_ij) / Σ_{k∈N_i} exp(c_ik).
- h_i = Σ_{j∈N_i} alpha_ij W x_j. (Tanvir2024-oq Eq.3 prints W x_i inside sum — typo; standard GAT uses x_j.)
- LeakyReLU negative slope 0.2 (Velickovic et al. GAT).
- Multi-head: K independent heads, outputs concatenated or averaged.

Learned: W (feature projection) and a (attention vector). Attention depends on node features → neighbour weights data-driven, not fixed by graph similarity values. Edge weights enter attention only if the layer is given an edge-feature projection (PyG `GATConv(edge_dim=...)`); otherwise graph is effectively unweighted (verified case: [[mogat_implementation]]).
vs GCN: GCN aggregates neighbours with fixed normalized-degree weights; GAT learns weights. Cost: more params, more compute.
Rationale example (authors): Basal patient with 5 neighbours, 2 Basal → should attend more to Basal ones.

**Source:** Tanvir2024-oq p.7, 13-14; PyG gat_conv.py L175-180, L395 (pkg source, verified 2026-12-10)
