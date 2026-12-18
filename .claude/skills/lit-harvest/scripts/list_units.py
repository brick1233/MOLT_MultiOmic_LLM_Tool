"""Build workflow units / folders from the harvest profile and prove they cover every shared atom. Run from project root.
List:  python3 -I <scratch>/list_units.py <profile.json> <scratch> --mode refine|generalise|harvest [--split tier,tier]
       -> <scratch>/units.json; refine/generalise: [{tier, folder, n}], harvest: {"folders": [...]} (+ coverage printout)
Check: python3 -I <scratch>/list_units.py <profile.json> <scratch> --check <units.json>
       -> exit 1 + UNCOVERED list if the units' folders (prefix match) miss any atom counted by check_memory.py.
Rules: flat tier -> one unit (tier root). Nested tier -> one unit per subfolder when split (refine default: tiers with
> SPLIT_AT atoms; generalise default: never; --split forces), else one unit (tier root); loose .md at a split nested
tier's root -> extra unit for the root itself (folder == tier root, covers only loose files). projects/ never a unit.
Harvest folders = every folder holding atoms + every first-level subfolder (empty ones included) of tiers with harvest != never.
Identical copy in lit-harvest/scripts and memory-refine/scripts — change both."""
import json, os, sys
P = json.load(open(sys.argv[1]))
SCR = sys.argv[2]
MR = P['memory_root'].rstrip('/')
PROJ = os.path.normpath(MR + '/projects')
SPLIT_AT = 30

T = P.get('tiers')
if not T:
    T = {os.path.relpath(P['atom_root'], MR): {'root': P['atom_root'], 'layout': 'nested', 'harvest': 'on'}}
for k, t in T.items():
    t.setdefault('root', MR + '/' + k)
    t['rel'] = os.path.relpath(t['root'], MR)

def atoms_by_folder():
    out = {}
    for k, t in T.items():
        for dp, dn, fn in os.walk(t['root']):
            dn[:] = [d for d in dn if os.path.normpath(os.path.join(dp, d)) != PROJ and not d.startswith('.')]
            for f in fn:
                if f.endswith('.md') and f != 'MEMORY.md':
                    out.setdefault(os.path.relpath(dp, MR), []).append(f[:-3])
    return out
A = atoms_by_folder()
TOTAL = sum(len(v) for v in A.values())

def covered(units):
    """unit with flag root_only covers only its own folder; otherwise folder + everything below it."""
    hit = set()
    for u in units:
        f = u['folder'].strip('/')
        for k in A:
            if k == f or (not u.get('root_only') and k.startswith(f + '/')):
                hit.add(k)
    return hit

def report(units):
    hit = covered(units)
    miss = {k: v for k, v in A.items() if k not in hit}
    n = sum(len(A[k]) for k in hit)
    print(f'atoms total {TOTAL} | covered {n} | units {len(units)}')
    for k, v in sorted(miss.items()):
        print('UNCOVERED', k, len(v), v[:5])
    return n == TOTAL

if '--check' in sys.argv:
    u = json.load(open(sys.argv[sys.argv.index('--check') + 1]))
    u = u.get('units', u) if isinstance(u, dict) else u
    sys.exit(0 if report(u) else 1)

mode = sys.argv[sys.argv.index('--mode') + 1]
split = set(sys.argv[sys.argv.index('--split') + 1].split(',')) if '--split' in sys.argv else None

if mode == 'harvest':
    folders = set()
    for k, t in T.items():
        if t.get('harvest', 'on' if 'tiers' not in P else 'never') == 'never':
            continue
        folders |= {f for f in A if f == t['rel'] or f.startswith(t['rel'] + '/')}
        if t.get('layout', 'nested') == 'nested' and os.path.isdir(t['root']):
            folders |= {f'{t["rel"]}/{d}' for d in os.listdir(t['root'])
                        if os.path.isdir(os.path.join(t['root'], d)) and not d.startswith('.')}
        else:
            folders.add(t['rel'])
    out = {'folders': sorted(folders)}
    json.dump(out, open(f'{SCR}/units.json', 'w'), indent=1)
    print('harvest folders:', len(folders), out['folders'])
    sys.exit()

units = []
for k, t in T.items():
    n_tier = sum(len(v) for f, v in A.items() if f == t['rel'] or f.startswith(t['rel'] + '/'))
    do_split = t.get('layout', 'nested') == 'nested' and (
        k in split if split is not None else (mode == 'refine' and n_tier > SPLIT_AT))
    if not do_split:
        units.append({'tier': k, 'folder': t['rel'], 'n': n_tier})
        continue
    subs = sorted({f[len(t['rel']) + 1:].split('/')[0] for f in A if f.startswith(t['rel'] + '/')})
    for s in subs:
        f = f'{t["rel"]}/{s}'
        units.append({'tier': k, 'folder': f, 'n': sum(len(v) for g, v in A.items() if g == f or g.startswith(f + '/'))})
    if t['rel'] in A:  # loose atoms at the nested tier root
        units.append({'tier': k, 'folder': t['rel'], 'n': len(A[t['rel']]), 'root_only': True})
json.dump(units, open(f'{SCR}/units.json', 'w'), indent=1)
for u in units:
    print(u)
sys.exit(0 if report(units) else 1)
