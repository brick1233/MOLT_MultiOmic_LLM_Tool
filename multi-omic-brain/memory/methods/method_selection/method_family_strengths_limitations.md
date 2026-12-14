---
name: method_family_strengths_limitations
description: Classification axes for integration methods (application, strategy, methodology) + Baiao Table 1 — six method families (correlation, MF, probabilistic, MKL, network, deep generative) with strengths, limits, typical uses
metadata:
  type: stat-fact
---

Classification axes (Novoloaca2024-mq):
- Application: unsupervised vs supervised; supervised split into predictive vs explanatory.
- Strategy: early / intermediate / late → [[early_intermediate_late_integration]].
- Methodology. Family lists differ by source (kept both): Novoloaca2024-mq — matrix factorization, Bayesian, multiple kernel learning, ensemble learning, deep learning, network-based. Baiao2025-kl — table below.
- Goals served: patient stratification/subtyping; clinical outcome prediction (survival, drug response); molecular mechanisms across layers; biomarkers, drug targets.
- Causal angle: test known relations with prior knowledge (COSMOS-type, [[prior_knowledge_network_integration_vs_statistical]]) or infer stable relations across conditions without priors (Meinshausen 2016).

Baiao2025-kl Table 1:
| Family | Strengths | Limitations | Typical use |
|---|---|---|---|
| Correlation/covariance (CCA, PLS, sGCCA, DIABLO) | captures cross-omic correlation/covariance, interpretable, sparse/regularised extensions | linear only; typically needs matched samples | subtyping, co-regulated modules |
| Matrix factorisation (JIVE, NMF family) | efficient dim. reduction, shared + omic-specific factors, interpretable, scalable | assumes linearity; no explicit uncertainty/noise model | subtyping, shared patterns, biomarkers |
| Probabilistic (iCluster, MOFA) | dim. reduction + uncertainty in latent factors, probabilistic inference | computationally intensive, careful tuning, strong model assumptions | subtyping, latent factor discovery, biomarkers |
| Multiple kernel learning | nonlinear relations, suits heterogeneous data types | sensitive to kernel choice/params, limited interpretability | subtyping, patient similarity |
| Network-based (SNF, NEMO) | sample/omics relations as networks, typically robust to missing data | sensitive to similarity metric, may need extensive tuning | subtyping, patient similarity, regulatory mechanisms |
| Deep generative (VAE etc.) | complex nonlinear patterns, flexible architectures, supports missing data + denoising | high compute, limited interpretability, needs large data | high-dim integration, augmentation/imputation, subtyping, biomarkers |

Classical vs deep trade-off → [[deep_vs_classical_tradeoffs]]. Data demands per family → [[preprocessing_requirements_by_family]]. Within mixOmics → [[mixomics_method_selection]].

**Source:** Novoloaca2024-mq p.1; Baiao2025-kl p.1-3 (Table 1)
