export const meta = {
  name: 'lit-atomize',
  description: 'Atomize papers (full PDF) into memory-atom proposals per harvest profile, then adversarially verify per memory folder',
  whenToUse: 'lit-harvest step 6; args {root, scratch, date, profile, folders, papers:[{citekey,title,hint,pdf:{path?,paperpile_id?}}]}',
  phases: [
    { title: 'Atomize', detail: 'one agent per paper, reads the full PDF' },
    { title: 'Verify', detail: 'one adversarial verifier per touched memory folder' },
  ],
}

// args.root = absolute project root; args.scratch = absolute scratch dir; args.date = YYYY-MM-DD
// args.profile = parsed harvest_profile.json; args.folders = existing atom folder names (main lists them)
const P = args.profile
const ROOT = args.root
const SCR = args.scratch
const DATE = args.date
const abs = p => p.startsWith('/') ? p : ROOT + '/' + p
const ATOMS = abs(P.atom_root)
const FOLDERS = args.folders
const V = P.verify || {}

const kinds = Object.entries(P.atom_kinds || {}).map(([k, d]) => `<topic>_${k} (${d})`).join('; ')
const ATOM_SPEC = `
ATOM SPEC (atoms live in ${ATOMS}/<folder>/<slug>.md; folders: ${FOLDERS.join(', ')}; index ${abs(P.index)}):
- Goals: ${P.goals}
- Atom kinds per topic: ${kinds}.
- File format: YAML frontmatter with name (== slug == filename without .md), description (one dense line), metadata: type (one of ${(P.atom_types || []).join(' | ')}). Body = terse bullet fragments, no filler; never compress names, numbers, thresholds, caveats, reasons. Exactly one last line: **Source:** <citekey> p.N[; <citekey2> p.M] (PDF page numbers); package facts add "pkg docs <pkg> <version> (verified ${DATE})".
- User-modifiable choices marked inline **Modifiable:**.
- [[slug]] links only to slugs that exist in ${ATOMS} (or ${(P.readonly_memory || []).map(abs).join(', ') || 'none'}) or that you propose in this same output.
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
      slug: { type: 'string' }, folder: { type: 'string' },
      action: { type: 'string', enum: ['add', 'replace', 'flag_wrong'] },
      old_text: { type: 'string', description: 'exact existing line(s) for replace/flag_wrong; empty for add' },
      text: { type: 'string' },
      source: { type: 'string', description: '<citekey> p.N (+ pkg docs if used)' },
    }, required: ['id','slug','folder','action','text','source'] } },
    new_atoms: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string', description: '<citekey>-n<N>' },
      slug: { type: 'string' }, folder: { type: 'string' },
      type: { type: 'string', enum: P.atom_types && P.atom_types.length ? P.atom_types : ['general-fact'] },
      description: { type: 'string' },
      body: { type: 'string', description: 'full body markdown incl. final **Source:** line, no frontmatter' },
    }, required: ['id','slug','folder','type','description','body'] } },
    contradictions: { type: 'array', items: { type: 'string' } },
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
2. Read ${SCR}/coverage.md (digest of all existing atoms) and the existing atoms in the folders this paper touches (ls ${ATOMS}/<folder>). Before drafting, list for yourself what memory already says on this paper's topics.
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
- Check claims (numbers, names, args, defaults, assumptions) against the cited PDF pages. PDF locations per citekey (local path → Read tool; paperpile_id → mcp__plugin_paperpile_paperpile__get_text_content via ToolSearch): ${JSON.stringify(pdfs)}. Claim not on the cited page → fix (label as inference or correct the page) or drop.
- ${VERIFY_HOW.replace('<scratchdir>', SCR + '/audit')}
- Redundancy vs existing atoms in the folder (read them) and vs other proposals in this list (same-slug or same-fact: keep the best, drop others with duplicate_of, or fix one into a merged version with a combined Source line).
- Usefulness for the goals; drop filler or off-scope (scope: ${P.scope}).
- Format per spec; slug = filename = name; [[links]] resolve.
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
