---
name: concise-config
description: Write or update the project's CONFIG layer in the compressed caveman style — CLAUDE.md, CLAUDE.local.md, any README.*, settings.json, settings.local.json. Use this skill whenever you add, edit, prune, re-compress, or resync anything in those files, including when the user says "update CLAUDE.md", "add a rule", "document this in the README", "register a hook", "add a permission", "clean up the config" or similar. Applies the same compression discipline concise-memory applies to memory/, plus a verify-against-disk pass (config makes claims about the filesystem, and those claims rot) and a JSON-validity gate before any settings write. Never touches multi-omic-brain/memory/.
---

# Concise config


The config layer is the other always-loaded context budget. `CLAUDE.md` and `CLAUDE.local.md` are injected into every single prompt; `settings*.json` silently governs what the harness will even let a tool do; `README.*` files are what a cold reader trusts about a directory. Bloat here costs the same budget memory bloat costs, but drift here is worse — a stale config file doesn't just waste tokens, it actively instructs wrongly.

This skill is the config-layer analogue of the `concise-memory` skill (`skills/concise-memory/SKILL.md`): same compression discipline, same approval-first workflow, different file set and one extra obligation — **config asserts things about the filesystem, so every assertion gets verified against disk before it is kept.**

## Scope — exactly which files

**In scope (this skill's exclusive write territory):**

-   `CLAUDE.md`
-   `CLAUDE.local.md`
-   any `README.*` file, root or nested (e.g. `.claude/README.md`)
-   `.claude/settings.json`
-   `.claude/settings.local.json`

**Explicitly out of scope:**

-   `multi-omic-brain/memory/` — `concise-memory`'s exclusive territory. If a config edit implies a memory change, say so and hand off.
-   `README.*` files under `.claude/logs/` (and under `results/`) — these are **inherently stale by construction**, not merely rot-prone: each narrates a completed act, so it is a historical record accurate only to the moment it was written. Refreshing one isn't maintenance, it's rewriting history. Carved out so the audit skills' routine buffer writes aren't gated on a config review, and so nobody reads one as current state.
-   Analysis code (`.R`/`.Rmd`), plans, skills, agents, hook scripts. A hook *registration* inside `settings*.json` is in scope; the hook *script* in `hooks/` is not.

## Approval (always)

Never create, edit, or delete a config file without first showing the user the exact text and getting explicit approval. Once approved, edit the files directly — manual preference for simple edits in `.claude/` files. Apply all approved edits in bulk after draft approval, not one at a time.

Show a diff-shaped draft: the anchor being replaced and what replaces it, not the whole file. Smallest unique anchor, never restyle untouched lines.

## Verify against disk before writing

Config files make factual claims about the filesystem — "10 project skills", "2 guard scripts", "71 memory atoms", a directory tree, a list of hook registrations. Those claims rot every time the tree changes, and a reader acting on a rotted claim is worse off than one who checked. So before keeping any such claim:

1.  `find` the actual directory (in-project start path, excluding `.DS_Store`/`.Rhistory`) and count/list what is really there.
2.  Correct the claim to match disk, or delete the claim if it is the kind of detail that will rot again immediately.
3.  Prefer claims that don't rot. "one folder per skill" survives; "10 skills" needs maintenance every time a skill is added.

This is the general form of the README-rot caveat in `CLAUDE.md`: treat existing config content as a lead to verify, not a fact to preserve.

**Cross-file consistency set** — must agree with each other and disk: `CLAUDE.md`, any `README.*`, `settings*.json`, `.claude/skills/`. Never depend on a path outside the tool directory. No skill/atom counts in config; they rot.

## Per-file handling

**`CLAUDE.md`** — general and cross-track. It must stay study-agnostic: if a proposed addition names one study's arms, timepoints, or file paths, it belongs in the study-specific companion file instead. Keep the existing section order; add to the right existing section rather than appending a new one at the bottom.

**`CLAUDE.local.md`** — the study-specific companion, authoritative wherever it is more specific than `CLAUDE.md`. Status markers (`complete`, `next task`, `RESOLVED`) are substance, not fluff — update them, never strip them. Resolved open questions get rewritten as resolved with the resolving detail kept, not deleted.

**`README.*`** — structural/procedural documentation of the directory it sits in. Highest rot risk in the whole layer, so the verify-against-disk pass matters most here. Keep the "Last updated" date current when editing.

**`settings.json` / `settings.local.json`** — JSON, not prose: there is no connective tissue to compress. The work here is *pruning and syncing*, not rewriting.

-   Remove permission entries for paths/tools that no longer exist; keep the allowlist minimal.
-   Any `hooks` registration must point at a script inside the tool directory.
-   **Validate before writing.** Parse the proposed JSON (`python3 -c 'import json,sys; json.load(open(sys.argv[1]))'` or equivalent) and confirm it parses. A malformed settings file silently drops its permissions and hooks.
-   Hooks are read at session start. State plainly in the report that a hook change takes effect **next session**, not the running one.

## Compression rules (mirror CLAUDE.md caveman scope split)

Compress the *connective tissue*, never the substance. The canonical split is `CLAUDE.md` §Compression; follow that rather than a second copy here. What follows is only what editing a config file adds on top.

**Compress hard** — framing, transitions, restatement, hedging, throat-clearing before a rule. A rule reads as a directive, not an explanation of why a directive is coming.

**Keep verbatim** — same list as `concise-memory` §Compression rules, plus any stated confounding caveat.

Rule of thumb: a fresh session reading only the config must be able to act correctly cold. Compression that loses a path, a level name, a threshold, or a reason has gone too far.

**Compression never changes policy.** If a rewrite would alter what the config *permits or requires* — not just how tersely it says it — that is a semantic change, and it gets called out separately in the draft under its own heading so the user approves the meaning change deliberately rather than waving it through as a tidy-up.

## Workflow

1.  **Read the target file(s) in full** plus every file in the cross-file consistency set the change touches.
2.  **Verify disk claims** — `find` the real tree, reconcile counts and lists.
3.  **Locate the right home** for the change: correct file (general vs study-specific), correct existing section. Adding a section is a last resort.
4.  **Check for an existing statement of the same rule.** Config duplicates are worse than memory duplicates because both copies load every prompt and can drift into contradicting each other. Fold into the existing statement; don't add a second one. Never restate a plan's decisions, content, or status (DEFUNCT, executed-on-date, defect lists) — point to the plan file.
5.  **Draft** — show the smallest unique anchor and its replacement, with `<!-- improve: … -->` hints at spots the user may want to phrase themselves. Flag any semantic change under its own heading.
6.  **On approval, bulk-write** all edits together. Validate JSON before any `settings*.json` write.
7.  **Report** what changed, what was verified against disk, and whether a hook change needs a new session to take effect.

## Pruning / consolidating

Triggered when the user asks to clean up config, or when rot is noticed while editing. Show the full proposed change list first, then:

-   **Delete** statements contradicted by current code, current decisions, or current disk state.
-   **Merge** duplicated rules stated in more than one place into the single most authoritative location — `CLAUDE.md` for general, `CLAUDE.local.md` for study-specific — and cross-reference rather than restate.
-   **Re-compress** sections that drifted verbose.
-   **Resync** counts, lists, and trees against disk.
-   **Convert relative dates to absolute** before saving.
-   Leave `multi-omic-brain/memory/` alone throughout; report memory rot noticed in passing and hand it to `concise-memory`.

## Example

**Before** (verbose, and asserts a rottable count):

``` markdown
It is worth noting that as things currently stand, there are at present a total
of 10 different skills that have been created and are living inside of the
skills directory, and each one of them has been given its own folder to sit in,
which contains the SKILL.md file for that particular skill.
```

**After** (compressed; count dropped, not corrected — it would rot, and the folder itself is the list):

``` markdown
`skills/` — one folder per skill, each holding a `SKILL.md`; see that folder.
```

Note what survived: the structural fact, the filename, and where to look. The count was dropped, not fixed — memory and skills keep changing, so any count changes too and rots.
