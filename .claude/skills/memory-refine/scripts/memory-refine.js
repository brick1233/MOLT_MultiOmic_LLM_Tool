export const meta = {
  name: 'memory-refine',
  description: 'Audit all topic memory tiers (methods/stats/domain/style per harvest profile) per unit + cross-tier redundancy + completeness critic; propose fixes/trims/merges, flag rot, surface conflicts',
  whenToUse: 'memory-refine step 3; args {root, scratch, date, profile, units:[{tier, folder}], batch?:[slug], critic?:bool, rot?:string}',
  phases: [
    { title: 'Audit', detail: 'one auditor per unit + cross-tier redundancy + completeness critic, in parallel' },
  ],
}

// units: from list_units.py --mode refine (units.json; folder = path relative to memory_root; root_only = loose files only)
// batch: optional slug list -> audit only those atoms (+ cross-tier check vs all memory); critic only if args.critic
const P = args.profile
const ROOT = args.root
const SCR = args.scratch
const DATE = args.date
const abs = p => p.startsWith('/') ? p : ROOT + '/' + p
const MR = abs(P.memory_root)
const TIERS = P.tiers || { [P.index_link_prefix || 'methods']: { root: P.atom_root, verify: 'pdf', source: 'required', refine: 'all' } }
const BATCH = args.batch && args.batch.length ? args.batch : null
const UNITS = args.units
const V = P.verify || {}
const kinds = Object.entries(P.atom_kinds || {}).map(([k, d]) => `<topic>_${k} (${d})`).join('; ')
const tierKinds = t => TIERS[t] && TIERS[t].kinds ? Object.entries(TIERS[t].kinds).map(([k, d]) => `${k} (${d})`).join('; ') : (t === Object.keys(TIERS)[0] ? kinds : 'free')
const RUNTIME = V.language
  ? `Runtime checks: INSTALLED ${V.language} packages: ${V.how || ''}. Scripts in ${SCR}/audit/<name>, run: ${V.run || ''} (literal paths). ${V.lib_note || ''} Cite the INSTALLED version; stale "not installed/unverified" flags → re-verify, still missing → keep flag dated ${DATE}.`
  : 'No runtime verification configured.'

const VERIFY = {
  pdf: `Verify against the source PDF recorded in ${abs(P.literature_dir)}/<citekey>.md ("PDF:" line = local path → Read tool, or Paperpile reference id → mcp__plugin_paperpile_paperpile__get_text_content via ToolSearch). Spot-check ≥5 atoms against a primary source. Inferences labelled "inference (not in paper)".`,
  reasoning: 'No PDF of record (mostly user rulings / statistical conventions). Check internal consistency, statistical correctness of the argument, and every code/package claim by running installed code. Any cited citekey → check that page. Never "correct" a user ruling silently: disagreement = conflict, needs_user=true.',
  reference: 'Platform/data-practice facts. Check vendor/reference claims against the cited source or package reference (installed package docs/data tables; citekey PDF if cited). User data-practice rulings: consistency only; disagreement = conflict, needs_user=true.',
  none: 'User preferences. Never judge or rewrite a preference; only redundancy and verbosity.',
}

const CONTEXT = `
Memory root ${MR}; index ${abs(P.index)}. Tiers (path relative to memory root → verify mode, allowed actions): ${Object.entries(TIERS).map(([k, t]) => `${k} → ${t.verify || 'pdf'}, ${Array.isArray(t.refine) ? t.refine.join('/') : 'all actions'}`).join('; ')}. projects/ is never audited.
Goals: ${P.goals}
Scope: ${P.scope}
Atom format: YAML frontmatter (name == slug == filename; description one dense line; metadata: type, plus kind in tiers that define kinds: ${Object.entries(TIERS).filter(([, t]) => t.kinds).map(([k, t]) => `${k} → ${Object.keys(t.kinds).join('|')}`).join('; ') || 'none'}; keep an existing kind, add a missing one via fix), terse bullet body (never compress names, paths, thresholds, numbers, caveats, reasons). **Source:** line: tiers with source=required → exactly one last line **Source:** <citekey> p.N[; ...]; source=optional → at most one (user rulings may have none; mixed → "user ruling <date>; <citekey> p.N"). [[slug]] links must resolve anywhere under the memory root. One fact, one home.
HOME RULE across tiers: calls/args/defaults of a package → methods implementation atom; method-independent statistical convention → stats; platform property or data-handling practice → domain; user preference → style.
ROT (flag as action "fix" with generalised new_text, reason starting "rot:"): text true only for one user's data/processing/study, in non-project memory. Categories:
${args.rot || '(custom identifiers; factor levels/labels; project/study IDs; paths/file names; outside-source pointers; study-bound phrasing; personal code as canon; analysis-named atoms)'}
Rot rewrites keep every Why / How-to-apply / caveat / threshold; public platform/vendor facts with evidence are not rot; style/ preferences are not rot (only their example tokens).
${RUNTIME}
Folder field in every action = the atom's path relative to the memory root without the filename (e.g. "methods/evaluation", "stats", "domain/platforms").
Do NOT write to memory or anywhere in the project directory; return proposals only via StructuredOutput. Scratch only in ${SCR}/audit/.
`

const ACTION = { type: 'object', properties: {
  slug: { type: 'string' },
  folder: { type: 'string', description: 'path relative to memory root, e.g. methods/evaluation | stats | domain/platforms' },
  action: { type: 'string', enum: ['merge_into', 'trim', 'recompress', 'fix', 'graveyard'] },
  target: { type: 'string', description: 'merge_into: slug of surviving atom' },
  reason: { type: 'string' },
  new_text: { type: 'string', description: 'FULL new file content incl. frontmatter: trim/recompress/fix = this slug; merge_into = the merged TARGET file. Empty for graveyard.' },
}, required: ['slug', 'folder', 'action', 'reason'] }

const CONFLICT = { type: 'object', properties: {
  slugs: { type: 'array', items: { type: 'string' } },
  claim_a: { type: 'string' }, claim_b: { type: 'string' },
  sources: { type: 'string' },
  checked: { type: 'string', description: 'what you checked (PDF page, package code) and result' },
  recommendation: { type: 'string' },
  needs_user: { type: 'boolean', description: 'true if judgement call / genuine disagreement between sources / touches a user ruling' },
}, required: ['slugs', 'claim_a', 'claim_b', 'recommendation', 'needs_user'] }

const AUDIT_SCHEMA = { type: 'object', properties: {
  scope: { type: 'string' },
  atoms_reviewed: { type: 'integer' },
  actions: { type: 'array', items: ACTION, description: 'only non-keep atoms' },
  conflicts: { type: 'array', items: CONFLICT },
  deploy_gaps: { type: 'array', items: { type: 'string' } },
  packages_verified: { type: 'array', items: { type: 'string' } },
}, required: ['scope', 'atoms_reviewed', 'actions', 'conflicts', 'deploy_gaps'] }

const CRITIC_SCHEMA = { type: 'object', properties: {
  coverage: { type: 'array', items: { type: 'object', properties: {
    item: { type: 'string' }, atoms: { type: 'object', additionalProperties: { type: 'string' }, description: 'atom kind → slug or "missing"' },
    ready: { type: 'boolean', description: 'implementation-type atom deploy-ready' }, gap: { type: 'string' },
  }, required: ['item', 'atoms', 'ready', 'gap'] } },
  other_gaps: { type: 'array', items: { type: 'string' } },
}, required: ['coverage', 'other_gaps'] }

function unitPrompt(u) {
  const t = TIERS[u.tier] || {}
  const allowed = Array.isArray(t.refine) ? t.refine.join(', ') : 'merge_into, trim, recompress, fix, graveyard'
  const which = BATCH ? `Audit ONLY these batch atoms in ${MR}/${u.folder}: ${BATCH.join(', ')} (read neighbours for redundancy).` : `Read EVERY atom in ${MR}/${u.folder} ${u.root_only ? '(only files directly in this folder; subfolders belong to other units)' : '(recursively)'}.`
  return `You audit memory unit ${u.folder} (tier ${u.tier}). ${which}
${CONTEXT}
Tier ${u.tier}: verify mode ${t.verify || 'pdf'} — ${VERIFY[t.verify || 'pdf']} Atom kinds: ${tierKinds(u.tier)}. Allowed actions: ${allowed} (anything else → report as conflict/gap instead).
For each atom judge: usefulness for the goals; correctness per the verify mode; within-unit redundancy (merge near-duplicates into the better slug); verbosity (recompress drifted atoms, keep every number/name/caveat/reason); stale package flags; gaps in implementation-type atoms; bullets appended by recent batches that duplicate or contradict older text in the same atom; rot.
Actions: only atoms that need change. merge_into → new_text = full merged TARGET file; source slug goes to graveyard; mention [[links]] to the removed slug elsewhere in reason. No cosmetic churn.
Conflicts: atoms (or atom vs source/package) that disagree — check which is right where you can; needs_user=true for genuine source disagreement, judgement calls, or anything overriding a user ruling.`
}

const redundancyPrompt = `You audit CROSS-TIER / CROSS-FOLDER redundancy across all of ${MR} (except projects/). Start from the index ${abs(P.index)}, then read atoms whose topics overlap across folders and tiers (same method/concept in several folders; benchmark verdicts; thin family atoms vs per-item atoms; challenges vs limitations; stats conventions restated in methods atoms; domain practices restated in stats; style atoms restating each other).${BATCH ? ` Focus: the batch atoms ${BATCH.join(', ')} vs ALL existing memory.` : ''}
${CONTEXT}
Only propose merges/graveyards/fixes/trims that span folders or tiers (unit auditors handle within-unit). Respect each tier's allowed actions. merge_into → new_text = full merged target file. Trim → move content to its home atom per the HOME RULE, replace with [[link]], name the home in reason. Report cross-folder conflicts, needs_user=true for judgement calls.`

const criticPrompt = `You are the completeness critic for ${MR}. Read the index and the relevant atoms.
${CONTEXT}
For each core item — ${(P.core_items || []).join(', ') || '(none listed: derive the core items from the index)'} — plus any item added since: report which atom kinds (${Object.keys(P.atom_kinds || {}).join(', ')}) exist as slugs (or "missing"), whether the implementation-type atom is deploy-ready (ordered steps, exact verified calls/args/defaults, Modifiable points, failure modes), and the concrete gap. Spot-check the main implementation atoms against installed packages (scripts ${SCR}/audit/critic_*; run toy examples for behaviour claims). Add other_gaps: topics missing for the profile scope (incl. stats/domain conventions the methods atoms rely on but no atom states); format violations; critical bugs with exact fix.`

phase('Audit')
const thunks = UNITS.map(u => () => agent(unitPrompt(u), { label: `audit:${u.folder}`, phase: 'Audit', schema: AUDIT_SCHEMA, agentType: 'general-purpose' }))
thunks.push(() => agent(redundancyPrompt, { label: 'audit:cross-tier', phase: 'Audit', schema: AUDIT_SCHEMA, agentType: 'general-purpose' }))
const runCritic = !BATCH || args.critic
if (runCritic) thunks.push(() => agent(criticPrompt, { label: 'completeness-critic', phase: 'Audit', schema: CRITIC_SCHEMA, agentType: 'general-purpose' }))
const out = await parallel(thunks)
const n = UNITS.length
const audits = out.slice(0, n + 1).map((r, i) => r ? r : { scope: i < n ? UNITS[i].folder : 'cross-tier', error: 'agent failed' })
log(`audits returned: ${audits.filter(a => !a.error).length}/${n + 1}; critic: ${runCritic ? (out[n + 1] ? 'ok' : 'failed') : 'skipped (batch)'}`)
return { audits, critic: runCritic ? out[n + 1] : null }
