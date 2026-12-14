---
name: plsda_framework
description: PLS-DA = PLS with Y a dummy-coded categorical outcome, maximizing covariance between X components and class membership; sPLS-DA adds lasso on loadings (Lê Cao 2011)
metadata:
  type: stat-fact
---

- PLS-DA: special case of PLS ([[pls_framework]]) where Y = single categorical variable (dummy-coded classes); supervised, maximises covariance between X components and class membership.
- sPLS-DA: lasso penalisation on loading vectors → subset of key discriminative variables; handles multiclass.
- Multiblock generalisation = DIABLO ([[diablo_framework]]).
- Refs: Pérez-Enciso & Tenenhaus 2003 Hum Genet 112; Nguyen & Rocke 2002 Bioinformatics 18(1); Lê Cao, Boitard, Besse 2011 BMC Bioinformatics 12:253 (sPLS-DA); Fisher 1936 (LDA origin).

**Source:** mixomics.org/methods/spls-da/ (accessed 2026-12-10); Baiao2025-kl p.3
