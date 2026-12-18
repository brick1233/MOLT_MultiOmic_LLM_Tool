---
name: somascan_somamodules_gene_sets
description: SomaScan enrichment rule — Candia's published SomaModules = preferred gene sets for somamers, don't rebuild; generic KEGG/Reactome/GO via multiGSEA/fgsea acceptable only for informal exploratory passes
metadata:
  type: rule
  kind: data_practice
---

SomaScan somamer enrichment: SomaModules (Candia et al.) = preferred gene sets. Use the modules Candia built (generally accepted as good); don't rebuild. Rebuild only if needed (e.g. new panel/version) → build code https://osf.io/wemcs/overview; script list + inputs → [[somamodules_implementation]] step 9.
Acceptable to skip SomaModules only in informal, exploratory analysis → generic pathway DBs (KEGG/Reactome/GO via multiGSEA/fgsea), labelled exploratory. Any formal analysis → SomaModules.
Citation: Candia2025-ki (J Proteome Res 2025;24:4391-4402, doi 10.1021/acs.jproteome.4c01114). Sets keyed by SomaScan SeqId, not gene symbol. Builds (v2024.1 = paper, v2025.1, MitoCarta3.0), hyphen vs `_u` SeqId files, `_dict.txt` → [[somamodules_implementation]]. **Modifiable:** build — log choice + SeqId form. When/limits → [[somamodules_use_case]].

**Why:** user ruling 2026-12-13: SomaModules really the preferred gene sets for somamers; generic sets tolerated only because informal exploratory passes need not be strictly formal.
<!-- improve: add your own language or context here -->
**How to apply:** SomaScan enrichment → state formal vs exploratory. Default = Candia's SomaModules; exploratory multiGSEA/fgsea on KEGG/Reactome OK, note SomaModules as required follow-up before claims. Method choice → [[multigsea_use_case]].
<!-- improve: your shorthand or trigger condition -->

**Source:** user ruling 2026-12-13; Candia2025-ki p.2-3, p.5, p.7; OSF listing osf.io/wemcs (verified 2026-12-13)
