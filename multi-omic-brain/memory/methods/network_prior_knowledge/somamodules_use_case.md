---
name: somamodules_use_case
description: When to use SomaModules — SomaScan-specific SeqId gene sets (MSigDB/MitoCarta translated to SOMAmers + intracorrelated child modules) for ORA/FCS enrichment of per-SOMAmer results; 7K/11K, plasma-derived; not other platforms, topology or de novo modules
metadata:
  type: stat-fact
---

Question answered: which annotated pathways/gene sets are enriched in a per-SOMAmer result (DE logFC + p, association p with an outcome), using sets adapted to the SomaScan platform rather than transcriptome-derived ones. User rule: SomaModules are the default for formal SomaScan enrichment → [[somascan_somamodules_gene_sets]].
Why not plain MSigDB on proteomics (paper's argument, p.2):
- mRNA→protein: post-transcriptional control (decay, stress granules, translation efficiency) → transcript and protein levels weakly or even negatively correlated for many genes.
- Platform sampling bias: uneven gene-ontology coverage and detection reliability.
- Platform disagreement: SomaScan vs Olink/MS/immunoassays show weak or non-significant correlations for a sizable share of targets. SOMAmers bind native folded proteins → proteoform sensitivity. Preanalytics (storage, freeze-thaw, hemolysis) affect assays differently.
Pick when:
- SomaScan data, 11K (build platform) or 7K. The paper applied 11K-built sets to 7K data (p.7). Members outside the measured universe are removed before GSEA (p.5).
- Any non-topology tool: ORA, FCS (GSEA, fgsea, camera, ...), IPA, g:Profiler (p.2, p.9). Sets are plain .gmt lists.
- Custom or other annotation sources: the framework also rebuilds from user gene sets (MitoCarta3.0 shown) (p.5).
Repository contents: MSigDB build = 41,705 sets (27,342 SeqId-translated parents with ≥10 SOMAmers + 14,363 child SomaModules), 10-1697 SOMAmers per set. MitoCarta build = 80 sets, 10-317 SOMAmers (p.4, p.9). Parents and children ship together → choose parents only, children only, or both ([[somamodules_implementation]]).
Not for / limits:
- Other platforms (Olink, targeted MS): not built. Authors say the procedure could transfer (p.9).
- Topology-based pathway methods (p.9). De novo modules: the top-down design only splits annotated sets (p.4).
- Tissue: modules built on plasma (BLSA 11K, p.2-3). The CSF AD example had few significant pathways (p.8). Fit outside plasma is untested.
- Disease-subtype biology: references come from a general aging cohort. Disease-specific references may be needed (paper example COVID-19 Disease Map) (p.4-5).
- Gene-set overlap/redundancy (Reactome, GO hierarchy) is unaddressed (p.5). Parent-child overlap adds to it (inference).
Alternatives: SeqId-translated originals only (parent `.0` sets); WGCNA submodules of a parent set (similar result in paper's example, p.4) → [[somamodules_framework]]; generic gene-ID DBs via multiGSEA (exploratory only per user rule) → [[multigsea_use_case]]; correlation-aware competitive test → [[limma_gene_set_testing]]; factor/component enrichment → [[factor_component_pathway_enrichment]].
**Source:** Candia2025-ki p.2-5, p.7-9
