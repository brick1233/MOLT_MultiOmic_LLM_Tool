export const meta = {
  name: 'memory-generalise',
  description: 'Discover rot (one user\'s data/processing/study specifics) in shared memory per tier, or rewrite confirmed rot into transferable practices/platform guidelines with an adversarial verifier',
  whenToUse: 'memory-generalise steps 2 (mode discover) and 4 (mode rewrite); args {root, scratch, date, profile, mode, units:[{tier, folder}], rot, terms?, atoms?}',
  phases: [
    { title: 'Discover', detail: 'mode discover: one independent auditor per unit, no prior term list' },
    { title: 'Rewrite', detail: 'mode rewrite: one generaliser per unit on user-confirmed terms' },
    { title: 'Verify', detail: 'mode rewrite: one adversarial verifier over all proposals' },
  ],
}

// mode discover: args.units -> per-unit hits (never sees scan_rot output: no anchoring)
// mode rewrite: args.terms = user-confirmed rot_terms.json; args.atoms = {folder: [slug]} atoms to rewrite
// Output (rewrite) = {audits:[{scope, atoms_reviewed, actions, conflicts}]} -> summarize_refine.py / stage_refine.py --generalise
const P = args.profile
const ROOT = args.root
const SCR = args.scratch
const abs = p => p.startsWith('/') ? p : ROOT + '/' + p
const MR = abs(P.memory_root)
const TIERS = P.tiers || {}
const ROT = args.rot

const COMMON = `
Memory root ${MR} (index ${abs(P.index)}). projects/ is out of scope (project facts belong there by design). Literature sources: ${abs(P.literature_dir)}. Installed R packages may be checked: write scripts to ${SCR}/audit/<name>.R, run Rscript <literal path>.
ROT DEFINITION, CATEGORIES, NOT-ROT, REWRITE MOVES:
${ROT}
Do NOT write to memory or anywhere in the project directory; return results only via StructuredOutput.`

const HIT = { type: 'object', properties: {
  token: { type: 'string', description: 'exact text as it appears (identifier, label, phrase, file name) or the slug for category 8' },
  atom: { type: 'string', description: 'path relative to memory root' },
  category: { type: 'string', description: '1-8 from the categories' },
  evidence_public: { type: 'string', description: 'pkg::name / package doc / citekey p.N / URL proving it is a public platform/vendor fact; "none" if no evidence' },
  proposed_rewrite: { type: 'string', description: 'placeholder or general phrasing; "drop" if the sentence holds without it' },
}, required: ['token', 'atom', 'category', 'evidence_public', 'proposed_rewrite'] }

const DISCOVER_SCHEMA = { type: 'object', properties: {
  unit: { type: 'string' },
  atoms_reviewed: { type: 'integer' },
  hits: { type: 'array', items: HIT },
  study_analysis_atoms: { type: 'array', items: { type: 'object', properties: {
    atom: { type: 'string' }, lesson: { type: 'string', description: 'transferable lesson in one line' },
    proposed_slug: { type: 'string' }, home_tier: { type: 'string' }, merge_candidate: { type: 'string' },
  }, required: ['atom', 'lesson', 'proposed_slug', 'home_tier'] } },
  new_categories: { type: 'array', items: { type: 'string' }, description: 'rot patterns not covered by the categories (described generically, no tokens)' },
}, required: ['unit', 'atoms_reviewed', 'hits', 'study_analysis_atoms', 'new_categories'] }

const ACTION = { type: 'object', properties: {
  slug: { type: 'string' },
  folder: { type: 'string', description: 'current path relative to memory root, e.g. domain/platforms' },
  action: { type: 'string', enum: ['fix', 'rename', 'merge_into', 'graveyard'] },
  new_slug: { type: 'string', description: 'rename only' },
  target_folder: { type: 'string', description: 'rename/merge_into: destination folder relative to memory root if it changes tier/folder' },
  target: { type: 'string', description: 'merge_into: surviving slug' },
  reason: { type: 'string', description: 'what was generalised / dropped, one line' },
  dropped: { type: 'array', items: { type: 'string' }, description: 'each specific removed or replaced, with its placeholder' },
  new_text: { type: 'string', description: 'FULL new file incl. frontmatter (rename: name = new_slug; merge_into: full merged TARGET file); empty for graveyard' },
}, required: ['slug', 'folder', 'action', 'reason', 'dropped'] }

const REWRITE_SCHEMA = { type: 'object', properties: {
  scope: { type: 'string' }, atoms_reviewed: { type: 'integer' },
  actions: { type: 'array', items: ACTION },
  conflicts: { type: 'array', items: { type: 'object', properties: {
    slugs: { type: 'array', items: { type: 'string' } }, claim_a: { type: 'string' }, claim_b: { type: 'string' },
    recommendation: { type: 'string' }, needs_user: { type: 'boolean' },
  }, required: ['slugs', 'claim_a', 'claim_b', 'recommendation', 'needs_user'] } },
}, required: ['scope', 'atoms_reviewed', 'actions', 'conflicts'] }

const VERDICT_SCHEMA = { type: 'object', properties: {
  verdicts: { type: 'array', items: { type: 'object', properties: {
    slug: { type: 'string' },
    verdict: { type: 'string', enum: ['keep', 'fix', 'drop'] },
    lost_clauses: { type: 'array', items: { type: 'string' }, description: 'Why / How-to-apply / caveat / threshold / reason clauses of the original missing from new_text' },
    residual_tokens: { type: 'array', items: { type: 'string' } },
    invented_claims: { type: 'array', items: { type: 'string' } },
    fix_text: { type: 'string', description: 'full corrected file when verdict=fix' },
    reason: { type: 'string' },
  }, required: ['slug', 'verdict', 'reason'] } },
}, required: ['verdicts'] }

function discoverPrompt(u) {
  const t = TIERS[u.tier] || {}
  return `You independently audit memory unit ${u.folder} (tier ${u.tier}, verify mode ${t.verify || 'pdf'}) for ROT. Read EVERY atom in ${MR}/${u.folder} ${u.root_only ? '(only files directly in this folder)' : '(recursively)'}.
${COMMON}
You get no prior term list on purpose: find rot from the categories alone. For each hit decide whether it is a public platform/vendor fact — only with evidence (installed package export or reference table, citekey + page in ${abs(P.literature_dir)}, vendor URL). No evidence → evidence_public "none" (a generalise candidate, never a silent delete).
${u.tier === 'style' ? 'style tier: preferences are NOT rot; report only example tokens (identifiers, labels, platform names in examples) and outside-source pointers.' : ''}
${(t.verify || 'pdf') === 'pdf' ? 'PDF-verified tier: numbers/sample sizes/dataset names reported from cited papers are NOT rot; look for leaks of the user\'s own data conventions.' : ''}
Also list atoms whose whole subject is one specific analysis (category 8) with the transferable lesson, a proposed general slug, its home tier (HOME RULE: package calls → methods; statistical convention → stats; platform property / data practice → domain), and an existing atom it could merge into.
new_categories: rot patterns the categories miss, described generically (no tokens).`
}

function rewritePrompt(u, slugs) {
  const t = TIERS[u.tier] || {}
  return `You generalise rot in memory unit ${u.folder} (tier ${u.tier}). Atoms to rewrite (paths relative to ${MR}/${u.folder}/, .md omitted): ${slugs.join(', ')} (read each in full, plus neighbours/merge candidates you name).
${COMMON}
USER-CONFIRMED rot terms for this run (token → placeholder / move), public facts to keep, study-analysis decisions:
${JSON.stringify(args.terms, null, 1)}
Rules:
- Replace or drop every confirmed token in these atoms; keep every public fact listed as public.
- Keep EVERY Why / How-to-apply / caveat / threshold / statistical reason — generalise wording, never delete meaning. Code snippets: keep only if the code IS the transferable decision, with placeholders.
- No new general claims beyond what the original supports; if a generalisation needs an extra claim, label it "inference (not in source)".
- Study-analysis atoms: action rename (new_slug, target_folder if the home tier differs) or merge_into an existing general atom (new_text = full merged target).
- Atom empty after stripping → graveyard.
- Frontmatter name == slug (new_slug for rename); description regenerated to the general content; keep metadata type and kind; Source line per tier rule (${t.source || 'required'}).
- [[links]] to renamed/merged slugs: point to the NEW slug in your text; stage applies relinks elsewhere.
${u.tier === 'style' ? '- style tier: only example tokens and outside-source pointer lines may change; preference wording stays byte-identical otherwise.' : ''}
Return actions with dropped = list of each specific removed/replaced.`
}

function verifyPrompt(proposals) {
  return `You are the adversarial verifier for memory generalisation proposals. Default stance: skeptical. For EVERY proposal below read the ORIGINAL atom (${MR}/<folder>/<slug>.md) and compare to new_text:
1. lost_clauses: every Why / How-to-apply / caveat / threshold / statistical reason / number of the original must survive (generalised wording OK). Any loss → fix (restore generalised) or drop.
2. residual_tokens: any user-confirmed rot token (list below) still present → fix.
3. invented_claims: general statements the original did not support and not labelled "inference (not in source)" → fix or drop.
4. style tier: anything changed beyond example tokens / outside-source pointer lines → fix back.
5. Format: frontmatter name == slug (new_slug for rename), one dense description, Source line rule per tier.
verdict keep | fix (full corrected file in fix_text) | drop (proposal rejected; original stays).
${COMMON}
CONFIRMED TERMS: ${JSON.stringify(args.terms)}
PROPOSALS (${proposals.length}):
${JSON.stringify(proposals, null, 1)}`
}

if (args.mode === 'discover') {
  phase('Discover')
  const out = await parallel(args.units.map(u => () => agent(discoverPrompt(u), { label: `discover:${u.folder}`, phase: 'Discover', schema: DISCOVER_SCHEMA, agentType: 'general-purpose' })))
  return { mode: 'discover', units: out.map((r, i) => r || { unit: args.units[i].folder, error: 'agent failed' }) }
}

phase('Rewrite')
// args.atoms keys = atom folders (e.g. domain/platforms); a unit covers its folder and every subfolder under it
const strip = f => (f || '').replace(/^\.\//, '').replace(/\/+$/, '')
const covers = (u, k) => strip(k) === strip(u.folder) || (!u.root_only && strip(k).startsWith(strip(u.folder) + '/'))
const slugsOf = u => Object.keys(args.atoms).filter(k => covers(u, k)).flatMap(k => args.atoms[k].map(s => strip(k) === strip(u.folder) ? s : `${strip(k).slice(strip(u.folder).length + 1)}/${s}`))
const uncovered = Object.keys(args.atoms).filter(k => args.atoms[k].length && !args.units.some(u => covers(u, k)))
if (uncovered.length) log(`UNCOVERED atom folders (no unit): ${uncovered.join(', ')}`)
const work = args.units.filter(u => slugsOf(u).length)
const rew = await parallel(work.map(u => () => agent(rewritePrompt(u, slugsOf(u)), { label: `rewrite:${u.folder}`, phase: 'Rewrite', schema: REWRITE_SCHEMA, agentType: 'general-purpose' })))
const audits = rew.map((r, i) => r || { scope: work[i].folder, atoms_reviewed: 0, actions: [], conflicts: [], error: 'agent failed' })
const proposals = audits.flatMap(a => a.actions || [])
phase('Verify')
const v = proposals.length ? await agent(verifyPrompt(proposals), { label: 'verify:generalise', phase: 'Verify', schema: VERDICT_SCHEMA, agentType: 'general-purpose' }) : { verdicts: [] }
const verd = Object.fromEntries(((v && v.verdicts) || []).map(x => [x.slug, x]))
for (const a of audits) {
  a.actions = (a.actions || []).flatMap(x => {
    const d = verd[x.slug]
    if (!d) return [{ ...x, reason: 'UNVERIFIED: ' + x.reason }]
    if (d.verdict === 'drop') return []
    if (d.verdict === 'fix' && d.fix_text) return [{ ...x, new_text: d.fix_text, reason: x.reason + ' | verifier fix: ' + d.reason }]
    return [x]
  })
}
log(`proposals ${proposals.length}; verdicts ${Object.keys(verd).length}; kept/fixed ${audits.reduce((n, a) => n + a.actions.length, 0)}`)
return { mode: 'rewrite', audits, verdicts: v ? v.verdicts : null, critic: null, uncovered }
