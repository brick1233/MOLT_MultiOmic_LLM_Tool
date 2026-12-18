"""lit-harvest steps 7/9. Run from project root.
Stage:  python3 -I <scratch>/merge_atomize.py <profile.json> <workflow_output_file>
Apply:  python3 -I <scratch>/merge_atomize.py <profile.json> <workflow_output_file> --apply
Stage writes <scratch>/merge/atoms/<folder>/<slug>.md + <scratch>/merge/report.txt (+ merge/needs_user.json) (scratch = this script's dir).
Apply copies staged files (incl. hand fixes) into the memory tree, adds index lines (under `## <tier>` / `### <sub>`),
writes <literature_dir>/<citekey>.md (+ PDF line), appends NEEDS_USER items to <memory_root>/memory_discrepancies_for_review.md.
Profile `tiers`: folders = paths relative to memory_root; `harvest: never` tiers refused; protected atoms (metadata type in
`protected_types`, or a "user ruling" line) take only add / flag_wrong — replace -> NEEDS_USER. Legacy profile -> atom_root only.
New atoms REFUSED when: subfolder of a `layout: flat` tier; target `## tier` / `### sub` index heading missing; tier has
`kinds` and `atom_kind` not among them. `atom_kind` -> frontmatter `metadata.kind`."""
import json, os, re, sys, shutil, collections, datetime

PROF = json.load(open(sys.argv[1]))
INDEX, LIT = PROF['index'], PROF['literature_dir']
MR = PROF['memory_root'].rstrip('/')
TIERS = PROF.get('tiers')
BASE = MR if TIERS else PROF['atom_root']
LEGACY_PREFIX = PROF.get('index_link_prefix', os.path.basename(PROF['atom_root'].rstrip('/')))
PROTECTED_TYPES = set(PROF.get('protected_types', ['rule', 'user-feedback']))
SCR = os.path.dirname(os.path.abspath(__file__))
STAGE = SCR + '/merge'
APPLY = '--apply' in sys.argv
TODAY = datetime.date.today().isoformat()

def tier_of(folder):
    if not TIERS:
        return None
    for k, t in TIERS.items():
        r = os.path.relpath(t.get('root', MR + '/' + k), MR)
        if folder == r or folder.startswith(r + '/'):
            return k
    return None

def tier_cfg(folder):
    k = tier_of(folder)
    return TIERS[k] if k else {'harvest': 'on', 'source': 'required'}

txt = open(sys.argv[2]).read()
res = json.loads(txt[txt.find('{'):])
res = res.get('result', res)  # workflow output = {summary, agentCount, logs, result}
if isinstance(res, str):
    res = json.loads(res)

verd = {}
for v in res['verified']:
    if 'error' in v:
        print('VERIFY ERROR', v['folder'], v['error']); continue
    for x in v['verdicts']['verdicts']:
        verd[x['id']] = x
items = [i for f in res['byFolder'].values() for i in f]

print('failed', res['failed'], 'noAccess', res['noAccess'])
for p in res['papers']:
    print(p['citekey'], p['status'], '|', p['pages_read'], '| edits', len(p['edits']), 'new', len(p['new_atoms']), 'contra', len(p['contradictions']),
          '| deferred', len(p.get('deferred_candidates') or []))
for f, l in res['byFolder'].items():
    print(f, dict(collections.Counter(verd.get(i['id'], {}).get('verdict', 'MISSING') for i in l)))

def walk_slugs(roots):
    return {f[:-3]: os.path.join(dp, f) for r in roots if os.path.isdir(r) for dp, dn, fn in os.walk(r) for f in fn
            if f.endswith('.md') and f != 'MEMORY.md'}
tier_roots = [t.get('root', MR + '/' + k) for k, t in TIERS.items()] if TIERS else [PROF['atom_root']]
existing = walk_slugs(tier_roots)
linkable = set(walk_slugs([MR] + PROF.get('readonly_memory', [])))
report, staged, needs_user = [], {}, []

def is_protected(text):
    m = re.search(r'^  type: (.*)$', text, flags=re.M)
    return bool((m and m.group(1).strip() in PROTECTED_TYPES) or re.search(r'user ruling', text, flags=re.I))

def src_merge(text, source, folder):
    lines = text.rstrip('\n').split('\n')
    idx = max([i for i, l in enumerate(lines) if l.startswith('**Source:**')], default=None)
    if idx is None:
        pre = '' if tier_cfg(folder).get('source', 'required') == 'required' else f'user convention (pre-{TODAY}); '
        lines += ['', '**Source:** ' + pre + source]
    elif source.strip() not in lines[idx]:
        lines[idx] = lines[idx].rstrip() + '; ' + source.strip()
    return '\n'.join(lines) + '\n'

def insert_before_source(text, add):
    lines = text.rstrip('\n').split('\n')
    idx = max([i for i, l in enumerate(lines) if l.startswith('**Source:**')], default=len(lines))
    j = idx
    while j > 0 and lines[j - 1].strip() == '':
        j -= 1
    return '\n'.join(lines[:j] + add.rstrip('\n').split('\n') + [''] + lines[idx:]) + '\n'

def pick(i, key):
    v = verd.get(i['id'])
    if v is None:
        report.append(f'UNVERIFIED {i["id"]} (no verdict) -> skipped'); return None
    if v['verdict'] == 'drop':
        return None
    return v['fix_text'] if v['verdict'] == 'fix' and v.get('fix_text') else i[key]

def refused(i):
    if tier_cfg(i['folder']).get('harvest', 'never') == 'never':
        report.append(f'REFUSED {i["id"]}: tier {tier_of(i["folder"])} is harvest=never ({i["folder"]})'); return True
    if TIERS and tier_of(i['folder']) is None:
        report.append(f'REFUSED {i["id"]}: folder {i["folder"]} not in any tier'); return True
    return False

INDEX_LINES = [l.strip() for l in open(INDEX).read().split('\n')]
def placement_ok(i):
    """new atoms only: flat tier -> no subfolder; target index heading must exist (else the atom would be unindexed)."""
    if not TIERS:
        return True
    k = tier_of(i['folder'])
    t = TIERS[k]
    rel = os.path.relpath(t.get('root', MR + '/' + k), MR)
    sub = i['folder'][len(rel) + 1:] if i['folder'] != rel else ''
    if sub and t.get('layout', 'nested') == 'flat':
        report.append(f'REFUSED {i["id"]}: tier {k} is layout=flat, no subfolder {i["folder"]}'); return False
    if f'## {rel}' not in INDEX_LINES or (sub and f'### {sub.split("/")[0]}' not in INDEX_LINES):
        report.append(f'REFUSED {i["id"]}: no index heading for {i["folder"]} -> add the heading (user) first'); return False
    kinds = t.get('kinds') or {}
    if kinds and i.get('atom_kind') not in kinds:
        report.append(f'REFUSED {i["id"]}: atom_kind {i.get("atom_kind")!r} not in tier {k} kinds {sorted(kinds)}'); return False
    return True

for i in items:  # new atoms first
    if i['kind'] != 'new_atom' or refused(i) or not placement_ok(i):
        continue
    body = pick(i, 'body')
    if body is None:
        continue
    slug = i['slug']
    body = re.sub(r'^---\n.*?\n---\n', '', body.lstrip(), flags=re.S)
    if slug in existing or slug in staged:
        report.append(f'COLLISION new atom {slug} ({i["id"]}) -> skipped'); continue
    kind = f"\n  kind: {i['atom_kind']}" if i.get('atom_kind') else ''
    fm = f"---\nname: {slug}\ndescription: {i['description']}\nmetadata:\n  type: {i['type']}{kind}\n---\n\n"
    staged[slug] = (i['folder'], fm + body.strip() + '\n', True)

for i in items:  # then edits, in order
    if i['kind'] != 'edit' or refused(i):
        continue
    text = pick(i, 'text')
    if text is None:
        continue
    slug = i['slug']
    if slug in staged:
        folder, cur, isnew = staged[slug]
    elif slug in existing:
        folder, cur, isnew = os.path.relpath(os.path.dirname(existing[slug]), BASE), open(existing[slug]).read(), False
    else:
        report.append(f'UNRESOLVED edit {i["id"]}: slug {slug} does not exist'); continue
    if tier_cfg(folder).get('harvest', 'never') == 'never':
        report.append(f'REFUSED {i["id"]}: {slug} lives in harvest=never tier'); continue
    if not isnew and is_protected(cur) and i['action'] == 'replace':
        needs_user.append({'id': i['id'], 'slug': slug, 'old_text': i.get('old_text', ''), 'proposed': text, 'source': i['source']})
        report.append(f'NEEDS_USER {i["id"]}: replace on protected (user-ruling) atom {slug} -> not applied'); continue
    if i['action'] == 'add':
        cur = insert_before_source(cur, text)
    else:
        old = (i.get('old_text') or '').strip()
        if old and old in cur:
            cur = cur.replace(old, text.strip(), 1)
        else:
            report.append(f'UNRESOLVED {i["action"]} {i["id"]} on {slug}: old_text not found -> appended, CHECK')
            cur = insert_before_source(cur, text)
    staged[slug] = (folder, src_merge(cur, i['source'], folder), isnew)

allslugs = linkable | set(staged)
for slug, (folder, text, isnew) in staged.items():
    for l in set(re.findall(r'\[\[([a-z][a-z0-9_]+)\]\]', text)):  # snake_case only; code like x[[1]] ignored
        if l not in allslugs:
            report.append(f'DANGLING [[{l}]] in {slug} (check: code false positive?)')
    n_src = len(re.findall(r'^\*\*Source:\*\*', text, flags=re.M))
    if n_src > 1 or (n_src != 1 and tier_cfg(folder).get('source', 'required') == 'required'):
        report.append(f'SOURCE LINES = {n_src} in {slug}')
for p in res['papers']:
    if p['status'] != 'no_access' and not (p.get('pdf') or {}).get('path') and not (p.get('pdf') or {}).get('paperpile_id'):
        report.append(f'NO PDF RECORD for {p["citekey"]} -> must have a readable PDF before apply')
    for d in p.get('deferred_candidates') or []:
        report.append(f'{"OVER-CAP" if d.startswith("OVER CAP") else "DEFERRED"} {p["citekey"]}: {d}')
report.insert(0, f'staged: {sum(s[2] for s in staged.values())} new, {sum(not s[2] for s in staged.values())} edited | per tier: '
                 + str(dict(collections.Counter(tier_of(s[0]) or 'atom_root' for s in staged.values()))) + f' | needs_user: {len(needs_user)}')

if not APPLY:
    shutil.rmtree(STAGE, ignore_errors=True)
    for slug, (folder, text, isnew) in staged.items():
        os.makedirs(f'{STAGE}/atoms/{folder}', exist_ok=True)
        open(f'{STAGE}/atoms/{folder}/{slug}.md', 'w').write(text)
    os.makedirs(STAGE, exist_ok=True)
    json.dump(needs_user, open(f'{STAGE}/needs_user.json', 'w'), indent=1)
    open(f'{STAGE}/report.txt', 'w').write('\n'.join(report) + '\n')
    print('\n'.join(report)); sys.exit(0)

def index_insert(idx, folder, line):
    """legacy: under `### <folder>`; tiers: under `## <tier>` (flat) or `## <tier>` > `### <sub>` (nested)."""
    if not TIERS:
        if f'### {folder}' not in idx:
            return False
        j = idx.index(f'### {folder}') + 1
        while j < len(idx) and idx[j].startswith('- '):
            j += 1
        idx[j:j] = [line]
        return True
    k = tier_of(folder)
    rel = os.path.relpath(TIERS[k].get('root', MR + '/' + k), MR)
    sub = folder[len(rel) + 1:] if folder != rel else ''
    i = next((j for j, l in enumerate(idx) if l.strip() == f'## {rel}'), None)
    if i is None:
        return False
    end = next((j for j in range(i + 1, len(idx)) if idx[j].startswith('## ')), len(idx))
    if sub:
        i = next((j for j in range(i + 1, end) if idx[j].strip() == f'### {sub.split("/")[0]}'), None)
        if i is None:
            return False
    j = i + 1
    while j < end and not idx[j].startswith('- ') and not idx[j].startswith('#'):
        j += 1
    while j < end and idx[j].startswith('- '):
        j += 1
    idx[j:j] = [line]
    return True

idx = open(INDEX).read().split('\n')
added = 0
for dp, dn, fn in os.walk(STAGE + '/atoms'):
    for f in fn:
        folder, slug = os.path.relpath(dp, STAGE + '/atoms'), f[:-3]
        dst = f'{BASE}/{folder}/{f}'
        isnew = not os.path.exists(dst)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(dp, f), dst)
        if isnew:
            desc = re.search(r'^description: (.*)$', open(dst).read(), flags=re.M).group(1)
            hook = desc if len(desc) <= 160 else desc[:157].rsplit(' ', 1)[0] + '…'
            link = f'{folder}/{slug}.md' if TIERS else f'{LEGACY_PREFIX}/{folder}/{slug}.md'
            line = f'- [{slug.replace("_", " ")}]({link}) — {hook}'
            if index_insert(idx, folder, line):
                added += 1
            else:
                print('NO INDEX HEADING for', folder, '-> add by hand:', line)
open(INDEX, 'w').write('\n'.join(idx))
nu = json.load(open(f'{STAGE}/needs_user.json')) if os.path.exists(f'{STAGE}/needs_user.json') else []
disc = f'{MR}/memory_discrepancies_for_review.md'
if nu and os.path.exists(disc):
    open(disc, 'a').write('\n' + '\n'.join(f'- lit-harvest {TODAY} NEEDS_USER {x["slug"]}: paper proposes replacing "{x["old_text"][:120]}" with "{x["proposed"][:160]}" ({x["source"]})' for x in nu) + '\n')
    print('needs_user appended to', disc, len(nu))
elif nu:
    print('NEEDS_USER (no discrepancies file):', json.dumps(nu, indent=1))
os.makedirs(LIT, exist_ok=True)
for p in res['papers']:
    if p['status'] == 'no_access':
        continue
    pdf = p.get('pdf') or {}
    loc = '; '.join(x for x in [f'local {pdf["path"]}' if pdf.get('path') else '', f'Paperpile reference id {pdf["paperpile_id"]}' if pdf.get('paperpile_id') else ''] if x)
    open(f'{LIT}/{p["citekey"]}.md', 'w').write(p['source_md'].strip() + f'\n\nPDF: {loc or "MISSING"} (pages read: {p["pages_read"]})\n')
print('applied; index lines added:', added)
