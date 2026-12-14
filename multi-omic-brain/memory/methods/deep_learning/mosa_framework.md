---
name: mosa_framework
description: Contrastive learning in multi-omic VAEs; MOSA - conditional MVAE, cosine margin contrastive loss, whole-omic dropout, 7+ omics augmentation in cancer cell lines; Con-AAE, CLCLSA
metadata:
  type: stat-fact
---

Contrastive learning: positive pairs pulled together, negatives pushed apart in latent.
MOSA (Cai 2024): conditional MVAE, latent concatenation; self-supervised contrastive loss (Eq.11): L = [m_pos − s_p]_+ + [s_n − m_neg]_+, s = cosine similarity of positive/negative pairs (positive = same tissue type); margins m_pos, m_neg tuned. Integrates >7 omics (CNV, proteomics, expression, methylation, metabolomics, drug response, CRISPR-Cas9). Whole-omic dropout layer masks entire omics during training → generalisation, handles missing omics, reduced complexity. Conditionals: cancer driver mutations concatenated. SHAP interpretation.
Use: synthetic data augmentation / imputation of cancer cell line multi-omics; biomarkers of drug/gene dependency.
Other contrastive: Con-AAE, CLCLSA (incomplete multi-omics).

**Source:** Baiao2025-kl p.10 (Table 2 p.7)
