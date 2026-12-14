---
name: supreme_framework
description: SUPREME - GCN per patient-similarity graph on 7 datatypes, embeddings + node features into MLP; MOGAT is essentially SUPREME with GAT; strongest comparator in MOGAT benchmark
metadata:
  type: stat-fact
---

Kesimoglu & Bozdag 2023 NAR Genom Bioinform. Breast cancer subtypes. 7 datatypes (mRNA, miRNA, methylation, SNV, CNA, co-expression eigengenes, clinical) used for both network construction and node features. GCN embeddings combined with node features → MLP classifier.
MOGAT = essentially SUPREME with GATConv replacing GCN, plus lncRNA (repo structure mirrors SUPREME (repo)); MOGAT's FPKM >= 1 in >= 15% samples filter taken from SUPREME. Benchmark scores vs MOGAT: [[mogat_benchmark_results]] (METABRIC only 0.012 macro-F1 below MOGAT).

**Source:** Tanvir2024-oq p.2, 4, 10
