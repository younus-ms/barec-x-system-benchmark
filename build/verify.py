#!/usr/bin/env python3
"""Independent verification: no code shared with the app.

Re-reads the raw parquet files, recomputes every checked figure from scratch, renders the
page in headless Chrome and compares the printed values. Run: python3 verify.py
"""
import json, re, sys, subprocess, statistics as st, math, os
import pyarrow.parquet as pq

RAW = '.'
HTML = sys.argv[1] if len(sys.argv) > 1 else '.'
DIMS = ['spelling', 'word_count', 'morphology', 'syntax', 'vocabulary', 'content']

def nw(s): return len([w for w in re.split(r'\s+', s.strip()) if w])

def rk(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0]*len(v); i = 0
    while i < len(o):
        j = i
        while j+1 < len(o) and v[o[j+1]] == v[o[i]]: j += 1
        for k in range(i, j+1): r[o[k]] = (i+j)/2.0 + 1
        i = j+1
    return r

def sp(a, b):
    ra, rb = rk(a), rk(b); ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x-ma)*(y-mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))
    return num/den if den else 0.0

A = pq.read_table(f'{RAW}/BAREC-X__annotations.parquet').to_pylist()
LB = pq.read_table(f'{RAW}/BAREC-X__labels.parquet').to_pylist()
S = {k: pq.read_table(f'{RAW}/BAREC-X__{k}.parquet').to_pylist() for k in ('gpt', 'gemini', 'rule_based')}
DOC = []
for sp_ in ('train', 'validation', 'test'):
    for r in pq.read_table(f'{RAW}/BAREC-Shared-Task-2026-doc__{sp_}-00000-of-00001.parquet').to_pylist():
        r['sp'] = sp_; DOC.append(r)
GOLD = {r['id']: r for r in A}
def gs(r): return {c for d in DIMS for c in r[d]}
def gd(r): return {d for d in DIMS if r[d]}
E = {}

# ---- BAREC-X basics ----
E['x.n'] = len(A)
E['x.mean_level'] = st.mean(r['readability_level'] for r in A)
E['x.words_total'] = sum(nw(r['sentence']) for r in A)
E['x.words_mean'] = E['x.words_total']/len(A)
E['x.spearman_level_words'] = sp([r['readability_level'] for r in A], [nw(r['sentence']) for r in A])
E['x.labels_total'] = sum(len(r[d]) for r in A for d in DIMS)
E['x.labels_mean'] = E['x.labels_total']/len(A)
for d in DIMS:
    E[f'x.dim_share.{d}'] = 100*sum(1 for r in A if r[d])/len(A)
E['x.no_label_n'] = sum(1 for r in A if not gs(r))
E['x.distinct_sentences'] = len({r['sentence'] for r in A})
E['x.dup_rows'] = len(A) - E['x.distinct_sentences']
E['x.codes_distinct_used'] = len({c for r in A for d in DIMS for c in r[d]})
E['x.codes_distinct_inventory'] = len(LB)
E['x.wrong_level_codes'] = sum(1 for r in A for d in DIMS for c in r[d]
                               if re.match(r'^[OWMSVC](\d+)-(\d+)$', c) and int(re.match(r'^[OWMSVC](\d+)-', c).group(1)) != r['readability_level'])

# ---- system scores, overall / per level / per band / by gold count ----
def score(sub, pred):
    ex = cat = 0; jac = []; nl = []; rec = []
    for r in sub:
        p = pred[r['id']]; g_s, g_d = gs(r), gd(r); p_s, p_d = gs(p), gd(p)
        ex += g_s == p_s; cat += g_d == p_d
        jac.append(len(g_s & p_s)/len(g_s | p_s) if (g_s | p_s) else 1.0)
        rec.append(len(g_s & p_s)/len(g_s) if g_s else 1.0)
        nl.append(len(p_s))
    n = len(sub)
    return {'exact': 100*ex/n, 'category': 100*cat/n, 'jaccard': 100*st.mean(jac),
            'labels_mean': st.mean(nl), 'recall': 100*st.mean(rec), 'n': n, 'exact_n': ex}
OV = {k: score(A, {r['id']: r for r in S[k]}) for k in S}
for k in S:
    for m in ('exact', 'category', 'jaccard', 'labels_mean'):
        E[f'x.systems.{k}.{m}'] = OV[k][m]
E['x.systems.gpt.exact_n'] = OV['gpt']['exact_n']
E['x.systems.pairwise.gemini|gpt'] = 100*sum(1 for a, b in zip(S['gpt'], S['gemini'])
    if all(set(a[d]) == set(b[d]) for d in DIMS))/len(A)
LEV = {}
for l in range(1, 20):
    sub = [r for r in A if r['readability_level'] == l]
    if sub:
        LEV[l] = {k: score(sub, {r['id']: r for r in S[k]}) for k in S}
        for k in S:
            for m in ('exact', 'category', 'recall', 'labels_mean'):
                E[f'bench.per_level.{l}.{k}.{m}'] = LEV[l][k][m]
        E[f'bench.per_level.{l}.n'] = len(sub)
BANDS = {'b1': (1, 6), 'b2': (7, 9), 'b3': (10, 12), 'b4': (13, 15), 'b5': (16, 19)}
for b, (lo, hi) in BANDS.items():
    sub = [r for r in A if lo <= r['readability_level'] <= hi]
    for k in S:
        sc = score(sub, {r['id']: r for r in S[k]})
        for m in ('exact', 'category'):
            E[f'bench.per_band.{b}.{k}.{m}'] = sc[m]
        for d in DIMS:
            E[f'bench.per_band.{b}.{k}.per_dim.{d}'] = 100*sum(
                1 for r in sub if set(r[d]) == set(S[k][[x['id'] for x in S[k]].index(r['id'])][d]))/len(sub)
    E[f'bench.per_band.{b}.n'] = len(sub)
for cnt in (0, 1, 2, 3, 4):
    sub = [r for r in A if len(gs(r)) == cnt]
    if not sub: continue
    for k in S:
        pr = {r['id']: r for r in S[k]}
        E[f'bench.by_gold_count.{cnt}.{k}.exact'] = 100*sum(1 for r in sub if gs(r) == gs(pr[r['id']]))/len(sub)
        E[f'bench.by_gold_count.{cnt}.{k}.category'] = 100*sum(1 for r in sub if gd(r) == gd(pr[r['id']]))/len(sub)
    E[f'bench.by_gold_count.{cnt}.n'] = len(sub)
nlempty = [r for r in A if not gs(r)]
for k in S:
    pr = {r['id']: r for r in S[k]}
    E[f'bench.no_label_systems.{k}.empty'] = 100*sum(1 for r in nlempty if not gs(pr[r['id']]))/len(nlempty)
for k in S:
    pr = {r['id']: r for r in S[k]}
    E[f'bench.confusion.{k}.differs'] = sum(1 for r in A if gd(r) != gd(pr[r['id']]))
E['bench.cross_level.acc_spread_gpt'] = max(v['gpt']['exact'] for v in LEV.values()) - min(v['gpt']['exact'] for v in LEV.values())
E['bench.cross_level.acc_spread_rule'] = max(v['rule_based']['exact'] for v in LEV.values()) - min(v['rule_based']['exact'] for v in LEV.values())
ks = sorted(LEV)
E['bench.cross_level.spearman_gpt_gemini'] = sp([LEV[k]['gpt']['exact'] for k in ks], [LEV[k]['gemini']['exact'] for k in ks])
E['bench.cross_level.spearman_gpt_rule'] = sp([LEV[k]['gpt']['exact'] for k in ks], [LEV[k]['rule_based']['exact'] for k in ks])
for k in S:
    cand = [(l, LEV[l][k]['exact']) for l in ks if LEV[l]['gpt']['n'] >= 20]
    E[f'bench.best_worst.{k}.best'] = max(cand, key=lambda x: x[1])[1]
    E[f'bench.best_worst.{k}.worst'] = min(cand, key=lambda x: x[1])[1]

# ---- documents ----
E['d.n'] = len(DOC)
E['d.mean_level'] = st.mean(r['Readability_Level_19'] for r in DOC)
E['d.words_total'] = sum(r['Word_Count'] for r in DOC)
E['d.tokens_total'] = sum(nw(r['Sentences']) for r in DOC)
E['d.wc_mismatch_share'] = 100*sum(1 for r in DOC if r['Word_Count'] != nw(r['Sentences']))/len(DOC)
E['d.split_share.train'] = 100*sum(1 for r in DOC if r['sp'] == 'train')/len(DOC)
E['d.n_levels_absent'] = len([l for l in range(1, 20) if not any(r['Readability_Level_19'] == l for r in DOC)])
E['d.hhi_sources'] = sum((100*sum(1 for r in DOC if r['Source'] == s)/len(DOC))**2 for s in {r['Source'] for r in DOC})
E['d.long_docs_word_share'] = 100*sum(r['Word_Count'] for r in DOC if r['Word_Count'] >= 500)/E['d.words_total']
E['d.spearman_level_words'] = sp([r['Readability_Level_19'] for r in DOC], [r['Word_Count'] for r in DOC])
chi = 0.0
for l in sorted({r['Readability_Level_19'] for r in DOC}):
    tot = sum(1 for r in DOC if r['Readability_Level_19'] == l)
    for spn in ('train', 'validation', 'test'):
        obs = sum(1 for r in DOC if r['Readability_Level_19'] == l and r['sp'] == spn)
        exp = tot*sum(1 for r in DOC if r['sp'] == spn)/len(DOC)
        chi += (obs-exp)**2/exp
E['d.chi2_level_split'] = chi
maj = [(int(m.group(2)), r['Readability_Level_19']) for r in DOC
       for m in [re.match(r'BAREC_Majed_(\d+)_(\d{4})_(\d+)\.txt', r['Document'])] if m]
E['d.majed.n'] = len(maj)
E['d.majed.spearman_year_level'] = sp([x[0] for x in maj], [x[1] for x in maj])

# ---- cross ----
lvl = {r['sentence'].strip(): r['readability_level'] for r in A if r['sentence'].strip()}
blob = '\n'.join(r['Sentences'] for r in DOC)
E['c.overlap_sentences'] = sum(1 for s in lvl if s in blob)
E['c.overlap_share'] = 100*E['c.overlap_sentences']/len(lvl)
hits = []
for r in DOC:
    v = [x for s, x in lvl.items() if s in r['Sentences']]
    if v: hits.append((r['sp'], r['Readability_Level_19'], len(v), max(v)))
E['c.docs_with_overlap'] = len(hits)
E['c.docs_with_overlap_share'] = 100*len(hits)/len(DOC)
E['c.multi_hit_n'] = sum(1 for h in hits if h[2] >= 2)
E['c.doc_eq_max'] = sum(1 for h in hits if h[2] >= 2 and h[1] == h[3])
E['c.doc_eq_max_share'] = 100*E['c.doc_eq_max']/E['c.multi_hit_n']
E['c.doc_below_max'] = sum(1 for h in hits if h[2] >= 2 and h[1] < h[3])
E['c.doc_above_max'] = sum(1 for h in hits if h[2] >= 2 and h[1] > h[3])
E['c.level_gap_mean'] = st.mean([h[1]-h[3] for h in hits if h[2] >= 2])
E['c.overlap_by_split.test'] = sum(h[2] for h in hits if h[0] == 'test')
E['c.mean_diff'] = E['d.mean_level'] - E['x.mean_level']
E['c.x_share_low'] = 100*sum(1 for r in A if r['readability_level'] <= 9)/len(A)
E['c.d_share_low'] = 100*sum(1 for r in DOC if r['Readability_Level_19'] <= 9)/len(DOC)
E['c.total_words_both'] = E['x.words_total'] + E['d.words_total']
E['c.ratio_words'] = (E['d.words_total']/len(DOC))/(E['x.words_total']/len(A))

# ---- rendered page ----
dom = subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox',
                      '--virtual-time-budget=40000', '--dump-dom',
                      'file://' + os.path.abspath(HTML) + '?verify=1'],
                     capture_output=True, text=True, timeout=180).stdout
page = {}
for m in re.finditer(r'data-fig="([^"]+)"\s+data-v="([^"]*)"', dom):
    page.setdefault(m.group(1), m.group(2))
print('rendered figures on page:', len(page))
ok = fail = miss = skipped = 0; rows = []
for k, exp in sorted(E.items()):
    if k not in page:
        skipped += 1; continue          # not printed on this page: nothing to compare
    raw = page[k].replace(',', '').replace('٪', '').replace('%', '').strip()
    try:
        got = float(raw)
    except ValueError:
        m2 = re.search(r'\(([\d.]+)%\)', page[k])
        if m2:
            got = float(m2.group(1))
        else:
            fail += 1; rows.append((k, exp, page[k], 'NOT NUMERIC')); continue
    tol = max(0.02, abs(exp)*0.002)
    if abs(got-exp) <= tol: ok += 1
    else: fail += 1; rows.append((k, exp, got, 'MISMATCH'))
print(f'compared {ok+fail} printed figures (of {len(E)} recomputed, {skipped} not printed on the page): {ok} match, {fail} mismatch')
for r in rows: print('   ', r[0], '| expected', round(r[1], 4) if isinstance(r[1], float) else r[1], '| page', r[2], r[3])
n_an = len(re.findall(r'class="an" id="an-[A-Z]\d+"', dom))
n_sim = len(set(re.findall(r'id="(sim[A-D])"', dom)))
n_exp = len(re.findall(r'<details class="exp"', dom))
net = ('XMLHttpRequest' not in dom) and ('<script src=' not in dom) and ('fetch(' not in dom)
print('analyses rendered:', n_an, '| simulations:', n_sim, '| explanations:', n_exp, '| no network refs:', net)
json.dump({'recomputed': len(E), 'compared': ok+fail, 'ok': ok, 'fail': fail, 'skipped': skipped, 'analyses': n_an,
           'simulations': n_sim, 'explanations': n_exp, 'no_network': net,
           'failures': [list(map(str, r)) for r in rows]},
          open('.', 'w'), ensure_ascii=False, indent=1)
sys.exit(0 if (fail == 0 and ok >= 60 and n_an >= 100 and n_sim == 4 and net) else 1)
