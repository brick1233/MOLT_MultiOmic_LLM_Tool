---
name: mogat_preprocessing
description: MOGAT per-omic preprocessing - expression filters, DESeq2 adj p<=0.01, Boruta, z-scoring, WGCNA eigengenes, CNTools; duplicate-sample merging; complete-case intersection; class balance; selection-leakage caveat
metadata:
  type: stat-fact
---

TCGA-BRCA (GDC, accessed 2022-12-16):
- mRNA (EXP): 19,962 → FPKM >= 1 in >= 15% samples (13,503; threshold from SUPREME) → DESeq2 adj p <= 0.01 (5343, "cleaned") → Boruta → 1000.
- lncRNA (LNC): 16,901 → same filter + DESeq2 → 3398 → Boruta → 500.
- miRNA (MIR): 1881 → RPM >= 1 in >= 30% samples (393) → DESeq2 adj p <= 0.01 (306); no Boruta (already low-dim).
- Methylation (MET): HM27 + HM450 merged on shared probes → 25,978 probes → Boruta → 1000.
- CNA: segment means (log2(CN/2)) → gene-centric via CNTools → 28,918 → Boruta → 500.
- Mutation (MUT): binary gene x sample, 16,662 → Boruta → 200.
- Co-expression (COE): WGCNA, soft-threshold beta=4 (scale-free R^2 >= 0.90, beta 1–30), TOM dissimilarity, average-linkage, dynamic tree cut → 40 module eigengenes.
- Clinical (CLI): age, race, neoplasm status, stage, menopause, ER, PR, HER2; one-hot except age → 31.
- Total node features 3577.
METABRIC (cBioPortal; already gene matrices): CLI 14, CNA 22,544 → 1003, COE 49 (beta=6), EXP 24,368 → 1048, MET 13,188 → 1058, MUT 173. Total 3345.
Normalization: z-score CNA, EXP, LNC, MIR, MET. CLI (one-hot), COE (eigengenes), MUT (binary) not normalized.
Why Boruta: features >> samples (~80K vs 920) → noise/overfitting.

Duplicates (TCGA; e.g. patient TCGA-A7-A0DB had 3 samples): continuous omics (mRNA, miRNA, COE, MET, CNA) averaged per feature; binary mutation combined by Boolean OR.
Across-omics missing: complete-case intersection → 920 TCGA (of ~970–1100 per omic), 1372 METABRIC (of 1418–2509). Union rejected (patients would lack omics). Loses data; selection bias possible (authors frame intersection as avoiding bias).
Within-omic missing (dropout zeros vs true zeros): out of scope; MOGONET and SUPREME also ignore.
Class balance TCGA (n=920): Basal 158 (17.24%), HER2 73 (8.02%), LumA 467 (50.65%), LumB 188 (20.39%), Normal-like 34 (3.68%). METABRIC (n=1372): Basal 218, HER2 181, LumA 500, LumB 335, Normal-like 138. Smallest class n=34 even at n=920 → macro-F1 unstable (TCGA macro-F1 SD up to 0.088).

Caveats: DESeq2 contrast not stated (UNVERIFIED which groups). DESeq2 on FPKM non-standard (DESeq2 expects counts). Boruta/DE apparently run on full cohort with labels before train/test split → possible selection leakage, optimistic metrics (not addressed in paper).

**Source:** Tanvir2024-oq p.9-12, Tables 3-4
