"""lit-harvest steps 7/9. Run from project root.
Stage:  python3 -I <scratch>/merge_atomize.py <profile.json> <workflow_output_file>
Apply:  python3 -I <scratch>/merge_atomize.py <profile.json> <workflow_output_file> --apply
Stage writes <scratch>/merge/atoms/<folder>/<slug>.md + <scratch>/merge/report.txt (scratch = this script's dir).
Apply copies staged files (incl. hand fixes) into atom_root, adds index lines, writes <literature_dir>/<citekey>.md (+ PDF line)."""
import json, os, re, sys, shutil, collections

PROF = json.load(open(sys.argv[1]))
ATOMS, INDEX, LIT = PROF['atom_root'], PROF['index'], PROF['literature_dir']
PREFIX = PROF.get('index_link_prefix', os.path.basename(ATOMS.rstrip('/')))
LINKABLE = [ATOMS] + PROF.get('readonly_memory', [])
SCR = os.path.dirname(os.path.abspath(__file__))
STAGE = SCR + '/merge'
APPLY = '--apply' in sys.argv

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
    print(p['citekey'], p['status'], '|', p['pages_read'], '| edits', len(p['edits']), 'new', len(p['new_atoms']), 'contra', len(p['contradictions']))
for f, l in res['byFolder'].items():
    print(f, dict(collections.Counter(verd.get(i['id'], {}).get('verdict', 'MISSING') for i in l)))

def walk_slugs(roots):
    return {f[:-3]: os.path.join(dp, f) for r in roots if os.path.isdir(r) for dp, dn, fn in os.walk(r) for f in fn if f.endswith('.md')}
existing = walk_slugs([ATOMS])
linkable = set(walk_slugs(LINKABLE))
report, staged = [], {}

def src_merge(text, source):
    lines = text.rstrip('\n').split('\n')
    idx = max([i for i, l in enumerate(lines) if l.startswith('**Source:**')], default=None)
    if idx is None:
        lines += ['', '**Source:** ' + source]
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

for i in items:  # new atoms first
    if i['kind'] != 'new_atom':
        continue
    body = pick(i, 'body')
    if body is None:
        continue
    slug = i['slug']
    body = re.sub(r'^---\n.*?\n---\n', '', body.lstrip(), flags=re.S)
    if slug in existing or slug in staged:
        report.append(f'COLLISION new atom {slug} ({i["id"]}) -> skipped'); continue
    fm = f"---\nname: {slug}\ndescription: {i['description']}\nmetadata:\n  type: {i['type']}\n---\n\n"
    staged[slug] = (i['folder'], fm + body.strip() + '\n', True)

for i in items:  # then edits, in order
    if i['kind'] != 'edit':
        continue
    text = pick(i, 'text')
    if text is None:
        continue
    slug = i['slug']
    if slug in staged:
        folder, cur, isnew = staged[slug]
    elif slug in existing:
        folder, cur, isnew = os.path.basename(os.path.dirname(existing[slug])), open(existing[slug]).read(), False
    else:
        report.append(f'UNRESOLVED edit {i["id"]}: slug {slug} does not exist'); continue
    if i['action'] == 'add':
        cur = insert_before_source(cur, text)
    else:
        old = (i.get('old_text') or '').strip()
        if old and old in cur:
            cur = cur.replace(old, text.strip(), 1)
        else:
            report.append(f'UNRESOLVED {i["action"]} {i["id"]} on {slug}: old_text not found -> appended, CHECK')
            cur = insert_before_source(cur, text)
    staged[slug] = (folder, src_merge(cur, i['source']), isnew)

allslugs = linkable | set(staged)
for slug, (folder, text, isnew) in staged.items():
    for l in set(re.findall(r'\[\[([a-z][a-z0-9_]+)\]\]', text)):  # snake_case only; code like x[[1]] ignored
        if l not in allslugs:
            report.append(f'DANGLING [[{l}]] in {slug} (check: code false positive?)')
    if len(re.findall(r'^\*\*Source:\*\*', text, flags=re.M)) != 1:
        report.append(f'SOURCE LINES != 1 in {slug}')
for p in res['papers']:
    if p['status'] != 'no_access' and not (p.get('pdf') or {}).get('path') and not (p.get('pdf') or {}).get('paperpile_id'):
        report.append(f'NO PDF RECORD for {p["citekey"]} -> must have a readable PDF before apply')
report.insert(0, f'staged: {sum(s[2] for s in staged.values())} new, {sum(not s[2] for s in staged.values())} edited')

if not APPLY:
    shutil.rmtree(STAGE, ignore_errors=True)
    for slug, (folder, text, isnew) in staged.items():
        os.makedirs(f'{STAGE}/atoms/{folder}', exist_ok=True)
        open(f'{STAGE}/atoms/{folder}/{slug}.md', 'w').write(text)
    open(f'{STAGE}/report.txt', 'w').write('\n'.join(report) + '\n')
    print('\n'.join(report)); sys.exit(0)

newlines = {}
for dp, dn, fn in os.walk(STAGE + '/atoms'):
    for f in fn:
        folder, slug = os.path.basename(dp), f[:-3]
        dst = f'{ATOMS}/{folder}/{f}'
        isnew = not os.path.exists(dst)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(dp, f), dst)
        if isnew:
            desc = re.search(r'^description: (.*)$', open(dst).read(), flags=re.M).group(1)
            hook = desc if len(desc) <= 160 else desc[:157].rsplit(' ', 1)[0] + '…'
            newlines.setdefault(folder, []).append(f'- [{slug.replace("_", " ")}]({PREFIX}/{folder}/{slug}.md) — {hook}')
idx = open(INDEX).read().split('\n')
for folder, lines in newlines.items():
    if f'### {folder}' not in idx:
        print('NO INDEX HEADING for', folder, '-> add by hand:'); print('\n'.join(lines)); continue
    j = idx.index(f'### {folder}') + 1
    while j < len(idx) and idx[j].startswith('- '):
        j += 1
    idx[j:j] = sorted(lines)
open(INDEX, 'w').write('\n'.join(idx))
os.makedirs(LIT, exist_ok=True)
for p in res['papers']:
    if p['status'] == 'no_access':
        continue
    pdf = p.get('pdf') or {}
    loc = '; '.join(x for x in [f'local {pdf["path"]}' if pdf.get('path') else '', f'Paperpile reference id {pdf["paperpile_id"]}' if pdf.get('paperpile_id') else ''] if x)
    open(f'{LIT}/{p["citekey"]}.md', 'w').write(p['source_md'].strip() + f'\n\nPDF: {loc or "MISSING"} (pages read: {p["pages_read"]})\n')
print('applied; index lines added:', sum(len(v) for v in newlines.values()))
