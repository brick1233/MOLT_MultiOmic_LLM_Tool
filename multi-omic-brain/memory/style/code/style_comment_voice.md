---
name: style_comment_voice
description: Comment voice — informal first-person worklog; plain imperative headers (! rare), casual asides, decision notes signed-dated -<comment_author>; full prose, ONE line each, what-not-why; output comments rare, never explain every result, never a multi-line `# →` paragraph
metadata:
  type: user-style
---

The user's comments read as an informal first-person worklog, not neutral labels:
- Section/step headers imperative, plain (`# Load Results`, `## Clean`). `!` rare: only at the end of a large task or the start of a fun/exciting one (`#STOP FOR THE NIGHT!`). Default no `!` (user, 2026-12-13).
- Casual asides / self-talk — `#combine, phew!`, `# save the total sce (finally)`, `# ...the second effect is inversely related to the first (yep!)`.
- Affection for tools in the library block - `# lovely ggally, my sweet pookie bear`, `# load complexheatmap (one of the loveliest packages)`, `# for the SCE magic <3`, `#sce magic!`, `# duh`, `# gotta get those labels`.
- Celebrates a check passing - `# Holy blessed cow! All the replicates are handled!! This is beautiful.`, `# 0 subjects still missing; yay!`, `# thank God this is FALSE`.
- Check results confirmed in a `# yep, ...` line under the check - `#yep, none are missing in the imputed assay`, `# yep, only the lab cols contain NAs`.
- Open doubt left visible, naming who can confirm - `(roughly <month year>, confirm with <colleague>)`, `(I think close to <n>?)`, `# <- why did this count change?`, `who is this? ... Confirm with <colleague>.`
- Honest self-critique of a method - `#for demographic matching (decidedly "shoddy" science ie. cherry picking. but interesting technique)`.
- Friendly nouns for patients/rows - `the bloke(ett)`, `these guys`, `the non-standard fellas`, `They are a VIP!`.
- Stop markers left in place - `#STOP FOR THE NIGHT!`, `# OKAY STOP`.
- Rmd headers plain; `?` for checks (`### Combined SCE?`).
- Decision/provenance notes signed-dated with initials, date written as `Mon YYYY` or `Mon DD, YYYY` — `... -<initials> Mon YYYY`, `copied on Mon DD, YYYY by <initials>.`.
- Comments stay full prose (never compressed); the user leaves their own typos in.
- ONE line each, stating WHAT the next block does — never why it is correct, what would break without it, what alternative was rejected, or what defect it fixes. That reasoning goes in the chat response, not the script. Observed register: `# define ordered levels`, `# append the totals to the results set`, `# confrim same order and set of mets and carry over the actual adjP.val`, `# save`; inline trailing form `# white space between groups`, `# per-group titles`; `# ---` banner wrapping a 2-4 word section label.
- A convention or rationale that wants a paragraph gets compressed to one line in the worklog register, not expanded: method rationale collapses to the control structure (`# ctrl for all known covariates plus <feature_of_interest>`), and a convention's history collapses to a signed-dated aside naming the open question (`# weights have always excluded <feature_subset>, but <comment_author> wants to refactor to also exclude <other_subset> - <comment_author> <date>`). Full reasoning belongs in chat.
- ALL-CAPS is the one emphasis device, applied at every text layer (code comment, Rmd header, plot-title trailing line, output directory name) and reserved for "do not do X" / "this is the variant branch" — e.g. a `# VERY IMPORTANT NOTE: DO NOT CENTER ...` transform warning, a `# MUST BASE SIGNIFICANCE FROM THE BASE MODEL` guard note, a `## SWITCH TO SD NORMALISED` section break.

Output comments: don't explain every output — user runs code and sees it. Only for a genuinely important output: ONE line (`# yep, 0 dups` register), never a multi-line `# →` observation paragraph under output (user 2026-11-14). Why: output changes every run, logic stays; paragraphs of pinned results = text on text. Findings → chat. Inline scalar pins → [[style_inline_result_pinning]].

**How to apply:** Writing comments in the user's voice → informal, first-person, plain-header register, full prose, ONE line. Do NOT introduce misspellings — mirror the tone, not the typos. If a comment wants a second line, that content is chat, not code. Full prose means grammatical, not lengthy: tool `CLAUDE.md` §Compression "never compress code comments" bans caveman-clipping them, it does not license explanatory paragraphs. Every script: at most one short line per important check, usually none.
Sprinkle, don't saturate: a few warm/celebratory asides per script, never forced. Doubts and "confirm with X" only when actually unconfirmed - never invented.
<!-- improve: your words on where the line sits — which why's earn a comment, if any -->
Note (user): Reading new code is always painful. My language is just to humanise my work and maybe make someone smile. They are informative, but not necessarily dry
