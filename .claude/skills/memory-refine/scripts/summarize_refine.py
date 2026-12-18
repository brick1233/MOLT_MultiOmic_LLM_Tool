"""memory-refine step 4. Run from project root: python3 -I <scratch>/summarize_refine.py <workflow_output_file>
Prints action counts (per auditor + per tier), multi-touched slugs, merges/graveyards, needs_user conflicts, critic coverage; saves <scratch>/refine_result.json."""
import json, os, sys, collections
SCR = os.path.dirname(os.path.abspath(__file__))
txt = open(sys.argv[1]).read()
res = json.loads(txt[txt.find('{'):])
res = res.get('result', res)
if isinstance(res, str):
    res = json.loads(res)
json.dump(res, open(SCR + '/refine_result.json', 'w'), indent=1)
touch = collections.defaultdict(list)
for a in res['audits']:
    if 'error' in a:
        print('ERROR', a); continue
    print(a['scope'][:60], '| reviewed', a['atoms_reviewed'], dict(collections.Counter(x['action'] for x in a['actions'])),
          '| conflicts', len(a['conflicts']), 'needs_user', sum(x['needs_user'] for x in a['conflicts']))
    for x in a['actions']:
        touch[x['slug']].append((a['scope'][:20], x['action']))
        if x['action'] == 'merge_into':
            if not x.get('target'):
                print('MERGE WITHOUT TARGET (stage will skip):', x['slug']); continue
            touch[x['target']].append((a['scope'][:20], 'merge_target'))
tiers = collections.Counter((x.get('folder') or '?').split('/')[0] + ':' + x['action'] for a in res['audits'] for x in a.get('actions', []))
print('\nBY TIER:', dict(sorted(tiers.items())))
print('\nMULTI-TOUCHED:', {s: l for s, l in touch.items() if len(l) > 1})
print('\nMERGES/GRAVEYARD:')
for a in res['audits']:
    for x in a.get('actions', []):
        if x['action'] in ('merge_into', 'graveyard'):
            print(' ', x['folder'], x['slug'], '->', x.get('target', ''), '|', x['reason'][:200])
print('\nNEEDS_USER conflicts:')
n = 0
for a in res['audits']:
    for x in a.get('conflicts', []):
        if x['needs_user']:
            n += 1
            print(f'\n[{n}] {x["slugs"]}\n A: {x["claim_a"]}\n B: {x["claim_b"]}\n src: {x.get("sources", "")}\n checked: {x.get("checked", "")}\n rec: {x["recommendation"]}')
print('\nresolved-by-agent conflicts:', sum(1 for a in res['audits'] for x in a.get('conflicts', []) if not x['needs_user']))
c = res.get('critic')
if c:
    print('\nCRITIC not ready:')
    for m in c['coverage']:
        if not m['ready']:
            print(' ', m['item'], '|', m['atoms'], '| gap:', m['gap'][:200])
    print('ready:', [m['item'] for m in c['coverage'] if m['ready']])
    print('other gaps:')
    for g in c['other_gaps']:
        print('  -', g[:300])
