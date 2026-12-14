export const meta = {
  name: 'memory-refine',
  description: 'Audit topic memory per folder + cross-folder redundancy + completeness critic (harvest profile); propose fixes/trims/merges and surface conflicts',
  whenToUse: 'memory-refine step 3; args {root, scratch, date, profile, folders}',
  phases: [
    { title: 'Audit', detail: 'one auditor per atom folder + cross-folder redundancy + completeness critic, in parallel' },
  ],
}

const P = args.profile
const ROOT = args.root
const SCR = args.scratch
const DATE = args.date
const abs = p => p.startsWith('/') ? p : ROOT + '/' + p
const ATOMS = abs(P.atom_root)
const FOLDERS = args.folders
const V = P.verify || {}
const kinds = Object.entries(P.atom_kinds || {}).map(([k, d]) => `<topic>_${k} (${d})`).join('; ')
const VERIFY_HOW = V.language
  ? `Atoms that say "not installed", "unverified", "not run" → re-verify against INSTALLED ${V.language} packages: ${V.how || ''}. Scripts in ${SCR}/audit/<name>, run: ${V.run || ''} (literal paths). ${V.lib_note || ''} Fix atom text (installed version, args, defaults; drop stale flags). Still not installed → keep flag, dated ${DATE}. Cite the INSTALLED version, not development versions.`
  : 'No runtime verification configured.'

const CONTEXT = `
Memory: ${ATOMS}/<folder>/<slug>.md, index ${abs(P.index)}, folders: ${FOLDERS.join(', ')}. Sources: ${abs(P.literature_dir)}/<citekey>.md (each has a "PDF:" line = local path and/or Paperpile reference id; local → Read tool, Paperpile → mcp__plugin_paperpile_paperpile__get_text_content via ToolSearch). Read-only memory (link to it, never propose edits): ${(P.readonly_memory || []).map(abs).join(', ') || 'none'}.
Goals: ${P.goals}
Scope: ${P.scope}
Atom kinds: ${kinds}.
Atom format: YAML frontmatter (name == slug == filename, description one dense line, metadata: type one of ${(P.atom_types || []).join(' | ')}), terse bullet body (never compress names, paths, thresholds, numbers, caveats, reasons), exactly one last line **Source:** <citekey> p.N[; ...]. [[slug]] links must resolve. One fact, one home. Inferences labelled "inference (not in paper)".
${VERIFY_HOW}
Do NOT write to memory or anywhere in the project directory; return proposals only via StructuredOutput. Scratch only in ${SCR}/audit/.
`

const ACTION = { type: 'object', properties: {
  slug: { type: 'string' },
  folder: { type: 'string' },
  action: { type: 'string', enum: ['merge_into', 'trim', 'recompress', 'fix', 'graveyard'] },
  target: { type: 'string', description: 'merge_into: slug of surviving atom' },
  reason: { type: 'string' },
  new_text: { type: 'string', description: 'FULL new file content incl. frontmatter: trim/recompress/fix = this slug; merge_into = the merged TARGET file. Empty for graveyard.' },
}, required: ['slug','folder','action','reason'] }

const CONFLICT = { type: 'object', properties: {
  slugs: { type: 'array', items: { type: 'string' } },
  claim_a: { type: 'string' }, claim_b: { type: 'string' },
  sources: { type: 'string' },
  checked: { type: 'string', description: 'what you checked (PDF page, package code) and result' },
  recommendation: { type: 'string' },
  needs_user: { type: 'boolean', description: 'true if judgement call / genuine disagreement between sources' },
}, required: ['slugs','claim_a','claim_b','recommendation','needs_user'] }

const AUDIT_SCHEMA = { type: 'object', properties: {
  scope: { type: 'string' },
  atoms_reviewed: { type: 'integer' },
  actions: { type: 'array', items: ACTION, description: 'only non-keep atoms' },
  conflicts: { type: 'array', items: CONFLICT },
  deploy_gaps: { type: 'array', items: { type: 'string' } },
  packages_verified: { type: 'array', items: { type: 'string' } },
}, required: ['scope','atoms_reviewed','actions','conflicts','deploy_gaps'] }

const CRITIC_SCHEMA = { type: 'object', properties: {
  coverage: { type: 'array', items: { type: 'object', properties: {
    item: { type: 'string' }, atoms: { type: 'object', additionalProperties: { type: 'string' }, description: 'atom kind → slug or "missing"' },
    ready: { type: 'boolean', description: 'implementation-type atom deploy-ready' }, gap: { type: 'string' },
  }, required: ['item','atoms','ready','gap'] } },
  other_gaps: { type: 'array', items: { type: 'string' } },
}, required: ['coverage','other_gaps'] }

function folderPrompt(f) {
  return `You audit memory folder ${f} (${ATOMS}/${f}). Read EVERY atom in it.
${CONTEXT}
For each atom judge: usefulness for the goals; correctness (spot-check numbers, names, defaults against the source PDF or installed package — at least 5 atoms against a primary source); within-folder redundancy (merge near-duplicates into the better slug); verbosity (recompress drifted atoms, keep every number/name/caveat/reason); stale package flags; gaps in implementation-type atoms; bullets appended by recent batches that duplicate or contradict older text in the same atom.
Actions: only atoms that need change. merge_into → new_text = full merged TARGET file; source slug goes to graveyard; mention [[links]] to the removed slug elsewhere in reason. No cosmetic churn.
Conflicts: atoms (or atom vs source/package) that disagree — check which is right where you can; needs_user=true for genuine source disagreement or judgement calls.`
}

const redundancyPrompt = `You audit CROSS-FOLDER redundancy across all of ${ATOMS}. Start from the index ${abs(P.index)}, then read atoms whose topics overlap across folders (same method/concept described in several folders; benchmark verdicts; thin family atoms vs per-item atoms; challenges vs limitations).
${CONTEXT}
Only propose merges/graveyards/fixes/trims that span folders (folder auditors handle within-folder). merge_into → new_text = full merged target file. Trim → move content to its home atom, replace with [[link]], name the home in reason. Report cross-folder conflicts, needs_user=true for judgement calls.`

const criticPrompt = `You are the completeness critic for ${ATOMS}. Read the index and the relevant atoms.
${CONTEXT}
For each core item — ${(P.core_items || []).join(', ') || '(none listed: derive the core items from the index)'} — plus any item added since: report which atom kinds (${Object.keys(P.atom_kinds || {}).join(', ')}) exist as slugs (or "missing"), whether the implementation-type atom is deploy-ready (ordered steps, exact verified calls/args/defaults, Modifiable points, failure modes), and the concrete gap. Spot-check the main implementation atoms against installed packages (scripts ${SCR}/audit/critic_*; run toy examples for behaviour claims). Add other_gaps: topics missing for the profile scope; format violations; critical bugs with exact fix.`

phase('Audit')
const thunks = FOLDERS.map(f => () => agent(folderPrompt(f), { label: `audit:${f}`, phase: 'Audit', schema: AUDIT_SCHEMA, agentType: 'general-purpose' }))
thunks.push(() => agent(redundancyPrompt, { label: 'audit:cross-folder', phase: 'Audit', schema: AUDIT_SCHEMA, agentType: 'general-purpose' }))
thunks.push(() => agent(criticPrompt, { label: 'completeness-critic', phase: 'Audit', schema: CRITIC_SCHEMA, agentType: 'general-purpose' }))
const out = await parallel(thunks)
const n = FOLDERS.length
const audits = out.slice(0, n + 1).map((r, i) => r ? r : { scope: i < n ? FOLDERS[i] : 'cross-folder', error: 'agent failed' })
log(`audits returned: ${audits.filter(a => !a.error).length}/${n + 1}; critic: ${out[n + 1] ? 'ok' : 'failed'}`)
return { audits, critic: out[n + 1] }
