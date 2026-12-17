---
name: rule_protocols_project_agnostic
description: multi-omic-brain/protocols/ files are project-agnostic + portable — no project names, IDs, numbers, host paths or default author; units = samples; project facts go to project memory
metadata:
  type: rule
---

`multi-omic-brain/protocols/` (runbooks, pitfalls, templates) = reproducible formats portable to new environments + projects. Carry no project names, PRJ IDs, sample IDs, cohort sizes, timings, result numbers, project file paths, host/absolute paths or default author/person. Units = "sample(s)", never person/patient/pt. Numbers → formulas or "n"; examples domain-neutral, labelled "e.g."; generic phrasing ("seen: …") only. Project runs, numbers, file mappings, project biology → `multi-omic-brain/memory/projects/<project>/`.

**Why:** protocols reused across projects and environments (user 2026-12-13).
<!-- improve: add your own language or context here -->
**How to apply:** new pitfall from a project → generic lesson in protocol, project numbers in that project's memory atom. Template tool root = `rprojroot::find_root(rprojroot::has_dir(".claude"))`, never a hardcoded path. Template YAML title/subtitle/author = EDIT placeholders, user fills. Project-specific file names/labels → template `Project Config!` params. After any `multi-omic-brain/protocols/` edit: `grep -n -i -E "PRJ|/Users|~/|bundle_|n = [0-9]|n ≈|\bpt\b|person|people|<project terms>" ./multi-omic-brain/protocols/<file>` → each hit justified or fixed; `<project terms>` = current study's disease/study names, subject-ID name, sync-share name, user initials — ask the user, or reuse a memory-generalise run's confirmed tokens (scratch only, never stored).
<!-- improve: your shorthand or trigger condition -->
