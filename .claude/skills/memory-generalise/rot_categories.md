# Rot categories

Rot = text in shared (non-project) memory that is true only for one user's data, processing or study, so it is useless or misleading for anyone else. Categories, never tokens: tokens are discovered fresh each run and confirmed by the user, never stored here.

Passed verbatim as `args.rot` to the memory-generalise, memory-refine and lit-harvest workflows. `scripts/scan_rot.py` implements the regex-checkable ones (marked *).

1. **Custom identifiers.** Column, field, assay, object or variable names a user invented (e.g. `<id_col>`, `<derived_score_col>`, `<assay_name>`). Test: not an exported object, function or argument of an installed package, and not defined by a vendor/reference source in `literature/` or a package doc.
2. **Factor levels + labels.** Timepoint, arm, group, case/control, site or batch labels and their renames (e.g. `<baseline_level>`, `<arm_label>`).
3. **Project / study identifiers (\*).** Project IDs, bundle or dataset names, study acronyms, cohort sizes (`n = <N>` tied to one dataset), internal tool names.
4. **Paths + file names (\*).** Absolute or home paths, data/result file names, script numbers, directory layouts of one project.
5. **Outside-source pointers.** References to style guides, repos, people or documents that are not in the tool or `literature/`: the rule may stay, the pointer goes.
6. **Study-bound phrasing (\*).** "previously reproduced for…", "the study's…", "in this script", "our cohort", "for this project", "confirm from study data" when it ties a general fact to one run.
7. **Personal code as canon (\*).** One user's code marked canonical / "use verbatim" in a shared atom; keep the decision, not the snippet, unless the code IS the transferable decision.
8. **Analysis-named atoms.** Slug, title or description naming one specific analysis instead of the transferable lesson (e.g. `<platform>_<one_analysis>_rationale` → `<general_practice>`).
9. **One-run numbers as general.** Hit counts, correlations, speedups, validation tallies from one run stated as expected behaviour. Keep only as a labelled illustrative magnitude ("e.g. ~2×"), or drop if it adds nothing.
10. **Internal data as evidence.** A check on one user's dataset cited like a literature source (dated "internal project" lines, "validated on…"). Relabel as observation/inference without the dataset; user-ruling stamps stay.
11. **Study-inviting comments + misplaced preferences.** `<!-- improve -->` comments asking for one cohort's/study's details, and personal preferences living outside `style/`. Drop or neutralise the comment; state the preference neutrally or point to its style atom.

## Not rot (keep)
-   Public platform/vendor facts with evidence: package reference tables, vendor biomarker definitions, published gene sets, documented panel differences. Evidence = package doc / installed namespace, citekey in `literature/`, or vendor URL.
-   Package names and their API (functions, arguments, defaults, output components) for any public package (CRAN, Bioconductor, GitHub), installed or not: packages are installable, so naming them is portable.
-   A name that looks like a re-cased or near-miss package export: check the package (CRAN, Bioconductor or GitHub) before calling it rot; if it exists, keep it, and write the exact exported name.
-   Personal preferences in `style/` (they describe the user on purpose); only their example tokens are rot.
-   Anything under `projects/` (project facts live there by design).

## Rewrite moves
-   Identifier/label → placeholder in angle brackets naming its role (`<subject_key>`, `<baseline_level>`, `<label_column>`), or drop if the sentence still holds without it.
-   Study analysis with a lesson → state the general practice + why; rename slug to the practice; merge into an existing general atom if it duplicates.
-   Pure provenance → drop.
-   Outside-source pointer → drop pointer, keep rule.
-   Never drop a Why / How-to-apply / caveat / threshold / statistical reason: generalise its wording instead.
