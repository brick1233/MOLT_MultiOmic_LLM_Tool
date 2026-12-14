---
name: ffnn_moli
description: Feed-forward neural networks for multi-omics; MOLI per-omic subnetworks + concatenation, BCE + triplet loss, drug response
metadata:
  type: stat-fact
---

FFNN: fully connected layers; neuron = weighted sum + nonlinear activation; trained by backpropagation minimising loss. Many parameters, compute-heavy.
MOLI (Sharifi-Noghabi 2019): supervised; separate subnetwork per omic → features concatenated → classification network; loss = binary cross-entropy + triplet loss (pulls same-response samples together). Task: drug response prediction.
Other FFNN uses: drug synergy (DeepSynergy, MatchMaker), survival (SALMON), trajectory (scDART).
Benchmark of FFNN early vs late fusion (efNN DeepSynergy-style, lfNN MatchMaker-style) → [[dl_fusion_benchmark_leng2022]].

**Source:** Baiao2025-kl p.5
