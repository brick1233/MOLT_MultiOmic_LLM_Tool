"""memory-refine steps 6 + 8. Run from project root.
Stage:  python3 -I <scratch>/stage_refine.py <profile.json>                  (reads <scratch>/refine_result.json)
Apply:  python3 -I <scratch>/stage_refine.py <profile.json> --apply <date>
Stage: single-auditor slugs -> <scratch>/merge3/atoms/<folder>/<slug>.md; multi-auditor slugs -> merge3/reconcile/<slug>.json;
       merge_into/graveyard sources -> merge3/graveyard.json.
Apply: copy merge3/atoms/** into atom_root, move graveyard slugs to graveyard_root/<folder>/ with graveyard line,
       drop their index lines, append graveyard README. Graveyard path untested on first write -> check by hand."""
import json, os, re, sys, shutil, collections
P = json.load(open(sys.argv[1]))
ATOMS, INDEX, GRAVE = P['atom_root'], P['index'], P['graveyard_root']
PREFIX = P.get('index_link_prefix', os.path.basename(ATOMS.rstrip('/')))
SCR = os.path.dirname(os.path.abspath(__file__))
OUT = SCR + '/merge3'

if '--apply' in sys.argv:
    date = sys.argv[sys.argv.index('--apply') + 1]
    n = 0
    for dp, dn, fn in os.walk(OUT + '/atoms'):
        for f in fn:
            dst = f'{ATOMS}/{os.path.basename(dp)}/{f}'
            if not os.path.exists(dst):
                print('NEW FILE (merge target?) -> add index line by hand:', dst)
            shutil.copyfile(os.path.join(dp, f), dst); n += 1
    print('applied', n)
    gfile = OUT + '/graveyard.json'
    if os.path.exists(gfile) and json.load(open(gfile)):
        idx = open(INDEX).read().split('\n')
        readme = []
        for g in json.load(open(gfile)):
            src = f'{ATOMS}/{g["folder"]}/{g["slug"]}.md'
            if not os.path.exists(src):
                print('graveyard source missing', src); continue
            os.makedirs(f'{GRAVE}/{g["folder"]}', exist_ok=True)
            tail = f'; merged into [[{g["target"]}]]' if g.get('target') else ''
            open(f'{GRAVE}/{g["folder"]}/{g["slug"]}.md', 'w').write(open(src).read().rstrip() + f'\n\ngraveyard: {date} — {g["reason"]}{tail}\n')
            os.remove(src)
            idx = [l for l in idx if f'{PREFIX}/{g["folder"]}/{g["slug"]}.md)' not in l]
            readme.append(f'- {g["folder"]}/{g["slug"]} — {date}: {g["reason"][:150]}{tail}')
        open(INDEX, 'w').write('\n'.join(idx))
        rp = GRAVE + '/README.md'
        head = '' if os.path.exists(rp) else '# Graveyard memory\n\nAtoms removed from memory (merged or retired). Not loaded at recall.\n\n'
        open(rp, 'a').write(head + '\n'.join(readme) + '\n')
        print('graveyarded', len(readme), '-> fix [[links]] to removed slugs; run check_memory.py')
    sys.exit()

res = json.load(open(SCR + '/refine_result.json'))
paths = {f[:-3]: os.path.join(dp, f) for dp, dn, fn in os.walk(ATOMS) for f in fn if f.endswith('.md')}
acts = collections.defaultdict(list)
grave = []
for a in res['audits']:
    for x in a.get('actions', []):
        if x['action'] in ('merge_into', 'graveyard'):
            grave.append({k: x.get(k, '') for k in ('slug', 'folder', 'target', 'reason')})
            if x['action'] == 'merge_into' and x.get('new_text'):
                acts[x['target']].append({'auditor': a['scope'][:40], **x, 'slug': x['target']})
            continue
        acts[x['slug']].append({'auditor': a['scope'][:40], **x})
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + '/reconcile')
json.dump(grave, open(OUT + '/graveyard.json', 'w'), indent=1)
for slug, l in acts.items():
    folder = os.path.basename(os.path.dirname(paths[slug])) if slug in paths else l[0]['folder']
    if len(l) > 1 or any(slug == g['slug'] for g in grave):
        json.dump({'slug': slug, 'folder': folder, 'current': open(paths[slug]).read() if slug in paths else '',
                   'proposals': l}, open(f'{OUT}/reconcile/{slug}.json', 'w'), indent=1)
        continue
    t = l[0].get('new_text') or ''
    m = re.search(r'^name: (.*)$', t, flags=re.M)
    if not t.startswith('---') or not m or m.group(1).strip() != slug:
        print('BAD new_text', slug, l[0]['action']); continue
    os.makedirs(f'{OUT}/atoms/{folder}', exist_ok=True)
    open(f'{OUT}/atoms/{folder}/{slug}.md', 'w').write(t.rstrip() + '\n')
print('staged single:', sum(len(fn) for _, _, fn in os.walk(OUT + '/atoms')),
      '| reconcile:', len(os.listdir(OUT + '/reconcile')), '| graveyard:', len(grave))
