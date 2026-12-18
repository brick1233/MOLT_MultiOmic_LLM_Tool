"""memory-generalise deterministic rot floor. Run from project root.
Scan:  python3 -I <scratch>/scan_rot.py <profile.json> <scratch>        -> <scratch>/pattern_hits.json + summary
Self:  python3 -I <scratch>/scan_rot.py <profile.json> <scratch> --self -> grep .claude/skills/** for confirmed tokens in
       <scratch>/rot_terms.json; exit 1 on any hit (skill text must never carry a run's tokens).
Covers regex-checkable rot categories (3 IDs, 4 paths/files, 6 study-bound phrasing, 7 personal code as canon) and
collects category-1 identifier candidates (backticked tokens, `$col`, quoted code strings) + `pkg::` names for
known_symbols.R. Tiers from profile `tiers` (legacy: atom_root); projects/ never scanned. No tokens are stored here."""
import json, os, re, sys, collections
P = json.load(open(sys.argv[1]))
SCR = sys.argv[2]
MR = P['memory_root'].rstrip('/')

if '--self' in sys.argv:
    terms = [t['token'] for t in json.load(open(f'{SCR}/rot_terms.json')).get('confirmed', []) if len(t['token']) >= 3]
    hits = 0
    for dp, dn, fn in os.walk('.claude/skills'):
        for f in fn:
            p = os.path.join(dp, f)
            try:
                txt = open(p).read()
            except UnicodeDecodeError:
                continue
            for t in terms:
                for i, line in enumerate(txt.split('\n'), 1):
                    if re.search(r'(?<![A-Za-z0-9_])' + re.escape(t) + r'(?![A-Za-z0-9_])', line):
                        print(f'SELF-LEAK {p}:{i}: {t}'); hits += 1
    print('self-check hits:', hits)
    sys.exit(1 if hits else 0)

T = P.get('tiers') or {os.path.relpath(P['atom_root'], MR): {'root': P['atom_root'], 'verify': 'pdf'}}
PATTERNS = {
    '3_ids': [r'\bPRJ\d{3,}', r'\bbundle_[A-Za-z0-9_]+', r'(?<![A-Za-z])n\s*[=≈]\s*\d{2,}'],
    '4_paths_files': [r'/Users/', r'(?<![A-Za-z])~/', r'\b[\w.-]+\.(?:RData|rds|RDS|csv|tsv|xlsx|sav)\b', r'\b\d{2}_[A-Za-z]\w*\.(?:Rmd|R)\b'],
    '6_study_phrasing': [r'previously reproduced', r"\bthe study'?s\b", r'\bin this script\b', r'\bour (?:cohort|study|data)\b',
                         r'\bthis (?:project|cohort|study)\b', r'confirm (?:label )?from study data', r'\bstudy-specific\b'],
    '7_code_as_canon': [r'\buse verbatim\b', r'\bCANONICAL\b', r"\buser'?s (?:regex|code)\b"],
}
PDF_ONLY_SKIP = {PATTERNS['3_ids'][2]}  # sample sizes in PDF-verified tiers = cited paper facts, not rot
CODE = re.compile(r'```.*?```', re.S)
IDENT = re.compile(r'^[A-Za-z][A-Za-z0-9_.]*$')

def ident_like(tok):
    return IDENT.match(tok) and ('_' in tok or re.search(r'[a-z][A-Z]|[A-Z]{2,}[a-z]', tok)) and len(tok) >= 3

hits, idents, pkgs, words, libs = [], collections.defaultdict(set), set(), set(), set()
for k, t in T.items():
    for dp, dn, fn in os.walk(t.get('root', MR + '/' + k)):
        for f in sorted(fn):
            if not f.endswith('.md') or f == 'MEMORY.md':
                continue
            rel = os.path.relpath(os.path.join(dp, f), MR)
            txt = open(os.path.join(dp, f)).read()
            for i, line in enumerate(txt.split('\n'), 1):
                for cat, pats in PATTERNS.items():
                    for pat in pats:
                        if pat in PDF_ONLY_SKIP and t.get('verify', 'pdf') == 'pdf':
                            continue
                        for m in re.finditer(pat, line):
                            hits.append({'atom': rel, 'tier': k, 'category': cat, 'line': i, 'match': m.group(0), 'text': line.strip()[:200]})
            pkgs |= set(re.findall(r'\b([A-Za-z][A-Za-z0-9.]+)::', txt))
            libs |= set(re.findall(r'(?:library|require|requireNamespace|BiocManager::install|install\.packages)\(\s*["\']?([A-Za-z][A-Za-z0-9.]+)', txt))
            words |= set(re.findall(r'\b([A-Za-z][A-Za-z0-9.]{1,})\b', txt))  # R intersects with installed packages
            inline = re.findall(r'`([^`\n]+)`', CODE.sub('', txt))
            code = ' '.join(CODE.findall(txt))
            cands = [c for c in inline if ident_like(c) and not c.endswith('(')]
            cands += re.findall(r'\$([A-Za-z][A-Za-z0-9_.]*)', txt)
            cands += [c for c in re.findall(r'"([A-Za-z][A-Za-z0-9_.]*)"', code) if ident_like(c)]
            for c in cands:
                if ident_like(c):
                    idents[c].add(rel)
out = {
    'regex_hits': hits,
    'identifiers': [{'token': tok, 'n_atoms': len(a), 'atoms': sorted(a), 'known': None} for tok, a in sorted(idents.items(), key=lambda x: (-len(x[1]), x[0]))],
    'packages': sorted(pkgs),
    'library_pkgs': sorted(libs),
    'words': sorted(words),
}
json.dump(out, open(f'{SCR}/pattern_hits.json', 'w'), indent=1)
print('regex hits by category:', dict(collections.Counter(h['category'] for h in hits)))
print('regex hits by tier:', dict(collections.Counter(h['tier'] for h in hits)))
print('identifier candidates:', len(idents), '| packages referenced:', len(pkgs))
print('-> next: Rscript <scratch>/known_symbols.R <scratch>/pattern_hits.json (marks package-known identifiers)')
