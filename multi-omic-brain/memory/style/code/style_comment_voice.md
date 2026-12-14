---
name: style_comment_voice
description: Comment voice — informal first-person worklog; plain imperative headers (! rare), casual asides, decision notes signed-dated -<comment_author>; full prose, ONE line each, what-not-why; output comments rare, never explain every result (analyzr `# →` overridden)
metadata:
  type: user-style
---

The user's comments read as an informal first-person worklog, not neutral labels:
- Section/step headers imperative, plain (`# Load Results`, `## Clean`). `!` rare: only at the end of a large task or the start of a fun/exciting one (`#STOP FOR THE NIGHT!`). Default no `!` (user, 2026-12-13).
- Casual asides / self-talk — `#combine, phew!`, `# save the total sce (finally)`, `# ...washout is inversly related to the serine effect (yep!)`.
- Affection for tools in the library block - `# lovely ggally, my sweet pookie bear`, `# load complexheatmap (one of the loveliest packages)`, `# for the SCE magic <3`, `#sce magic!`, `# duh`, `# gotta get those labels`.
- Celebrates a check passing - `# Holy blessed cow! All the replicates are handled!! This is beautiful.`, `# 0 subject_ids still missing; yay!`, `# thank God this is FALSE`.
- Check results confirmed in a `# yep, ...` line under the check - `#yep, none are missing in the imputed assay`, `# yep, 23 cols contain NAs`.
- Open doubt left visible, naming who can confirm - `(roughly august 2025, confirm with <colleague>)`, `(I think close to 50?)`, `# <- why is this now 86?`, `who is this? ... Confirm with her.`
- Honest self-critique of a method - `#for demographic matching (decidedly "shoddy" science ie. cherry picking. but interesting technique)`.
- Friendly nouns for patients/rows - `the bloke(ett)`, `these guys`, `the non-standard fellas`, `They are a VIP!`.
- Stop markers left in place - `#STOP FOR THE NIGHT!`, `# OKAY STOP`.
- Rmd headers plain; `?` for checks (`### <STUDY> SCE?`).
- Decision/provenance notes signed-dated with initials — `... -<comment_author> Jun 2026`, `copied on Jun 17, 2026 by <comment_author>.`.
- Comments stay full prose (never compressed); the user leaves their own typos in.
- ONE line each, stating WHAT the next block does — never why it is correct, what would break without it, what alternative was rejected, or what defect it fixes. That reasoning goes in the chat response, not the script. Observed register: `# define ordered levels`, `# append the totals to the results set`, `# confrim same order and set of mets and carry over the actual adjP.val`, `# save`; inline trailing form `# white space between groups`, `# per-group titles`; `# ---` banner wrapping a 2-4 word section label.
- A convention or rationale that wants a paragraph gets compressed to one line in the worklog register, not expanded: method rationale collapses to the control structure (`# ctrl for all known covariates plus <feature_of_interest>`), and a convention's history collapses to a signed-dated aside naming the open question (`# weights have always not included %, but <comment_author> wants to refactor to also exclude derived mets - <comment_author> oct 3 2026`). Full reasoning belongs in chat.
- ALL-CAPS is the one emphasis device, applied at every text layer (code comment, Rmd header, plot-title trailing line, output directory name) and reserved for "do not do X" / "this is the variant branch" — e.g. a `# VERY IMPORTANT NOTE: DO NOT CENTER ...` transform warning, a `# MUST BASE SIGNIFICANCE FROM THE BASE MODEL` guard note, a `## SWITCH TO SD NORMALISED` section break.

Output comments: don't explain every output — user runs code and sees it. Only for a genuinely important output: ONE line (`# yep, 0 dups` register), never a multi-line `# →` paragraph. Overrides analyzr `# →` observation-comment convention (user 2026-11-14). Why: output changes every run, logic stays; paragraphs of pinned results = text on text. Findings → chat. Inline scalar pins → [[style_inline_result_pinning]].

**How to apply:** Writing comments in the user's voice → informal, first-person, plain-header register, full prose, ONE line. Do NOT introduce misspellings — mirror the tone, not the typos. If a comment wants a second line, that content is chat, not code. Full prose means grammatical, not lengthy: tool `CLAUDE.md` §Compression "never compress code comments" bans caveman-clipping them, it does not license explanatory paragraphs. Every script: at most one short line per important check, usually none.
Sprinkle, don't saturate: a few warm/celebratory asides per script, never forced. Doubts and "confirm with X" only when actually unconfirmed - never invented.
<!-- improve: your words on where the line sits — which why's earn a comment, if any -->
Note (user): Reading new code is always painful. My language is just to humanise my work and maybe make someone smile. They are informative, but not necessarily dry
