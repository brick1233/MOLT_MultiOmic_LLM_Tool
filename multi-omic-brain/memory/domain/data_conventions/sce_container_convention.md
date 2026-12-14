---
name: sce_container_convention
description: SingleCellExperiment = container for any omics matrix (not just single-cell), features × samples; assay/colData/rowData accessors; extract colData/rowData as data.frame, modify, reassign; sce[features, samples] with dim() before/after; DGEList for bulk RNA-seq DE
metadata:
  type: general-fact
---

Use **SCE** for any omics matrix — counts, metabolites, proteins — even when data not single-cell. One consistent structure across analysis types.

| Accessor | Holds |
|---|---|
| `counts(sce)` / `assay(sce, "name")` | data matrix, features × samples |
| `colData(sce)` | sample metadata |
| `rowData(sce)` | feature annotation |

Bulk RNA-seq DE → `DGEList` (`edgeR`) as working object after packaging; limma/edgeR workflow requires it ([[limma_implementation]]).

Metadata manipulation: pull out as plain data frame, modify, re-assign back:

```r
dat  <- colData(sce) %>% as.data.frame()
mets <- rowData(sce) %>% as.data.frame()
```

Join-and-reassign with rownames restore → [[convention_coldata_leftjoin_subject_id]]; new derived rowData rows → [[sce_rowdata_signature_row_template]].

Subsetting, standard Bioconductor order — rows = features, columns = samples:

```r
sce <- sce[feature_selector, sample_selector]
```

Always `dim(sce)` before and after; silently transposed subset = easy mistake ([[style_defensive_checks]]). mixOmics/MOFA inputs are the transpose → [[mofa_diablo_matrix_orientation]].

Persisting objects → `.RDS` per [[style_output_conventions]]; analyzr `save()`/`.RData` step files + `readr::write_csv()` export rule not adopted (user rule wins).

**Why:** one container keeps assays, sample and feature annotation aligned through subsetting; accessor-based extract/reassign avoids desyncing metadata from the matrix.
<!-- improve: add your own language or context here; note assay-naming conventions (logcounts, zero_scaled, cleaned) if you want them in one place -->
