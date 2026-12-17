"""Memory integrity check. Run from project root: python3 -I <path>/check_memory.py <profile.json>
Per tier (profile `tiers`; legacy profile without `tiers` -> atom_root only): atoms == index lines; no orphans/duplicates;
name == slug; slug unique across tiers; **Source:** lines: tier source "required" -> exactly 1, "optional" -> at most 1;
[[snake_case]] links resolve (anywhere under memory_root; code spans/fences skipped); every cited citekey has
<literature_dir>/<citekey>.md with a PDF: line; no slug in both atoms and graveyard.
Identical copy in lit-harvest/scripts and memory-refine/scripts — change both."""
import json, os, re, sys, collections
P = json.load(open(sys.argv[1]))
MR, INDEX, LIT = P['memory_root'].rstrip('/'), P['index'], P['literature_dir']
GRAVE = P.get('graveyard_root')

def load_tiers(P):
    T = P.get('tiers')
    if not T:
        name = P.get('index_link_prefix') or os.path.relpath(P['atom_root'], MR)
        T = {name: {'root': P['atom_root'], 'verify': 'pdf', 'source': 'required'}}
    for k, t in T.items():
        t.setdefault('root', MR + '/' + k)
        t['rel'] = os.path.relpath(t['root'], MR)
    return T
T = load_tiers(P)

def walk(roots):
    out = collections.defaultdict(list)
    for r in roots:
        if r and os.path.isdir(r):
            for dp, dn, fn in os.walk(r):
                for f in fn:
                    if f.endswith('.md') and f != 'MEMORY.md':
                        out[f[:-3]].append(os.path.join(dp, f))
    return out
atoms, tier_of = {}, {}
for k, t in T.items():
    for s, ps in walk([t['root']]).items():
        for p in ps:
            if s in atoms:
                print('DUPLICATE SLUG across memory:', s, atoms[s], p)
            atoms[s], tier_of[s] = p, k
linkable = set(atoms) | set(walk([MR] + P.get('readonly_memory', [])))
def strip_code(t):
    return re.sub(r'`[^`\n]*`', '', re.sub(r'```.*?```', '', t, flags=re.S))

idx = open(INDEX).read()
base = os.path.dirname(INDEX)
rels = '|'.join(re.escape(t['rel']) for t in T.values())
targets = re.findall(r'\]\(((?:' + rels + r')/[^)]+\.md)\)', idx)
tset = {t.split('/')[-1][:-3] for t in targets}
print('atoms', len(atoms), '| index lines', len(targets), '|', dict(collections.Counter(tier_of.values())))
print('not indexed:', sorted(set(atoms) - tset))
print('index lines w/o file:', [t for t in targets if not os.path.exists(os.path.join(base, t))])
print('duplicate index lines:', sorted({t for t in targets if targets.count(t) > 1}))
cited = set()
for s, p in sorted(atoms.items()):
    txt = open(p).read()
    m = re.search(r'^name: (.*)$', txt, flags=re.M)
    if not m or m.group(1).strip() != s:
        print('NAME MISMATCH', s)
    src = re.findall(r'^\*\*Source:\*\*(.*)$', txt, flags=re.M)
    need = T[tier_of[s]].get('source', 'required')
    if (need == 'required' and len(src) != 1) or len(src) > 1:
        print(f'SOURCE LINES = {len(src)} ({need})', s)
    for line in src:
        cited |= set(re.findall(r'\b([A-Z][A-Za-z-]+\d{4}[a-z]?-[a-z0-9]{2})\b', line))
    for l in sorted(set(re.findall(r'\[\[([a-z][a-z0-9_]+)\]\]', strip_code(txt)))):
        if l not in linkable:
            print('DANGLING', s, l)
missing_lit, no_pdf = [], []
for c in sorted(cited):
    f = f'{LIT}/{c}.md'
    if not os.path.exists(f):
        missing_lit.append(c)
    elif not re.search(r'^PDF:', open(f).read(), flags=re.M):
        no_pdf.append(c)
print('cited citekeys without literature file:', missing_lit)
print('literature files without PDF: line:', no_pdf)
if GRAVE and os.path.isdir(GRAVE):
    print('in both atoms and graveyard:', sorted(set(walk([GRAVE])) & set(atoms)))
