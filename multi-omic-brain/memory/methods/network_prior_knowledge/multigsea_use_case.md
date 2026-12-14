---
name: multigsea_use_case
description: When to pick multiGSEA: per-layer prerank GSEA (transcriptome/proteome/metabolome) on DE results + per-pathway p-value combination across layers; vs PaintOmics/IMPaLA; not for sample-level integration
metadata:
  type: stat-fact
---

Question answered: which pathways respond to a contrast (treatment/disease vs control), with evidence pooled across omics layers. Result is per pathway and per contrast (one combined p per pathway); no sample-level factors, no prediction.
Pick when:
- Each layer already has a per-feature DE result (logFC + p) for the same contrast. Layers need not share samples, since only p-values are combined (inference).
- Layers = transcriptome, proteome and/or metabolome (1, 2 or all 3); 11 organisms (human, mouse, rat, ...).
- Want several curated pathway DBs + built-in ID mapping (genes: Entrez/UniProt/Symbol/RefSeq/Ensembl; metabolites: HMDB/ChEBI/KEGG/CAS/PubChem/Comptox).
Why GSEA, not ORA: in the enrichment benchmark the paper cites (ref [5]), GSEA had decent rank/p-based quality and was the only method with no false predictions. Fisher's-exact ORA (used by PaintOmics) is prone to false positives.
Alternatives (paper's view, 2020): PaintOmics = many layers but KEGG only + Fisher's exact test. IMPaLA = many DBs but only 2 layers (transcriptome+metabolome or proteome+metabolome), human only.
Not for:
- Layers without pathway membership (PRS, clinical, unidentified metabolite features).
- Mechanistic cross-layer links: layers are enriched independently and linked only by p-value combination → [[prior_knowledge_network_integration_vs_statistical]], [[cosmos_use_case]].
- Regulator activity: multiGSEA tests pathway membership. Activity-based (footprint) alternative → [[footprint_activity_inference]].
multiGSEA vs fgsea directly (user ruling 2026-12-13):
- fgsea preferred by default: `minSize`, `maxSize`, `nPermSimple`, `scoreType` etc. settable; multiGSEA passes only `eps` → size filters need pre-pruned pathway lists ([[multigsea_implementation]]).
- multiGSEA worth it when metabolomics is a layer: built-in metabolite ID mapping + pathway sets with gene AND metabolite members + cross-layer p combination.
- SomaScan proteome layer: gene sets = SomaModules (Candia2025-ki), not graphite DBs; SeqId keys + own set names → no cross-layer combination (mechanics → [[multigsea_implementation]]). Rule → [[somascan_somamodules_gene_sets]]; when/limits → [[somamodules_use_case]]; files + R steps → [[somamodules_implementation]]; construction + evidence → [[somamodules_framework]].
Post-hoc use on MOFA/DIABLO outputs → [[factor_component_pathway_enrichment]]. Steps → [[multigsea_implementation]]; statistics → [[multigsea_framework]].

**Source:** Canzler2020-vj p.1–3, p.11; user ruling 2026-12-13; Candia2025-ki p.2, p.5
