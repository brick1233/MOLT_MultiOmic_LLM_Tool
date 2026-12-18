---
name: strategy_slurm_chunked_array
description: Bundle large resampling/permutation jobs as a self-contained folder for a SLURM cluster or collaborator — per-iteration seeds, chunked array tasks (unit × block), skip-existing + atomic writes, single-thread BLAS, modest footprint, login-node merge with completeness checks
metadata:
  type: user-feedback
---

Way to bundle embarrassingly parallel work (permutation, bootstrap, simulation) so it runs identically on laptop, cluster, or a collaborator's machine.
- **Self-contained bundle:** one folder with R script(s), `.sh` submit files, `data/` (input copies), `results/{chunks,logs}/`; all paths relative; `sbatch` from inside, `.sh` does `cd "$SLURM_SUBMIT_DIR"`. Workflow: copy bundle to cluster → `sbatch` from bundle dir → wait for END email → merge → copy populated bundle back into project `results/`.
- **Seed per iteration, not per job:** `set.seed(base_seed + unit_number * 100000 + iter)` (unit_number from saved index, iter < 100000) → results identical regardless of chunking/cores/resubmits; check by rerunning a unit locally.
- **Chunk** = one unit (contrast) × block of iterations (e.g. 500); array task → unit `(task-1) %/% chunks_per_unit + 1`, iter range from remainder. Many short small jobs (few cpu, < 2 d) schedule far faster than one long big job; small tasks (e.g. `--cpus-per-task=4`) slot into nodes' leftover cores and start without waiting.
- **Inside chunk:** `mclapply(..., mc.cores = SLURM_CPUS_PER_TASK, mc.preschedule = FALSE)` (slow iteration doesn't stall share); wrap fit in `tryCatch` → NA, count NAs later; chunk holding iter 1 also stores observed estimate.
- **Single-thread BLAS with forked workers:** `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1` — multithreaded BLAS crashes forked `svd`, oversubscribes cores. If cluster R uses slow reference BLAS → `export LD_PRELOAD=<path>/libopenblas.so.0` (single-threaded build, not threaded `libopenblasp`/`libopenblaso`): often several× faster (e.g. ~2.7× in one run), results numerically identical (e.g. to 1e-7; check on one unit).
- **Resumable:** chunk skips if output exists; write to `<file>.tmp<pid>` then `file.rename` → killed task never leaves half file. Resubmitting same array fills only gaps.
- **Array control:** `%N` throttle (`scontrol update JobId=<id> ArrayTaskThrottle=<n>`); `--mail-type=BEGIN,END,FAIL` → one email per array, not per task; logs `results/logs/<name>_chunk%a_%A.out`.
- **Footprint:** default modest concurrent share (e.g. ~16 cores / 64G total, 4 workers × 4 cpu × 16G); longer wall time + resubmits preferred over wide arrays. Exception: very large contrast sets (>1000 comparisons) → wide array justified, else each worker holds hundreds of units → endless resubmission cycles. Multi-hour units → raise `--time` + matching in-script time limit.
- **Measure first:** cluster CPUs can be several × slower than a laptop for heavy fits → time one fit per core + memory per worker on cluster, size chunk to ~half wall limit, mem ~2× measured.
- **Login node:** install packages into user library there first; fine for light merge `Rscript`, never fits.
- **Merge** (login node, no model calls): stop unless every unit has iters 1..n exactly once + one observed; print missing ranges → resubmit. Output same format as unchunked version.
- **Priority batches:** split units into batches (one array each) → early results for key contrasts.
- **Copied bundle = no local smoke test:** new bundle that copies a validated one with only inputs/batch defs changed → answer "ready to run?" from what differs vs original + pre-submit checks (paths, log dirs, mail-user). Ask before testing anything long-running locally; test only genuinely new code paths.

**Why:** e.g. TRADE permutations took weeks on one node; chunked arrays across nodes finished in days, reproducibly. Cluster defaults (reference BLAS, multithreading, big single jobs) made runs slow or crash. Local smoke tests of an already-proven setup are slow + add Mac-specific failure noise (user rejected one, 2026-11-24).
<!-- improve: add your own language or context here -->
**How to apply:** resampling too slow locally, or work to hand to a cluster/collaborator → this layout. Cluster-specific partitions, R module, BLAS path → record in the project, not here. R/Python sandbox has no network (`.claude/CLAUDE.md`) → copying to/from a cluster is user-run.
<!-- improve: your shorthand or trigger condition -->
