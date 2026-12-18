export const meta = {
  name: 'lit-atomize',
  description: 'Atomize papers (full PDF) into memory-atom proposals per harvest profile, then adversarially verify per memory folder',
  whenToUse: 'lit-harvest step 6; args {root, scratch, date, profile, folders, papers:[{citekey,title,hint,pdf:{path?,paperpile_id?}}], carry?:{<tier>:[topic]}, cap?:int, rot?:string}',
  phases: [
    { title: 'Atomize', detail: 'one agent per paper, reads the full PDF' },
    { title: 'Verify', detail: 'one adversarial verifier per touched memory folder' },
  ],
}

// args.root = absolute project root; args.scratch = absolute scratch dir; args.date = YYYY-MM-DD
// args.profile = parsed harvest_profile.json; args.folders = existing atom folders (main lists them):
//   profile with `tiers` -> paths relative to memory_root (methods/evaluation, stats, domain/platforms); legacy -> names under atom_root
// args.carry = user-picked stats/domain topics per `harvest: "ask"` tier (step 4); empty/absent -> methods-style tiers only
// args.cap = max atoms per paper per ask-tier (default 3); args.rot = text of memory-generalise/rot_categories.md
const P = args.profile
const ROOT = args.root
const SCR = args.scratch
const DATE = args.date
const abs = p => p.startsWith('/') ? p : ROOT + '/' + p
const TIERS = P.tiers || null
const ATOMS = TIERS ? abs(P.memory_root) : abs(P.atom_root)
const CARRY = args.carry || {}
const CAP = args.cap || 3
// normalise paths: drop leading ./ and trailing /, make absolute roots relative to the tool root
const norm = p => { p = (p || '').replace(/\/+$/, ''); if (p.startsWith(ROOT + '/')) p = p.slice(ROOT.length + 1); return p.replace(/^(\.\/)+/, '') }
const MR_REL = norm(P.memory_root)
const tierRel = k => { const r = norm(TIERS[k].root || MR_REL + '/' + k); return r.startsWith(MR_REL + '/') ? r.slice(MR_REL.length + 1) : r }
const tierOf = f => { if (!TIERS) return null; f = norm(f); return Object.keys(TIERS).find(k => f === tierRel(k) || f.startsWith(tierRel(k) + '/')) }
const harvestable = f => { if (!TIERS) return true; const k = tierOf(f); if (!k) return false; const h = TIERS[k].harvest || 'never'; return h === 'on' || (h === 'ask' && (CARRY[k] || []).length > 0) }
const FOLDERS = args.folders.filter(harvestable)
const ASK_TIERS = TIERS ? Object.keys(TIERS).filter(k => TIERS[k].harvest === 'ask' && (CARRY[k] || []).length) : []
const V = P.verify || {}
const VERIFY_MODE = f => (TIERS && tierOf(f) && TIERS[tierOf(f)].verify) || 'pdf'

const kinds = Object.entries(P.atom_kinds || {}).map(([k, d]) => `<topic>_${k} (${d})`).join('; ')
const tierKinds = ASK_TIERS.map(k => `${k}: ${Object.entries(TIERS[k].kinds || {}).map(([n, d]) => `${n} (${d})`).join('; ') || 'free'}`).join(' | ')
const CARRY_SPEC = ASK_TIERS.length ? `
STATS/DOMAIN CARRY-OVER (user-picked for this batch): ${ASK_TIERS.map(k => `${k} → ${CARRY[k].join('; ')}`).join(' | ')}.
- Only those topics; at most ${CAP} atoms (new or edits) per paper per tier. Over the cap → the extra ones go to deferred_candidates prefixed "OVER CAP <tier>:" with the full proposed slug + one-line content + page, so the user can promote them. Kinds: ${tierKinds}. No _use_case/_implementation/_framework suffix needed; slug names the practice.
- TRANSFER TEST: "Would this change a decision in a different study on the same platform or design?" Study findings, biomarker hits, cohort effects fail. Platform/method numbers only with source study + page.
- HOME RULE: package calls/args → methods implementation atom; method-independent statistical convention → stats; platform property / data-handling practice → domain.
- PROTECTED atoms (marked "(protected)" in coverage.md = user rulings): only action add (a cited supporting line) or flag_wrong (conflict for the user); never replace.
- Other stats/domain ideas outside the picked topics → deferred_candidates (one line + page), not atoms.` : `
STATS/DOMAIN: user picked no carry-over topics → no stats/domain atoms; record ideas in deferred_candidates (one line + page).`
const ROT_SPEC = `
NO ROT: shared memory must not carry one dataset's/study's specifics (paper's own column names, cohort labels, file names, study-bound phrasing) unless the specific IS the transferable fact with page evidence.${args.rot ? ' Categories:\n' + args.rot : ''}`
const ATOM_SPEC = `
ATOM SPEC (atoms live in ${ATOMS}/<folder>/<slug>.md; writable folders: ${FOLDERS.join(', ')}; index ${abs(P.index)}):
- Goals: ${P.goals}
- Atom kinds per topic (methods-style folders): ${kinds}.${CARRY_SPEC}${ROT_SPEC}
- File format: YAML frontmatter with name (== slug == filename without .md), description (one dense line), metadata: type (one of ${(P.atom_types || []).join(' | ')}). Body = terse bullet fragments, no filler; never compress names, numbers, thresholds, caveats, reasons. Exactly one last line (edits to an atom with a user-ruling Source: append your citekey after it): **Source:** <citekey> p.N[; <citekey2> p.M] (PDF page numbers); package facts add "pkg docs <pkg> <version> (verified ${DATE})".
- User-modifiable choices marked inline **Modifiable:**.
- [[slug]] links only to slugs that exist under ${abs(P.memory_root)} or that you propose in this same output.
- Style examples: ${(P.style_examples || []).map(abs).join(', ')}.
- One fact, one home: never restate what memory already holds; propose only NEW or CORRECTIVE facts.
- Never invent DOIs, page numbers, function names or defaults. Unverifiable → write "unverified". Your own inference → label "inference (not in paper)".
`

const VERIFY_HOW = V.language
  ? `Verify implementation claims (calls/args/defaults/behaviour) against the INSTALLED ${V.language} packages: ${V.how || ''}. Write scripts to <scratchdir>/<name> and run: ${V.run || ''} (literal paths). ${V.lib_note || ''} Not installed → package docs via WebSearch if available, else "unverified".`
  : 'No runtime verification configured; mark package-level claims "unverified" unless documented in the paper.'

function readHow(p) {
  const lines = []
  if (p.pdf && p.pdf.path) lines.push(`Local PDF: ${abs(p.pdf.path)} — read it with the Read tool (pages parameter, max 20 pages per call; read ALL pages).`)
  if (p.pdf && p.pdf.paperpile_id) lines.push(`Paperpile reference id ${p.pdf.paperpile_id} — load mcp__plugin_paperpile_paperpile__get_text_content via ToolSearch and page through all pages${p.pdf.path ? ' (fallback / for searching)' : ''}; get_references_from_library (citekeys ["${p.citekey}"]) for citation/DOI/abstract metadata.`)
  lines.push('Tables/symbols garbled in text → check the page image (Read on the PDF page or Paperpile get_page_images).')
  return lines.join('\n')
}

const ATOMIZE_SCHEMA = {
  type: 'object',
  properties: {
    citekey: { type: 'string' },
    status: { type: 'string', enum: ['ok', 'no_access', 'partial'] },
    pages_read: { type: 'string', description: 'e.g. "1-14 of 14, supp not attached"' },
    already_in_memory: { type: 'array', items: { type: 'string' } },
    edits: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string', description: '<citekey>-e<N>' },
      slug: { type: 'string' }, folder: { type: 'string', enum: FOLDERS },
      action: { type: 'string', enum: ['add', 'replace', 'flag_wrong'] },
      old_text: { type: 'string', description: 'exact existing line(s) for replace/flag_wrong; empty for add' },
      text: { type: 'string' },
      source: { type: 'string', description: '<citekey> p.N (+ pkg docs if used)' },
    }, required: ['id','slug','folder','action','text','source'] } },
    new_atoms: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string', description: '<citekey>-n<N>' },
      slug: { type: 'string' }, folder: { type: 'string', enum: FOLDERS },
      type: { type: 'string', enum: P.atom_types && P.atom_types.length ? P.atom_types : ['general-fact'] },
      description: { type: 'string' },
      atom_kind: { type: 'string', description: 'REQUIRED when the folder\'s tier defines kinds (profile tiers.<tier>.kinds, e.g. stats: convention|pitfall|reference; domain: platform_fact|data_practice); written as metadata.kind. Omit for methods/style.' },
      body: { type: 'string', description: 'full body markdown incl. final **Source:** line, no frontmatter' },
    }, required: ['id','slug','folder','type','description','body'] } },
    contradictions: { type: 'array', items: { type: 'string' } },
    deferred_candidates: { type: 'array', items: { type: 'string' }, description: 'stats/domain ideas not atomized: "<tier>: <one line> (p.N)"; over-cap proposals "OVER CAP <tier>: <slug> — <one line> (p.N)"' },
    source_md: { type: 'string', description: '<literature_dir>/<citekey>.md: full citation, DOI (from metadata, never invented), citekey, abstract verbatim, 2-line relevance note, code/data availability (repo URLs from paper)' },
    notes: { type: 'string' },
  },
  required: ['citekey','status','pages_read','edits','new_atoms','contradictions','source_md'],
}

const VERDICT_SCHEMA = {
  type: 'object',
  properties: {
    folder: { type: 'string' },
    verdicts: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string' },
      verdict: { type: 'string', enum: ['keep', 'fix', 'drop'] },
      fix_text: { type: 'string', description: 'full corrected text/body when verdict=fix' },
      duplicate_of: { type: 'string' },
      reason: { type: 'string' },
    }, required: ['id','verdict','reason'] } },
    folder_notes: { type: 'string' },
  },
  required: ['folder','verdicts'],
}

function atomizePrompt(p) {
  return `You are atomizing one paper into proposals for the project's topic memory. Do NOT write to memory or anywhere in the project directory; return proposals only via StructuredOutput.

Paper: ${p.citekey} — ${p.title}. Hint: ${p.hint}.

Steps:
1. Read the FULL paper:
${readHow(p)}
If no PDF text is readable, return status "no_access" with empty proposals and say why in notes. Only a supplement available → status "partial".
2. Read ${SCR}/coverage.md (digest of all existing atoms across tiers; "(protected)" = user ruling, "(user convention)" = no paper source) and the existing atoms in the folders this paper touches (ls ${ATOMS}/<folder>). Before drafting, list for yourself what memory already says on this paper's topics.
3. Draft only NEW or CORRECTIVE facts: edits to existing atoms (add/replace/flag_wrong) or new atoms. ${VERIFY_HOW.replace('<scratchdir>', SCR + '/agents/' + p.citekey)}
4. Every proposal carries page-level provenance (${p.citekey} p.N).
${ATOM_SPEC}
Scope: ${P.scope}
Be thorough on what is new, ruthless about redundancy. Return via StructuredOutput.`
}

function verifyPrompt(folder, items) {
  const pdfs = Object.fromEntries(args.papers.map(p => [p.citekey, p.pdf || {}]))
  return `You are an adversarial verifier for proposed memory edits in folder ${folder} (${ATOMS}/${folder}). Proposals come from different per-paper agents. Default stance: skeptical. Do NOT write to memory or anywhere in the project directory; return verdicts only.

For EVERY proposal id below return exactly one verdict (keep | fix | drop):
- Folder verify mode: ${VERIFY_MODE(folder)}${VERIFY_MODE(folder) === 'reasoning' ? ' (statistical logic must hold; code claims run on installed packages; transfer test)' : VERIFY_MODE(folder) === 'reference' ? ' (platform fact vs vendor/package reference + cited page; transfer test; no study findings)' : ''}. Protected atoms (user rulings) take only add / flag_wrong; a replace on one → drop with reason "protected".
- Check claims (numbers, names, args, defaults, assumptions) against the cited PDF pages. PDF locations per citekey (local path → Read tool; paperpile_id → mcp__plugin_paperpile_paperpile__get_text_content via ToolSearch): ${JSON.stringify(pdfs)}. Claim not on the cited page → fix (label as inference or correct the page) or drop.
- ${VERIFY_HOW.replace('<scratchdir>', SCR + '/audit')}
- Redundancy vs existing atoms in the folder (read them) and vs other proposals in this list (same-slug or same-fact: keep the best, drop others with duplicate_of, or fix one into a merged version with a combined Source line).
- Usefulness for the goals; drop filler or off-scope (scope: ${P.scope}).
- Format per spec; slug = filename = name; [[links]] resolve; no rot.
- fix → full corrected text (new atoms: full corrected body) in fix_text.
${ATOM_SPEC}
PROPOSALS (${items.length}):
${JSON.stringify(items, null, 1)}`
}

phase('Atomize')
const results = await pipeline(
  args.papers,
  p => agent(atomizePrompt(p), { label: `atomize:${p.citekey}`, phase: 'Atomize', schema: ATOMIZE_SCHEMA, agentType: 'general-purpose' })
)
const ok = results.filter(Boolean)
const failed = args.papers.filter((p, i) => !results[i]).map(p => p.citekey)
const noAccess = ok.filter(r => r.status === 'no_access').map(r => r.citekey)
log(`Atomized ${ok.length}/${args.papers.length}; failed: ${failed.join(', ') || 'none'}; no_access: ${noAccess.join(', ') || 'none'}`)

// Barrier justified: cross-paper dedupe per folder needs all proposals.
const byFolder = {}
for (const r of ok) {
  for (const e of r.edits || []) (byFolder[e.folder] = byFolder[e.folder] || []).push({ kind: 'edit', citekey: r.citekey, ...e })
  for (const n of r.new_atoms || []) (byFolder[n.folder] = byFolder[n.folder] || []).push({ kind: 'new_atom', citekey: r.citekey, ...n })
}
const folders = Object.keys(byFolder)
log(`Proposals by folder: ${folders.map(f => f + '=' + byFolder[f].length).join(', ')}`)

phase('Verify')
const verified = await pipeline(
  folders,
  f => agent(verifyPrompt(f, byFolder[f]), { label: `verify:${f}`, phase: 'Verify', schema: VERDICT_SCHEMA, agentType: 'general-purpose' })
    .then(v => ({ folder: f, verdicts: v }), e => ({ folder: f, error: String(e && e.message || e) }))
)

const pdfOf = Object.fromEntries(args.papers.map(p => [p.citekey, p.pdf || {}]))
return { papers: ok.map(r => ({ ...r, pdf: pdfOf[r.citekey] })), failed, noAccess, byFolder, verified }
