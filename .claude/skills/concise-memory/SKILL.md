---
name: concise-memory
description: Write or update project memory files in the compressed caveman style. Use this skill whenever you save, add, update, prune, or consolidate anything in the memory/ dir (the MEMORY.md index and its fact files) — including when the user says "remember this", "save that to memory", "note for next time" or other similar semantic invocation. If you decide a fact, preference, feedback or other info should be recorded, notify the user. Applies the same compression rules as the project's CLAUDE.md so memory stays terse and high-signal, cross-referencing against existing memories to reduce redundancy.
---

# Concise memory


Project memory accumulates across sessions and is loaded into context every time. Bloated, redundant, or stale memory wastes that budget and buries the facts that matter. The job here is to keep every memory file dense and high-signal — same compression discipline the project's CLAUDE.md applies to chat — and to fold new facts into what already exists rather than piling on near-duplicates.

## Approval (always)

Never create, edit, or delete a memory file or index line without first showing the user the exact text and getting explicit approval. Once approved, edit the memory and index files directly. Apply all approved edits in bulk after draft approval, not one at a time.

## Where memory lives

-   Root: `multi-omic-brain/memory/`, inside the tool. Index: `multi-omic-brain/memory/MEMORY.md`; create it with the first approved fact.
-   One fact per file, `<slug>.md`. Subfolders: user-defined only (`methods/`, `projects/`, `style/`, `stats/`, `domain/`); ask before inventing.
-   **Project memory** → `projects/<project>/`, `<project>` = exact `analyses/` dir name (`multiOmics_PRJ<YYYY><NNN>`). Route there when called while working in `analyses/<project>/`, or fact is project-specific (results, effect sizes, data quirks, project decisions, bundle/cohort detail). General method/stat lesson learned in a project → `methods/` or general atom, not `projects/`. Unsure → ask.
-   Project index: `projects/<project>/MEMORY.md`, one line per atom. Missing → create with first approved atom + add `- [<project>](projects/<project>/MEMORY.md) — <INDEX.md description>` under root `MEMORY.md` `## projects`.
-   Project atoms name the version and result path (e.g. `version001`, `analyses/<project>/version001/results/<file>`). Type usually `project` or `stat-fact`.
    <!-- improve: per-version subfolders if projects grow many versions -->
-   One index line per fact file.
-   Slug = one `snake_case` string, identical in filename, `name:`, index target and any `[[slug]]` link.

Read the index and skim relevant fact files (`multi-omic-brain/memory/**/*.md`) before writing, to dedupe.

## File format (keep exactly)

``` markdown
---
name: <short_snake_case_slug>
description: <one-line summary — used to decide relevance during recall>
metadata:
  type: user-style | user-feedback | project | general-fact | rule | stat-fact | disease-fact
  kind: <tier kind>   # only in tiers whose profile entry defines `kinds` (literature/harvest_profile.json tiers.<tier>.kinds)
---

<the fact, compressed per rules below>
```

`kind` = the atom's role within its tier, from the harvest profile (e.g. stats: `convention | pitfall | reference`; domain: `platform_fact | data_practice`). Tiers without `kinds` (methods — kind is in the slug suffix; style) carry no `kind` line. `check_memory.py` flags missing/wrong kinds (`KIND`). Type follows the tier: style → `user-style | user-feedback | rule`; stats → `stat-fact` (or a protected `rule`/`user-feedback`); domain → `general-fact` (statistical conventions `stat-fact`).

For `user-feedback`, `rule`, and `project` types, follow the fact with `**Why:**` and `**How to apply:**` lines. Link related memories with `[[other_slug]]` only when the target file already exists — verify it exists before adding the link; never link to a memory that hasn't been written yet.

`user-style` — who the user is: style, goals, expertise, expectations. `user-feedback` — how you should work: corrections, confirmed approaches; include the why. `project` — ongoing work/goals/constraints not derivable from code; convert relative dates to absolute. `general-fact` — durable fact not fitting other buckets: tooling, file paths, conventions, external resources (URLs, dashboards, tickets). `rule` — hard standing constraint to always follow (do/never X); stronger than `user-feedback` — a directive, not a preference. `stat-fact` — statistical/methodological fact or convention: model choice, transform, threshold, package behavior, including a domain-specific analysis convention (e.g. a default flag set on a fitting function, a multiple-testing threshold). `disease-fact` — fact specific to a disease or comparison group: phenotype, group detail, clinical cutoff.

## Compression rules (mirror CLAUDE.md caveman scope split)

The point is to compress the *connective tissue*, never the substance. The canonical split is `CLAUDE.md` §Compression; follow that rather than a second copy here. What follows is only what writing an atom adds on top.

**Compress hard** (drop articles, filler, hedging; fragments OK; short synonyms): - Framing, transitions, pleasantries, status phrasing inside the fact body. - `**Why:**` / `**How to apply:**` explanations — keep terse but intact; don't delete the reasoning, just strip filler.

**Keep verbatim — never compress or paraphrase**, on top of CLAUDE.md's list: - In `projects/<project>/` atoms: identifier, variable and column names exactly as the project writes them; study names, group/arm/timepoint labels and other factor levels. Shared tiers (outside `projects/`): replace these with role placeholders (`<subject_key>`, `<baseline_level>`) per the portable-phrasing test below; rot categories → `.claude/skills/memory-generalise/rot_categories.md`. - File paths, thresholds, and numeric cutoffs. - The *why* behind a decision — model choice, transform choice, the covariate-vs-outcome role a variable plays in a given model, the reason for an exclusion. These are the high-value facts; terse phrasing, full meaning.

Rule of thumb: a stranger reading the memory must still be able to act on it cold. Compression that loses a path, a level name, or a reason has gone too far.

**Pattern:** `[state] [fact] [why/how]`.

## What may enter memory

-   Verified only: confirmed in code/data or stated by user. Unsure → don't save, or save verified core + flag the rest. Never record "done"/"complete" unless user confirms.
-   Distil code into decisions (conventions, thresholds, idioms, model/transform choices) + file pointer; no verbatim dumps. Exception: short verified snippet where the code IS the decision.
-   Portable phrasing: strip project-bound names/paths when the fact is general (test: true on another project?). Project-bound facts → `projects/<project>/`.
-   Goals and decisions, not script numbers, line numbers or transient state (project atoms' version + result path excepted, above).
-   One home per fact across memory and config: state once, point to it elsewhere. Plans stay in `.claude/plans/`, never indexed.
-   No personal identifiers (email, name, contact); refer to people by role.
    <!-- improve: your bar for "verified" / "portable enough" -->

## Writing or updating a fact

1.  **Read the index and semantically match possibly-overlapping fact files first.**
2.  **Loop through candidate linked memories one at a time.** If one already covers the topic, stop and show the user that file's text. If they agree it's the match, merge the new detail in, re-compress, and show the merged draft for approval; if not, continue the loop.
3.  **Don't record what's already captured elsewhere** — code structure, past fixes, or anything already in CLAUDE.md / CLAUDE.local.md. If asked to remember something the repo already records, save instead what was *non-obvious* about it.
4.  After approval, write the fact file directly — frontmatter + compressed body.
5.  **Update the index** (root `MEMORY.md`; project atoms → `projects/<project>/MEMORY.md`): one line, `- [Title](<slug>.md) — short hook`. Keep the hook compressed. Never put fact content in MEMORY.md itself.

## Encouraging user voice

New memory drafts include `<!-- -->` comment hints at editable spots — not memory content, optional improvement markers:

```markdown
**Why:** [Claude reasoning]
<!-- improve: add your own language or context here -->
**How to apply:** [Claude phrasing]
<!-- improve: your shorthand or trigger condition -->
```

If user returns an edited version or says "I made the changes": reload the file and review their edits like any draft — broken slug/`name:`/link match, dangling `[[link]]`, malformed frontmatter, lost path/level name/reason, contradiction with an existing atom. Report each issue for the user's second check; never silently fix. No issues → their version is final.

## Pruning / consolidating

Triggered when the user asks to clean up memory, or when you notice rot while writing. Per the approval rule, show the full list of proposed changes first, then: - **Delete** facts that are now wrong or contradicted by current code/decisions. - **Merge** files covering the same topic into one; remove the redundant file and its index line. - **Re-compress** any file that has drifted verbose. - **Resync the index** — every fact file has exactly one index line; no orphan lines, no missing entries. - Convert any relative dates ("last week") to absolute before saving.

A memory that names a file/function/flag may be stale — if pruning, verify the named thing still exists before keeping the memory as authoritative.

## Example

**Before** (verbose):

``` markdown
Whenever the user asks you to add or fix some code in one of the R analysis
scripts, you should not actually go ahead and use the Edit or Write tools to
change the file directly. Instead, what they would really prefer is that you
just give them the code chunk as plain text so that they can review it and
paste it in themselves.
```

**After** (compressed — instruction intact, tool names + file types verbatim):

``` markdown
---
name: feedback_no_inplace_edits
description: User prefers analysis-script code returned as chunks to paste, not direct file edits
metadata:
  type: user-feedback
---

Never Edit/Write analysis scripts in place. Return code chunk(s) as plain text for user to paste.

**Why:** User reviews + inserts code themselves.
**How to apply:** Adding/fixing code in `.R`/`.rmd` → output chunk as code block, note insert location. No Edit/Write on those files unless explicitly asked.
```

Note what survived: tool names (Edit/Write), file extensions (`.R`/`.rmd`), the why, the how. Only filler was cut.
