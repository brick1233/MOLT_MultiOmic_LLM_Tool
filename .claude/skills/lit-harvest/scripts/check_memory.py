"""Memory integrity check. Run from project root: python3 -I <path>/check_memory.py <profile.json>
atoms == index lines; no orphans/duplicates; name == slug; exactly one **Source:** line; [[snake_case]] links resolve
(anywhere under memory_root, incl. projects/; code spans/fences skipped); every cited citekey has <literature_dir>/<citekey>.md with a PDF: line; no slug in both atoms and graveyard."""
import json, os, re, sys
P = json.load(open(sys.argv[1]))
ATOMS, INDEX, LIT = P['atom_root'], P['index'], P['literature_dir']
PREFIX = P.get('index_link_prefix', os.path.basename(ATOMS.rstrip('/')))
GRAVE = P.get('graveyard_root')
def slugs(roots):
    return {f[:-3]: os.path.join(dp, f) for r in roots if r and os.path.isdir(r) for dp, dn, fn in os.walk(r) for f in fn if f.endswith('.md')}
atoms = slugs([ATOMS])
linkable = set(slugs([ATOMS, P.get('memory_root')] + P.get('readonly_memory', [])))
def strip_code(t):
    return re.sub(r'`[^`\n]*`', '', re.sub(r'```.*?```', '', t, flags=re.S))
idx = open(INDEX).read()
targets = re.findall(r'\]\((' + re.escape(PREFIX) + r'/[^)]+\.md)\)', idx)
tset = {t.split('/')[-1][:-3] for t in targets}
base = os.path.dirname(INDEX)
print('atoms', len(atoms), '| index lines', len(targets))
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
    if len(src) != 1:
        print('SOURCE LINES != 1', s)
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
    print('in both atoms and graveyard:', sorted(set(slugs([GRAVE])) & set(atoms)))
