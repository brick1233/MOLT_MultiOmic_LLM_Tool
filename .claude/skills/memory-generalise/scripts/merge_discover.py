"""memory-generalise steps 3 + 4 prep. Run from project root.
Draft:    python3 -I <scratch>/merge_discover.py <profile.json> <scratch> <discover_workflow_output_file>
          -> <scratch>/rot_terms.json (confirmed: [], public: evidence-backed, ask: everything else) + <scratch>/rot_table.md
          Sources merged: audit hits (independent agents) + scan_rot unknown identifiers seen in >=2 atoms or in a hit atom
          + regex hits. Each row says found_by scan | audit | both.
Finalise: python3 -I <scratch>/merge_discover.py <profile.json> <scratch> --finalise
          (after the user moved rows from ask -> confirmed/public and confirmed study_analysis decisions)
          -> <scratch>/rewrite_args.json {terms, atoms: {folder: [slug]}} for memory-generalise.js mode rewrite.
Confirmed tokens live only in <scratch>; never copied into the skill, profile or memory."""
import json, os, re, sys, collections
P = json.load(open(sys.argv[1]))
SCR = sys.argv[2]
MR = P['memory_root'].rstrip('/')
T = P.get('tiers') or {os.path.relpath(P['atom_root'], MR): {'root': P['atom_root']}}

def atoms():
    out = {}
    for k, t in T.items():
        for dp, dn, fn in os.walk(t.get('root', MR + '/' + k)):
            for f in fn:
                if f.endswith('.md') and f != 'MEMORY.md':
                    out[os.path.relpath(os.path.join(dp, f), MR)] = open(os.path.join(dp, f)).read()
    return out

if '--finalise' in sys.argv:
    rt = json.load(open(f'{SCR}/rot_terms.json'))
    A = atoms()
    by = collections.defaultdict(set)
    for c in rt.get('confirmed', []):
        for rel in c.get('atoms', []):
            if rel in A:
                by[os.path.dirname(rel)].add(os.path.basename(rel)[:-3])
        pat = r'(?<![A-Za-z0-9_])' + re.escape(c['token']) + r'(?![A-Za-z0-9_])'
        for rel, txt in A.items():
            if re.search(pat, txt):
                by[os.path.dirname(rel)].add(os.path.basename(rel)[:-3])
    for s in rt.get('study_analysis', []):
        if s.get('decision', 'ask') in ('rename', 'merge', 'confirmed'):
            by[os.path.dirname(s['atom'])].add(os.path.basename(s['atom'])[:-3])
    out = {'terms': {k: rt.get(k, []) for k in ('confirmed', 'public', 'study_analysis', 'run_rules')},
           'atoms': {k: sorted(v) for k, v in sorted(by.items())}}
    json.dump(out, open(f'{SCR}/rewrite_args.json', 'w'), indent=1)
    print('atoms to rewrite:', sum(len(v) for v in out['atoms'].values()), {k: len(v) for k, v in out['atoms'].items()})
    sys.exit()

def is_public(ev):
    ev = (ev or '').strip().lower()
    return bool(ev) and not ev.startswith(('none', 'partial', 'n/a', 'no '))

txt = open(sys.argv[3]).read()
res = json.loads(txt[txt.find('{'):])
res = res.get('result', res)
if isinstance(res, str):
    res = json.loads(res)
scan = json.load(open(f'{SCR}/pattern_hits.json'))
rows = {}
for u in res['units']:
    if 'error' in u:
        print('DISCOVER ERROR', u); continue
    for h in u['hits']:
        r = rows.setdefault(h['token'], {'token': h['token'], 'atoms': set(), 'category': h['category'], 'evidence_public': h['evidence_public'],
                                         'proposed_rewrite': h['proposed_rewrite'], 'found_by': set()})
        r['atoms'].add(h['atom']); r['found_by'].add('audit')
        if is_public(h['evidence_public']):
            r['evidence_public'] = h['evidence_public']
hit_atoms = {a for r in rows.values() for a in r['atoms']}
for i in scan['identifiers']:
    if i.get('known'):
        continue
    if i['token'] in rows:
        rows[i['token']]['found_by'].add('scan'); rows[i['token']]['atoms'] |= set(i['atoms']); continue
    if i['n_atoms'] >= 2 or set(i['atoms']) & hit_atoms:
        rows[i['token']] = {'token': i['token'], 'atoms': set(i['atoms']), 'category': '1?', 'evidence_public': 'none',
                            'proposed_rewrite': '?', 'found_by': {'scan'}}
for h in scan['regex_hits']:
    r = rows.setdefault(h['match'], {'token': h['match'], 'atoms': set(), 'category': h['category'], 'evidence_public': 'none',
                                     'proposed_rewrite': '?', 'found_by': set()})
    r['atoms'].add(h['atom']); r['found_by'].add('scan')
public, ask = [], []
for r in rows.values():
    r = {**r, 'atoms': sorted(r['atoms']), 'found_by': '+'.join(sorted(r['found_by']))}
    (public if is_public(r['evidence_public']) else ask).append(r)
study = [{**s, 'decision': 'ask'} for u in res['units'] if 'error' not in u for s in u['study_analysis_atoms']]
newcats = sorted({c for u in res['units'] if 'error' not in u for c in u['new_categories']})
json.dump({'confirmed': [], 'public': public, 'ask': sorted(ask, key=lambda r: (-len(r['atoms']), r['token'])),
           'study_analysis': study, 'new_categories': newcats}, open(f'{SCR}/rot_terms.json', 'w'), indent=1)
L = ['| token | cat | atoms | found by | proposed | evidence |', '|---|---|---|---|---|---|']
for r in sorted(ask, key=lambda r: (-len(r['atoms']), r['token'])) + public:
    L.append(f"| `{r['token']}` | {r['category']} | {len(r['atoms'])}: {', '.join(os.path.basename(a)[:-3] for a in sorted(r['atoms'])[:3])} | "
             f"{r['found_by']} | {r['proposed_rewrite'][:60]} | {r['evidence_public'][:40]} |")
L += ['', '## Study-analysis atoms', ''] + [f"- {s['atom']} → `{s['proposed_slug']}` ({s['home_tier']}; merge? {s.get('merge_candidate') or '-'}): {s['lesson']}" for s in study]
L += ['', '## New categories proposed', ''] + [f'- {c}' for c in newcats]
open(f'{SCR}/rot_table.md', 'w').write('\n'.join(L) + '\n')
print('ask:', len(ask), '| public (evidence):', len(public), '| study-analysis atoms:', len(study), '| new categories:', len(newcats))
print('table ->', f'{SCR}/rot_table.md')
