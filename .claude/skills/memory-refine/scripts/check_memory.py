"""Memory integrity check. Run from project root: python3 -I <path>/check_memory.py <profile.json>
Per tier (profile `tiers`; legacy profile without `tiers` -> atom_root only): atoms == index lines; no orphans/duplicates;
name == slug; slug unique across tiers; **Source:** lines: tier source "required" -> exactly 1, "optional" -> at most 1;
tier with `kinds` -> metadata.kind present and one of them (KIND); [[snake_case]] links resolve to shared memory
(code spans/fences skipped); shared atom linking into projects/ -> ROT LINK; every cited citekey has
<literature_dir>/<citekey>.md with a PDF: line; no slug in both atoms and graveyard.
projects/<p>/ (never shared memory, never counted above): own MEMORY.md lines <-> files, name == slug, links resolve to
shared memory or the same project; slug shadowing a shared slug -> warned.
Identical copy in lit-harvest/scripts and memory-refine/scripts — change both."""
import json, os, re, sys, collections
P = json.load(open(sys.argv[1]))
MR, INDEX, LIT = P['memory_root'].rstrip('/'), P['index'], P['literature_dir']
GRAVE = P.get('graveyard_root')
PROJ = MR + '/projects'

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

def walk(roots, skip=None):
    out = collections.defaultdict(list)
    for r in roots:
        if r and os.path.isdir(r):
            for dp, dn, fn in os.walk(r):
                if skip:
                    dn[:] = [d for d in dn if os.path.normpath(os.path.join(dp, d)) != os.path.normpath(skip)]
                for f in fn:
                    if f.endswith('.md') and f != 'MEMORY.md':
                        out[f[:-3]].append(os.path.join(dp, f))
    return out
atoms, tier_of = {}, {}
for k, t in T.items():
    for s, ps in walk([t['root']], skip=PROJ).items():
        for p in ps:
            if s in atoms:
                print('DUPLICATE SLUG across memory:', s, atoms[s], p)
            atoms[s], tier_of[s] = p, k
shared_linkable = set(atoms) | set(walk([MR] + P.get('readonly_memory', []), skip=PROJ))
project_slugs = set(walk([PROJ]))
def strip_code(t):
    return re.sub(r'`[^`\n]*`', '', re.sub(r'```.*?```', '', t, flags=re.S))
def links(txt):
    return sorted(set(re.findall(r'\[\[([a-z][a-z0-9_]+)\]\]', strip_code(txt))))
def frontmatter(txt):
    m = re.match(r'---\n(.*?)\n---', txt, flags=re.S)
    return m.group(1) if m else ''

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
    fm = frontmatter(txt)
    m = re.search(r'^name: (.*)$', fm, flags=re.M)
    if not m or m.group(1).strip() != s:
        print('NAME MISMATCH', s)
    kinds = T[tier_of[s]].get('kinds') or {}
    km = re.search(r'^\s+kind:\s*(\S+)\s*$', fm, flags=re.M)
    if kinds and (not km or km.group(1) not in kinds):
        print(f'KIND {km.group(1) if km else "missing"} (tier {tier_of[s]}: {"|".join(kinds)})', s)
    elif not kinds and km:
        print(f'KIND UNEXPECTED {km.group(1)} (tier {tier_of[s]} defines no kinds)', s)
    src = re.findall(r'^\*\*Source:\*\*(.*)$', txt, flags=re.M)
    need = T[tier_of[s]].get('source', 'required')
    if (need == 'required' and len(src) != 1) or len(src) > 1:
        print(f'SOURCE LINES = {len(src)} ({need})', s)
    for line in src:
        cited |= set(re.findall(r'\b([A-Z][A-Za-z-]+\d{4}[a-z]?-[a-z0-9]{2})\b', line))
    for l in links(txt):
        if l in shared_linkable:
            continue
        print('ROT LINK (shared -> projects/)' if l in project_slugs else 'DANGLING', s, l)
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

# project memory health (read-only; per-project index, names, links)
if os.path.isdir(PROJ):
    for proj in sorted(d for d in os.listdir(PROJ) if os.path.isdir(os.path.join(PROJ, d))):
        pr = os.path.join(PROJ, proj)
        pa = {s: ps[0] for s, ps in walk([pr]).items()}
        pidx_path = os.path.join(pr, 'MEMORY.md')
        issues = []
        if os.path.exists(pidx_path):
            ptargets = re.findall(r'\]\(([^)]+\.md)\)', open(pidx_path).read())
            ptargets = [t for t in ptargets if not t.startswith(('http', '../'))]
            issues += [f'not indexed: {s}' for s in sorted(set(pa) - {t.split("/")[-1][:-3] for t in ptargets})]
            issues += [f'index line w/o file: {t}' for t in ptargets if not os.path.exists(os.path.join(pr, t))]
        elif pa:
            issues.append('MEMORY.md missing')
        for s, p in sorted(pa.items()):
            txt = open(p).read()
            m = re.search(r'^name: (.*)$', frontmatter(txt), flags=re.M)
            if not m or m.group(1).strip() != s:
                issues.append(f'NAME MISMATCH {s}')
            if s in atoms:
                issues.append(f'shadows shared slug {s}')
            for l in links(txt):
                if l not in shared_linkable and l not in pa:
                    issues.append(f'DANGLING {s} -> {l}')
        print(f'project {proj}: atoms {len(pa)} |', 'OK' if not issues else '; '.join(issues))
else:
    print('projects: none')
