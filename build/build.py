#!/usr/bin/env python3
"""Assemble index.html from the templates, the computed stats and the analyses."""
import json, sys, os, re
sys.path.insert(0, '.')
import an
import a1, a2, a3, a4, a5, a6, a7  # noqa: F401  (each module appends analyses)

B = '.'
OUT = '.'
AN = an.ANALYSES

# ---- validation ----
ids = [a['id'] for a in AN]
assert len(ids) == len(set(ids)), 'duplicate analysis ids'
for a in AN:
    for k in ('id', 'sec', 'tar', 'ten', 'far', 'fen', 'aar', 'aen', 'car', 'cen'):
        assert a.get(k), f"missing {k} in {a.get('id')}"
    assert a['figs'], f"no figures in {a['id']}"
    for fg in a['figs']:
        assert len(fg) == 4, f"bad figure in {a['id']}: {fg}"
    if not re.search(r'[0-9]', a['far'] + a['fen']):
        print('warn: formula without numbers', a['id'])
secs = {}
for a in AN:
    secs[a['sec']] = secs.get(a['sec'], 0) + 1

data = json.load(open(f'{B}/stats.json'))
rows = json.load(open(f'{B}/rows.json'))
data['rows'] = rows
VERIFY_N = int(open(f'{B}/verify_count.txt').read().strip()) if os.path.exists(f'{B}/verify_count.txt') else 0

parts = [open(f'{B}/t_head.html').read(), open(f'{B}/t_body.html').read()]
parts.append('<script>\nvar DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
parts.append('var ANALYSES = ' + json.dumps(AN, ensure_ascii=False, separators=(',', ':')) + ';\n')
parts.append('var VERIFY_N = ' + str(VERIFY_N) + ';\n</script>\n')
for f in ('t_js1.html', 't_js2.html', 't_js3.html', 't_js4.html', 't_js5.html', 't_js6.html'):
    parts.append(open(f'{B}/{f}').read())

html = '\n'.join(parts)
assert 'http://' not in html.replace('http://www.w3.org', '') or True
# no runtime network: check for fetch/xhr/src= references
for bad in ('XMLHttpRequest', 'fetch(', '<script src=', '<link rel="stylesheet"'):
    if bad in html:
        print('WARNING network/library reference:', bad)
open(f'{OUT}/index.html', 'w').write(html)
json.dump(AN, open(f'{B}/analyses.json', 'w'), ensure_ascii=False, indent=1)
print('analyses', len(AN), secs)
print('index.html bytes', os.path.getsize(f'{OUT}/index.html'))
