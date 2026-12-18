---
name: pitfall_shell_and_python_env_gotchas
description: Local macOS/cloud-share gotchas — Bash tool skips ~/.zshrc (env vars look missing), Rmd knit env vars, cloud-synced share rename scramble, masked dplyr verbs, relative-path checksum files, false background-task completion
metadata:
  type: user-feedback
---

- Claude Code Bash shell = non-interactive zsh → `~/.zshrc` never sourced; vars exported there (e.g. an API key) look missing though user set them. Before reporting a key missing, user checks in an interactive shell: `zsh -i -c '[ -n "$<VAR>" ] && echo present'`. Per-call load without echoing value: `source <(grep '<VAR>' ~/.zshrc)` (shell state not kept between calls → prefix every command). Both use `$`/`~`/process substitution → not statically checkable per `.claude/CLAUDE.md`; user runs them via `!`. Durable fix (user runs, never Claude): move export to `~/.zshenv` or `env` block of personal `~/.claude/settings.json`, restart.
- Knitting Rmd from Bash tool needs `RSTUDIO_PANDOC=<RStudio bundled pandoc dir>` (macOS arm64 default: `/Applications/RStudio.app/Contents/Resources/app/quarto/bin/tools/aarch64`; else `rmarkdown::find_pandoc()` in RStudio); non-ASCII Rmd also `LC_ALL=en_US.UTF-8`.
- Cloud-synced share can scramble fast chained folder renames (A→B, C→A in one go) → rename one step at a time, verify with `ls` before next; back up first.
- R sessions with MASS / Bioconductor loaded mask `select`, `filter`, `first`, `desc` → "unused arguments" / "inherited method" errors in user's session though script knits clean → write `dplyr::` prefixes in shared code.
- Checksum file storing a relative path only verifies from the directory it is relative to; `shasum -a 256 -c` from elsewhere fails.
- "Background task completed" notice can be the launcher shell, not the real process. Verify via log or pgrep; wait on a completion marker (Monitor/until-loop), not `sleep N; cat` chains (harness-blocked).

**Why:** each cost a debugging detour; zshrc key miss hit twice (2026-11), user had to re-explain.
<!-- improve: add your own language or context here -->
**How to apply:** env var "missing" → check interactive shell + `~/.zshrc` first; knit from Bash → set the two env vars; renames on a cloud-synced share → one step at a time; shared code → `dplyr::` on masked verbs; record verification directory beside any checksum file.
<!-- improve: your shorthand or trigger condition -->
