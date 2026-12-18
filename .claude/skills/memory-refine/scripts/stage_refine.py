"""memory-refine steps 6 + 8 (also memory-generalise stage/apply). Run from project root.
Stage:  python3 -I <scratch>/stage_refine.py <profile.json> [--generalise]      (reads <scratch>/refine_result.json)
Apply:  python3 -I <scratch>/stage_refine.py <profile.json> --apply <date>
Units/folders = paths relative to memory_root (`methods/evaluation`, `stats`, `domain/platforms`); legacy profile without
`tiers` -> atom_root only, bare folder names resolved under it.
Stage: single-auditor slugs -> <scratch>/merge3/atoms/<folder>/<slug>.md; multi-auditor slugs -> merge3/reconcile/<slug>.json;
       merge_into/graveyard sources -> merge3/graveyard.json; renames -> merge3/renames.json.
       Tier `refine` list (e.g. style) limits allowed actions; --generalise also allows `fix` + `rename` there (token swaps).
Apply: copy merge3/atoms/** into memory_root (new files get an index line under their tier/sub heading); renames: delete old
       file, move index line; graveyard slugs -> graveyard_root/<folder>/ with graveyard line, index line dropped, README
       appended; [[old]] -> [[new]] / [[merged]] -> [[target]] in memory_root + profile link_dirs. Pure graveyard links: by hand.
       projects/: never staged or rewritten; only [[old]] links relinked (printed "relinked (project)"); links there to
       pure-graveyard slugs reported as PROJECT DANGLING. Same-slug moves across folders delete the old file."""
import json, os, re, sys, shutil, collections
P = json.load(open(sys.argv[1]))
MR, INDEX, GRAVE = P['memory_root'].rstrip('/'), P['index'], P['graveyard_root']
SCR = os.path.dirname(os.path.abspath(__file__))
OUT = SCR + '/merge3'

def load_tiers(P):
    T = P.get('tiers')
    if not T:
        name = P.get('index_link_prefix') or os.path.relpath(P['atom_root'], MR)
        T = {name: {'root': P['atom_root'], 'layout': 'nested', 'refine': 'all'}}
    for k, t in T.items():
        t.setdefault('root', MR + '/' + k)
        t['rel'] = os.path.relpath(t['root'], MR)
    return T
T = load_tiers(P)
LEGACY = 'tiers' not in P

def norm_folder(f):
    f = (f or '').strip('/')
    if any(f == t['rel'] or f.startswith(t['rel'] + '/') for t in T.values()):
        return f
    if LEGACY:
        return next(iter(T.values()))['rel'] + '/' + f
    return f

def tier_of(folder):
    for k, t in T.items():
        if folder == t['rel'] or folder.startswith(t['rel'] + '/'):
            return k
    return None

def all_atoms():
    out = {}
    for t in T.values():
        for dp, dn, fn in os.walk(t['root']):
            for f in fn:
                if f.endswith('.md') and f != 'MEMORY.md':
                    out[f[:-3]] = os.path.relpath(os.path.join(dp, f), MR)
    return out

def index_insert(idx, folder, line):
    """insert line at end of the list under `## <tier>` (flat) or `## <tier>` > `### <sub>` (nested)."""
    k = tier_of(folder)
    rel = T[k]['rel'] if k else folder.split('/')[0]
    sub = folder[len(rel) + 1:] if folder != rel else ''
    try:
        i = next(j for j, l in enumerate(idx) if l.strip() == f'## {rel}')
    except StopIteration:
        return False
    end = next((j for j in range(i + 1, len(idx)) if idx[j].startswith('## ')), len(idx))
    if sub:
        try:
            i = next(j for j in range(i + 1, end) if idx[j].strip() == f'### {sub.split("/")[0]}')
        except StopIteration:
            return False
    j = i + 1
    while j < end and not idx[j].startswith('- '):
        if idx[j].startswith('#'):
            break
        j += 1
    while j < end and idx[j].startswith('- '):
        j += 1
    idx[j:j] = [line]
    return True

def index_line(relpath, text):
    slug = os.path.basename(relpath)[:-3]
    m = re.search(r'^description: (.*)$', text, flags=re.M)
    desc = m.group(1) if m else ''
    hook = desc if len(desc) <= 160 else desc[:157].rsplit(' ', 1)[0] + '…'
    return f'- [{slug.replace("_", " ")}]({relpath}) — {hook}'

if '--apply' in sys.argv:
    date = sys.argv[sys.argv.index('--apply') + 1]
    idx = open(INDEX).read().split('\n')
    cur = all_atoms()
    ren = json.load(open(OUT + '/renames.json')) if os.path.exists(OUT + '/renames.json') else []
    old_of_new = {r['new_slug']: r for r in ren}
    n = 0
    for dp, dn, fn in os.walk(OUT + '/atoms'):
        for f in fn:
            folder = os.path.relpath(dp, OUT + '/atoms')
            rel = f'{folder}/{f}'
            dst = f'{MR}/{rel}'
            text = open(os.path.join(dp, f)).read()
            isnew = not os.path.exists(dst)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(os.path.join(dp, f), dst); n += 1
            slug = f[:-3]
            moved = old_of_new.get(slug, {}).get('slug') == slug  # same-slug move: old copy removed below
            if slug in cur and cur[slug] != rel and not moved:
                print('SLUG EXISTS ELSEWHERE', slug, cur[slug], '-> check by hand')
            if isnew:
                r = old_of_new.get(slug)
                old = f'({cur[r["slug"]]})' if r and r['slug'] in cur else None
                idx = [l for l in idx if not (old and old in l)]  # rename: drop old line, re-insert under new heading
                if not index_insert(idx, folder, index_line(rel, text)):
                    print('NO INDEX HEADING for', folder, '-> add by hand:', index_line(rel, text))
    print('applied', n)
    for r in ren:
        # remove the old file whenever its path changes (new slug OR same slug in a new folder)
        new_rel = f'{r["folder"]}/{r["new_slug"]}.md'
        if r['slug'] in cur and cur[r['slug']] != new_rel and os.path.exists(f'{MR}/{cur[r["slug"]]}') \
                and os.path.exists(f'{MR}/{new_rel}'):
            os.remove(f'{MR}/{cur[r["slug"]]}')
    gfile = OUT + '/graveyard.json'
    if os.path.exists(gfile) and json.load(open(gfile)):
        readme = []
        for g in json.load(open(gfile)):
            if g['slug'] not in cur:
                print('graveyard source missing', g['slug']); continue
            rel = cur[g['slug']]
            src = f'{MR}/{rel}'
            gd = f'{GRAVE}/{os.path.dirname(rel)}'
            os.makedirs(gd, exist_ok=True)
            tail = f'; merged into [[{g["target"]}]]' if g.get('target') else ''
            open(f'{gd}/{g["slug"]}.md', 'w').write(open(src).read().rstrip() + f'\n\ngraveyard: {date} — {g["reason"]}{tail}\n')
            os.remove(src)
            idx = [l for l in idx if f'({rel})' not in l]
            readme.append(f'- {rel[:-3]} — {date}: {g["reason"][:150]}{tail}')
        rp = GRAVE + '/README.md'
        head = '' if os.path.exists(rp) else '# Graveyard memory\n\nAtoms removed from memory (merged or retired). Not loaded at recall.\n\n'
        open(rp, 'a').write(head + '\n'.join(readme) + '\n')
        print('graveyarded', len(readme))
    relink = {r['slug']: r['new_slug'] for r in ren}
    if os.path.exists(OUT + '/graveyard.json'):
        relink.update({g['slug']: g['target'] for g in json.load(open(OUT + '/graveyard.json')) if g.get('target')})
    # shared memory = tier roots + MEMORY.md + link_dirs; projects/ walked separately: links only, never content
    PROJ = MR + '/projects'
    pure_grave = {g['slug'] for g in json.load(open(gfile))} - set(relink) if os.path.exists(gfile) else set()
    def relink_tree(root, label, skip=None):
        for dp, dn, fn in os.walk(root):
            if skip:
                dn[:] = [d for d in dn if os.path.join(dp, d) != skip]
            for f in fn:
                if not f.endswith('.md'):
                    continue
                p = os.path.join(dp, f)
                t = open(p).read()
                if relink:
                    t2 = re.sub(r'\[\[([a-z][a-z0-9_]+)\]\]', lambda m: f'[[{relink.get(m.group(1), m.group(1))}]]', t)
                    if t2 != t:
                        open(p, 'w').write(t2)
                        print(f'relinked{label}', p)
                        t = t2
                if label:
                    for s in sorted(set(re.findall(r'\[\[([a-z][a-z0-9_]+)\]\]', t)) & pure_grave):
                        print('PROJECT DANGLING (graveyarded, no target) -> fix by hand:', p, s)
    for root in [MR] + P.get('link_dirs', []):
        relink_tree(root, '', skip=PROJ)
    if os.path.isdir(PROJ):
        relink_tree(PROJ, ' (project)')
    print('renamed', len(ren), '| relinked slugs', len(relink), '-> pure graveyards: fix [[links]] by hand (check_memory DANGLING)')
    open(INDEX, 'w').write('\n'.join(idx))
    sys.exit()

GEN = '--generalise' in sys.argv
res = json.load(open(SCR + '/refine_result.json'))
paths = all_atoms()
acts = collections.defaultdict(list)
grave, renames, skipped = [], [], []
for a in res['audits']:
    for x in a.get('actions', []):
        x = dict(x)
        x['folder'] = norm_folder(os.path.dirname(paths[x['slug']]) if x['slug'] in paths else x.get('folder'))
        k = tier_of(x['folder'])
        allowed = T[k].get('refine', 'all') if k else 'all'
        # pure move = same slug, new folder, text byte-identical -> never a rewrite, allowed in any tier
        pure_move = x['action'] == 'rename' and x.get('new_slug') == x['slug'] and x['slug'] in paths \
            and (x.get('new_text') or '').rstrip() == open(f'{MR}/{paths[x["slug"]]}').read().rstrip()
        if allowed != 'all' and x['action'] not in allowed and not pure_move and not (GEN and x['action'] in ('fix', 'rename')):
            skipped.append(f'{x["slug"]} {x["action"]} (tier {k} allows {allowed})'); continue
        if x['action'] == 'merge_into' and not x.get('target'):
            skipped.append(f'{x["slug"]} merge_into: no target'); continue
        if x['action'] in ('merge_into', 'graveyard'):
            grave.append({kk: x.get(kk, '') for kk in ('slug', 'folder', 'target', 'reason')})
            if x['action'] == 'merge_into' and x.get('new_text'):
                tf = norm_folder(os.path.dirname(paths[x['target']]) if x['target'] in paths else x.get('target_folder') or x['folder'])
                acts[x['target']].append({'auditor': a['scope'][:40], **x, 'slug': x['target'], 'folder': tf})
            continue
        if x['action'] == 'rename':
            ns = x.get('new_slug') or ''
            if not re.fullmatch(r'[a-z][a-z0-9_]+', ns):
                skipped.append(f'{x["slug"]} rename: bad new_slug {ns!r}'); continue
            if ns in paths and ns != x['slug']:
                skipped.append(f'{x["slug"]} rename: {ns} already exists (use merge_into)'); continue
            tf = norm_folder(x.get('target_folder') or x['folder'])
            renames.append({'slug': x['slug'], 'new_slug': ns, 'folder': tf})
            acts[ns].append({'auditor': a['scope'][:40], **x, 'slug': ns, 'folder': tf, 'renamed_from': x['slug']})
            continue
        acts[x['slug']].append({'auditor': a['scope'][:40], **x})
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + '/reconcile')
json.dump(grave, open(OUT + '/graveyard.json', 'w'), indent=1)
json.dump(renames, open(OUT + '/renames.json', 'w'), indent=1)
renamed_old = {r['slug'] for r in renames}
for slug, l in acts.items():
    folder = l[0]['folder']
    old = l[0].get('renamed_from')
    cur_slug = old or slug
    # same-slug move (old == slug): its own entry is the only one -> not multi
    multi = len(l) > 1 or any(slug == g['slug'] for g in grave) or (old is None and slug in renamed_old) \
        or (old and old != slug and len(acts.get(old, [])) > 0)
    if multi:
        json.dump({'slug': slug, 'folder': folder, 'renamed_from': old,
                   'current': open(f'{MR}/{paths[cur_slug]}').read() if cur_slug in paths else '',
                   'proposals': l}, open(f'{OUT}/reconcile/{slug}.json', 'w'), indent=1)
        continue
    t = l[0].get('new_text') or ''
    m = re.search(r'^name: (.*)$', t, flags=re.M)
    if not t.startswith('---') or not m or m.group(1).strip() != slug:
        print('BAD new_text', slug, l[0]['action']); continue
    os.makedirs(f'{OUT}/atoms/{folder}', exist_ok=True)
    open(f'{OUT}/atoms/{folder}/{slug}.md', 'w').write(t.rstrip() + '\n')
for s in skipped:
    print('SKIPPED', s)
print('staged single:', sum(len(fn) for _, _, fn in os.walk(OUT + '/atoms')),
      '| reconcile:', len(os.listdir(OUT + '/reconcile')), '| graveyard:', len(grave), '| renames:', len(renames))
