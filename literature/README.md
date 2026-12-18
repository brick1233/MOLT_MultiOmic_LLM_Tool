# Literature — multi-omic methods sources

Sources atomized 2026-12-10 into `multi-omic-brain/memory/methods/`. One file per source in `summaries/` (citation, DOI, abstract verbatim, relevance, code/data availability); PDFs in `pdfs/`. Further reading: [further_reading.md](further_reading.md).

| citekey | citation | type | Paperpile folder | PDF | atom folders fed |
|---|---|---|---|---|---|
| [Novoloaca2024-mq](summaries/Novoloaca2024-mq.md) | Novoloaca et al. 2024, Brief. Bioinform. 25(4):bbae331 — supervised integrative classification benchmark | review | MultiOmics_Methods/Reviews | local `pdfs/` + Paperpile | method_selection, multiblock_pls, kernel_ensemble, evaluation, preprocessing |
| [Baiao2025-kl](summaries/Baiao2025-kl.md) | Baião et al. 2025, Brief. Bioinform. 26(4):bbaf355 — classical statistical to deep generative integration | review | MultiOmics_Methods/Reviews | local `pdfs/` + Paperpile | all folders; mainly deep_learning, matrix_factorization, method_selection |
| [Singh2019-wx](summaries/Singh2019-wx.md) | Singh et al. 2019, Bioinformatics 35(17):3055–3062 — DIABLO (+ 37 pp supplement) | method | MultiOmics_Methods | local `pdfs/` (main + supplement `s5`) + Paperpile | multiblock_pls, method_selection, evaluation |
| [Anagho-Mattanovich2026-ju](summaries/Anagho-Mattanovich2026-ju.md) | Anagho-Mattanovich et al. 2026, STAR Protoc. — MOFA + DIABLO protocol (inline R code) | protocol | MultiOmics_Methods | local `pdfs/` + Paperpile | preprocessing, matrix_factorization, multiblock_pls, method_selection, network_prior_knowledge |
| [Dugourd2021-oo](summaries/Dugourd2021-oo.md) | Dugourd et al. 2021, Mol. Syst. Biol. — COSMOS causal prior-knowledge integration | method | MultiOmics_Methods | local `pdfs/` + Paperpile | network_prior_knowledge, evaluation, method_selection |
| [Tanvir2024-oq](summaries/Tanvir2024-oq.md) | Tanvir et al. 2024, Int. J. Mol. Sci. 25(5):2788 — MOGAT graph attention nets | method | MultiOmics_Methods | local `pdfs/` + Paperpile | deep_learning, evaluation, method_selection |
| [mixomics_selecting_your_method](summaries/mixomics_selecting_your_method.md) | mixOmics team, "Selecting your method", mixomics.org (accessed 2026-12-10) + 11 linked method pages | web | — | — (web pages) | method_selection, multiblock_pls, preprocessing, evaluation |

Supplements not attached in Paperpile (not read): Novoloaca2024-mq supp, Dugourd2021-oo Appendix + Datasets EV1–EV5.

## Batch 2 (2026-12-11)

Atomized via WF2 `lit-atomize` (1 agent per paper, full text via Paperpile `get_text_content`, per-folder adversarial verify). Paperpile folder for all: MultiOmics_ClaudeRequest. Supplements not attached → not read, except Mariette2018-lf (supplement read; main article now also in `pdfs/`).

| citekey | topic | PDF | atom folders fed |
|---|---|---|---|
| [Song2020-wr](summaries/Song2020-wr.md) | integrative imputation review | local `pdfs/` + Paperpile | preprocessing, method_selection, multiblock_pls, matrix_factorization, deep_learning, evaluation |
| [Pai2019-ba](summaries/Pai2019-ba.md) | netDx patient similarity networks | local `pdfs/` + Paperpile | kernel_ensemble |
| [Argelaguet2018-to](summaries/Argelaguet2018-to.md) | MOFA | local `pdfs/` + Paperpile | matrix_factorization, evaluation |
| [Argelaguet2020-gn](summaries/Argelaguet2020-gn.md) | MOFA+ / MOFA2 | local `pdfs/` + Paperpile | matrix_factorization |
| [Rohart2017-eg](summaries/Rohart2017-eg.md) | mixOmics package | local `pdfs/` + Paperpile | multiblock_pls |
| [Leng2022-ql](summaries/Leng2022-ql.md) | deep learning fusion benchmark | local `pdfs/` + Paperpile | deep_learning, evaluation |
| [Canzler2020-vj](summaries/Canzler2020-vj.md) | multiGSEA | local `pdfs/` + Paperpile | network_prior_knowledge |
| [Hornung2019-mb](summaries/Hornung2019-mb.md) | blockForest | local `pdfs/` + Paperpile | kernel_ensemble, method_selection |
| [Safo2022-pf](summaries/Safo2022-pf.md) | SIDA / SIDANet | local `pdfs/` + Paperpile | multiblock_pls, evaluation |
| [Dugourd2024-ik](summaries/Dugourd2024-ik.md) | COSMOS + MOFA factor space (MOON) | local `pdfs/` + Paperpile | network_prior_knowledge |
| [Rappoport2018-mj](summaries/Rappoport2018-mj.md) | multi-omic clustering benchmark | local `pdfs/` + Paperpile | evaluation, method_selection, matrix_factorization, kernel_ensemble |
| [Ritchie2015-qv](summaries/Ritchie2015-qv.md) | limma | local `pdfs/` + Paperpile | preprocessing, method_selection, network_prior_knowledge |
| [Ghaemi2019-nb](summaries/Ghaemi2019-nb.md) | stacked elastic net, pregnancy multi-omics (applied) | local `pdfs/` + Paperpile | kernel_ensemble, evaluation, method_selection |
| [Mariette2018-lf](summaries/Mariette2018-lf.md) | mixKernel unsupervised MKL | local `pdfs/` + Paperpile | kernel_ensemble |
| [Badia-I-Mompel2022-mf](summaries/Badia-I-Mompel2022-mf.md) | decoupleR footprinting | local `pdfs/` + Paperpile | network_prior_knowledge |
| [Herrmann2021-pt](summaries/Herrmann2021-pt.md) | survival prediction benchmark | local `pdfs/` + Paperpile | method_selection, multiblock_pls, kernel_ensemble, evaluation |
| [Cantini2021-zy](summaries/Cantini2021-zy.md) | joint DR benchmark (momix) | local `pdfs/` + Paperpile | matrix_factorization, method_selection, evaluation |

Skipped: Tenenhaus2014-gq (sGCCA variable selection) — no PDF in Paperpile, crawl blocked; not accessible.

## Batch 3 (2026-12-13)

Atomized via `lit-atomize` (1 agent, Paperpile text all 12 pp + p.4 page image; per-folder adversarial verify). Context for multiGSEA on SomaScan data.

| citekey | topic | PDF | atom folders fed |
|---|---|---|---|
| [Candia2025-ki](summaries/Candia2025-ki.md) | SomaModules — SomaScan-tailored gene sets for enrichment | local `pdfs/Candia et al. 2025 - SomaModules - A pathway enrichment approach tailored to SomaScan data.pdf` + Paperpile 054c6092-63bf-0e6c-a13f-1b215779d7e5 | network_prior_knowledge; domain/platforms (somascan_somamodules_gene_sets updated) |

Not read: Supporting Information (Tables S1–S2, Figs S1–S4) + Supporting Data 1–3 (not attached); OSF osf.io/wemcs build scripts (listing + BC example files only).
