#!/usr/bin/env python3
"""Compute every figure used by the BAREC-X / BAREC-ST-2026 app from the raw files.

Outputs . (aggregates), .
(row-level tables for the browser screens) and prints a compact digest.
Nothing here is shared with verify.py: that script recomputes independently.
"""
import json, re, hashlib, statistics as st, collections, os
import pyarrow.parquet as pq

RAW = '.'
OUT = '.'
DIMS = ['spelling', 'word_count', 'morphology', 'syntax', 'vocabulary', 'content']
FETCHED = '2026-12-27'
HF = 'https://huggingface.co/datasets/CAMeL-Lab'

def words(s):
    return [w for w in re.split(r'\s+', s.strip()) if w]

def pct(a, b):
    return 100.0 * a / b if b else 0.0

def spearman(xs, ys):
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v); i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(xs), rank(ys)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else 0.0

def median(v):
    return st.median(v) if v else 0

# ---------- load ----------
A = pq.read_table(f'{RAW}/BAREC-X__annotations.parquet').to_pylist()
LBL = pq.read_table(f'{RAW}/BAREC-X__labels.parquet').to_pylist()
SYS = {k: pq.read_table(f'{RAW}/BAREC-X__{k}.parquet').to_pylist() for k in ('gpt', 'gemini', 'rule_based')}
DOCS = []
for sp in ('train', 'validation', 'test'):
    for x in pq.read_table(f'{RAW}/BAREC-Shared-Task-2026-doc__{sp}-00000-of-00001.parquet').to_pylist():
        x['split'] = sp
        DOCS.append(x)

SPLITS = ['train', 'validation', 'test']
DOMAINS = ['Arts & Humanities', 'Social Sciences', 'STEM']
CLASSES = ['Foundational', 'Advanced', 'Specialized']
SOURCES = sorted({x['Source'] for x in DOCS})
LEVELS = list(range(1, 20))
BANDS = [('b1', 1, 6), ('b2', 7, 9), ('b3', 10, 12), ('b4', 13, 15), ('b5', 16, 19)]

stats = {'meta': {}, 'x': {}, 'd': {}, 'c': {}, 'bands': {}}
stats['meta'] = {
    'fetched': FETCHED,
    'sources': [
        {'id': 'BAREC-X', 'name': 'BAREC-X', 'repo': 'CAMeL-Lab/BAREC-X', 'url': f'{HF}/BAREC-X',
         'licence': 'cc-by-sa-4.0 (Creative Commons Attribution-ShareAlike 4.0 International)',
         'files': ['annotations.parquet', 'gpt.parquet', 'gemini.parquet', 'rule_based.parquet', 'labels.parquet', 'README.md'],
         'rows': {'annotations': len(A), 'gpt': 1793, 'gemini': 1793, 'rule_based': 1793, 'labels': len(LBL)},
         'paper': 'Rabih, Elmadani, Taha-Thomure & Habash (2026), Benchmarking Fine-Grained Readability Explanations for Arabic, IJCNLP-AACL 2026, pp. 3445-3472',
         'paper_url': 'https://aclanthology.org/2026.aaclong.156.pdf'},
        {'id': 'ST2026', 'name': 'BAREC Shared Task 2026 (document level)', 'repo': 'CAMeL-Lab/BAREC-Shared-Task-2026-doc',
         'url': f'{HF}/BAREC-Shared-Task-2026-doc',
         'licence': 'cc-by-sa-4.0 (Creative Commons Attribution-ShareAlike 4.0 International)',
         'files': ['data/train-00000-of-00001.parquet', 'data/validation-00000-of-00001.parquet', 'data/test-00000-of-00001.parquet', 'README.md'],
         'rows': {'train': 1518, 'validation': 194, 'test': 210},
         'paper': 'Elmadani, Habash & Taha-Thomure (2025), A Large and Balanced Corpus for Fine-grained Arabic Readability Assessment, Findings of ACL 2025',
         'paper_url': 'https://aclanthology.org/2025.findings-acl.1/'},
    ],
    'files': [],
}
for f in sorted(os.listdir(RAW)):
    p = os.path.join(RAW, f)
    stats['meta']['files'].append({'name': f, 'bytes': os.path.getsize(p),
                                   'sha256': hashlib.sha256(open(p, 'rb').read()).hexdigest()})

# ---------- BAREC-X ----------
x = stats['x']
x['n'] = len(A)
lvl_counts = collections.Counter(r['readability_level'] for r in A)
x['level_counts'] = {str(k): lvl_counts.get(k, 0) for k in LEVELS}
x['mean_level'] = round(st.mean(r['readability_level'] for r in A), 3)
x['median_level'] = median([r['readability_level'] for r in A])
x['level_share'] = {str(k): round(pct(lvl_counts.get(k, 0), len(A)), 2) for k in LEVELS}
x['levels_present'] = sorted(lvl_counts)
x['n_levels_present'] = len(lvl_counts)
x['max_level_count'] = max(lvl_counts.items(), key=lambda kv: kv[1])
x['min_level_count'] = min(lvl_counts.items(), key=lambda kv: kv[1])

wcounts = [len(words(r['sentence'])) for r in A]
chars = [len(r['sentence']) for r in A]
x['words_total'] = sum(wcounts)
x['chars_total'] = sum(chars)
x['words_mean'] = round(st.mean(wcounts), 3)
x['words_median'] = median(wcounts)
x['words_min'] = min(wcounts)
x['words_max'] = max(wcounts)
x['words_p90'] = sorted(wcounts)[int(0.9 * len(wcounts)) - 1]
x['words_sd'] = round(st.pstdev(wcounts), 3)
x['chars_mean'] = round(st.mean(chars), 3)
x['chars_per_word'] = round(sum(chars) / sum(wcounts), 3)
x['spearman_level_words'] = round(spearman([r['readability_level'] for r in A], wcounts), 3)
x['spearman_level_chars'] = round(spearman([r['readability_level'] for r in A], chars), 3)
cw = [len(s) / max(1, len(words(s))) for s in (r['sentence'] for r in A)]
x['spearman_level_charsperword'] = round(spearman([r['readability_level'] for r in A], cw), 3)
x['sentences_multiword'] = sum(1 for w in wcounts if w >= 5)

per_level_words = {}
for k in LEVELS:
    sub = [len(words(r['sentence'])) for r in A if r['readability_level'] == k]
    per_level_words[str(k)] = {'n': len(sub), 'mean': round(st.mean(sub), 3) if sub else None,
                               'median': median(sub) if sub else None,
                               'max': max(sub) if sub else None, 'min': min(sub) if sub else None}
x['per_level_words'] = per_level_words

# dimensions
dim_present = {d: collections.Counter() for d in DIMS}
dim_codes = {d: collections.Counter() for d in DIMS}
for r in A:
    for d in DIMS:
        if r[d]:
            dim_present[d][r['readability_level']] += 1
            for c in r[d]:
                dim_codes[d][c] += 1
x['dim_present'] = {d: {str(k): dim_present[d].get(k, 0) for k in LEVELS} for d in DIMS}
x['dim_share'] = {d: round(pct(sum(dim_present[d].values()), len(A)), 3) for d in DIMS}
x['dim_share_by_level'] = {d: {str(k): round(pct(dim_present[d].get(k, 0), lvl_counts.get(k, 0)), 2) if lvl_counts.get(k) else None for k in LEVELS} for d in DIMS}
x['codes_used'] = {d: {c: n for c, n in dim_codes[d].most_common()} for d in DIMS}
all_codes = collections.Counter()
for d in DIMS:
    all_codes.update(dim_codes[d])
x['codes_total'] = sum(all_codes.values())
x['codes_distinct_used'] = len(all_codes)
x['codes_distinct_inventory'] = len(LBL)
x['codes_unused'] = sorted(set(l['code'] for l in LBL) - set(all_codes))
x['codes_unknown'] = sorted(set(all_codes) - set(l['code'] for l in LBL))
desc = {l['code']: l['description_ar'] for l in LBL}
lev_of = {l['code']: l['level'] for l in LBL}
x['top_codes'] = [{'code': c, 'n': n, 'share': round(pct(n, len(A)), 2), 'desc': desc.get(c, ''), 'dim': next(d for d in DIMS if c in dim_codes[d])}
                  for c, n in all_codes.most_common(15)]
x['single_code_sentences'] = sum(1 for r in A if sum(len(r[d]) for d in DIMS) == 1)
x['labels_total'] = sum(all_codes.values())
x['labels_mean'] = round(x['labels_total'] / len(A), 3)
x['labels_dist'] = {str(k): sum(1 for r in A if sum(len(r[d]) for d in DIMS) == k) for k in range(0, 5)}
x['no_label'] = [{'id': r['id'], 'level': r['readability_level'], 'sentence': r['sentence']} for r in A if sum(len(r[d]) for d in DIMS) == 0]
x['no_label_n'] = len(x['no_label'])
x['no_label_levels'] = sorted({r['level'] for r in x['no_label']})
x['multi_label_n'] = sum(1 for r in A if sum(len(r[d]) for d in DIMS) > 1)
x['multi_label_share'] = round(pct(x['multi_label_n'], len(A)), 3)

# wrong-level codes (label whose embedded level differs from the sentence level)
wrong = []
for r in A:
    for d in DIMS:
        for c in r[d]:
            m = re.match(r'^([OWMSVC])(\d+)-(\d+|O)$', c)
            if m and m.group(3) != 'O' and int(m.group(2)) != r['readability_level']:
                wrong.append({'id': r['id'], 'level': r['readability_level'], 'code': c})
x['wrong_level_codes'] = len(wrong)
x['wrong_level_examples'] = wrong[:8]
x['codes_other_suffix'] = sum(1 for r in A for d in DIMS for c in r[d] if c.endswith('-O'))
x['codes_no_level'] = sum(1 for l in LBL if l['level'] is None)
x['labels_has_num_sentences'] = 'num_sentences' in (LBL[0].keys() if LBL else {})

# diacritics
DIAC = re.compile(r'[\u064B-\u0652\u0670\u0640]')
x['with_diacritics'] = sum(1 for r in A if DIAC.search(r['sentence']))
x['with_diacritics_share'] = round(pct(x['with_diacritics'], len(A)), 3)

# bands
bands = {}
for bid, lo, hi in BANDS:
    sub = [r for r in A if lo <= r['readability_level'] <= hi]
    labs = sum(sum(len(r[d]) for d in DIMS) for r in sub)
    bands[bid] = {'lo': lo, 'hi': hi, 'n': len(sub), 'share': round(pct(len(sub), len(A)), 2),
                  'words_mean': round(st.mean([len(words(r['sentence'])) for r in sub]), 3) if sub else None,
                  'labels_mean': round(labs / len(sub), 3) if sub else None,
                  'multi_share': round(pct(sum(1 for r in sub if sum(len(r[d]) for d in DIMS) > 1), len(sub)), 2) if sub else None}
stats['bands']['x'] = bands

# systems
sys_out = {}
gold = {r['id']: r for r in A}
for k, t in SYS.items():
    ex = cat = 0; jac = []; nlab = []
    per_dim = {d: 0 for d in DIMS}
    for r in t:
        g = gold[r['id']]
        gs = set(c for d in DIMS for c in g[d]); ps = set(c for d in DIMS for c in r[d])
        gd = set(d for d in DIMS if g[d]); pd = set(d for d in DIMS if r[d])
        ex += gs == ps; cat += gd == pd
        u = gs | ps
        jac.append(len(gs & ps) / len(u) if u else 1.0)
        nlab.append(len(ps))
        for d in DIMS:
            per_dim[d] += set(g[d]) == set(r[d])
    sys_out[k] = {'exact': round(pct(ex, len(t)), 2), 'category': round(pct(cat, len(t)), 2),
                  'jaccard': round(100 * st.mean(jac), 2), 'labels_mean': round(st.mean(nlab), 3),
                  'exact_n': ex, 'category_n': cat,
                  'per_dim': {d: round(pct(v, len(t)), 2) for d, v in per_dim.items()}}
# pairwise between systems
pair = {}
for a in SYS:
    for b in SYS:
        if a < b:
            same = sum(1 for ra, rb in zip(SYS[a], SYS[b]) if all(set(ra[d]) == set(rb[d]) for d in DIMS))
            pair[f'{a}|{b}'] = round(pct(same, len(SYS[a])), 2)
sys_out['pairwise'] = pair
x['systems'] = sys_out
x['n_systems'] = 3

# ---------- documents ----------
d = stats['d']
d['n'] = len(DOCS)
d['split_n'] = {sp: sum(1 for r in DOCS if r['split'] == sp) for sp in SPLITS}
d['split_share'] = {sp: round(pct(v, len(DOCS)), 2) for sp, v in d['split_n'].items()}
d['level_counts'] = {str(k): sum(1 for r in DOCS if r['Readability_Level_19'] == k) for k in LEVELS}
d['level_share'] = {str(k): round(pct(v, len(DOCS)), 2) for k, v in d['level_counts'].items()}
d['level_counts_by_split'] = {sp: {str(k): sum(1 for r in DOCS if r['split'] == sp and r['Readability_Level_19'] == k) for k in LEVELS} for sp in SPLITS}
d['mean_level'] = round(st.mean(r['Readability_Level_19'] for r in DOCS), 3)
d['median_level'] = median([r['Readability_Level_19'] for r in DOCS])
d['mean_level_by_split'] = {sp: round(st.mean([r['Readability_Level_19'] for r in DOCS if r['split'] == sp]), 3) for sp in SPLITS}
d['levels_present'] = sorted({r['Readability_Level_19'] for r in DOCS})
d['min_level'] = min(d['levels_present']); d['max_level'] = max(d['levels_present'])
d['levels_absent'] = [k for k in LEVELS if k not in d['levels_present']]

d['words_total'] = sum(r['Word_Count'] for r in DOCS)
tok = {r['ID']: len(words(r['Sentences'])) for r in DOCS}
d['tokens_total'] = sum(tok.values())
d['words_mean'] = round(st.mean(r['Word_Count'] for r in DOCS), 3)
d['words_median'] = median([r['Word_Count'] for r in DOCS])
d['words_min'] = min(r['Word_Count'] for r in DOCS)
d['words_max'] = max(r['Word_Count'] for r in DOCS)
d['tokens_median'] = median(list(tok.values()))
d['sent_mean'] = round(st.mean(r['Sentence_Count'] for r in DOCS), 3)
d['sent_median'] = median([r['Sentence_Count'] for r in DOCS])
d['sent_max'] = max(r['Sentence_Count'] for r in DOCS)
d['wps_mean'] = round(d['words_total'] / sum(r['Sentence_Count'] for r in DOCS), 3)
d['wps_median'] = median([r['Word_Count'] / r['Sentence_Count'] for r in DOCS])
d['spearman_level_words'] = round(spearman([r['Readability_Level_19'] for r in DOCS], [r['Word_Count'] for r in DOCS]), 3)
d['spearman_level_wps'] = round(spearman([r['Readability_Level_19'] for r in DOCS], [r['Word_Count'] / r['Sentence_Count'] for r in DOCS]), 3)
d['spearman_level_sent'] = round(spearman([r['Readability_Level_19'] for r in DOCS], [r['Sentence_Count'] for r in DOCS]), 3)
per_level_words_d = {}
for k in LEVELS:
    sub = [r['Word_Count'] for r in DOCS if r['Readability_Level_19'] == k]
    per_level_words_d[str(k)] = {'n': len(sub), 'mean': round(st.mean(sub), 3) if sub else None, 'median': median(sub) if sub else None}
d['per_level_words'] = per_level_words_d
d['per_level_wps'] = {str(k): (round(st.mean([r['Word_Count'] / r['Sentence_Count'] for r in DOCS if r['Readability_Level_19'] == k]), 3)
                                if any(r['Readability_Level_19'] == k for r in DOCS) else None) for k in LEVELS}

# word-count reproducibility
mism = [(r['ID'], r['Word_Count'], tok[r['ID']]) for r in DOCS if r['Word_Count'] != tok[r['ID']]]
d['wc_mismatch_n'] = len(mism)
d['wc_mismatch_share'] = round(pct(len(mism), len(DOCS)), 2)
d['wc_ratio_median'] = round(median([r['Word_Count'] / max(1, tok[r['ID']]) for r in DOCS]), 3)
d['wc_examples'] = [{'id': a, 'field': b, 'tokens': c} for a, b, c in mism[:6]]
d['sc_mismatch_n'] = sum(1 for r in DOCS if r['Sentence_Count'] != len([l for l in r['Sentences'].split('\n') if l.strip()]))
d['total_vs_tokens_diff'] = d['words_total'] - d['tokens_total']

# domains, classes, sources
d['domain_n'] = {k: sum(1 for r in DOCS if r['Domain'] == k) for k in DOMAINS}
d['domain_share'] = {k: round(pct(v, len(DOCS)), 2) for k, v in d['domain_n'].items()}
d['domain_mean_level'] = {k: round(st.mean([r['Readability_Level_19'] for r in DOCS if r['Domain'] == k]), 3) for k in DOMAINS}
d['domain_words'] = {k: sum(r['Word_Count'] for r in DOCS if r['Domain'] == k) for k in DOMAINS}
d['domain_level'] = {k: {str(l): sum(1 for r in DOCS if r['Domain'] == k and r['Readability_Level_19'] == l) for l in LEVELS} for k in DOMAINS}
d['domain_wps'] = {k: round(st.mean([r['Word_Count'] / r['Sentence_Count'] for r in DOCS if r['Domain'] == k]), 3) for k in DOMAINS}
d['class_n'] = {k: sum(1 for r in DOCS if r['Text_Class'] == k) for k in CLASSES}
d['class_share'] = {k: round(pct(v, len(DOCS)), 2) for k, v in d['class_n'].items()}
d['class_mean_level'] = {k: round(st.mean([r['Readability_Level_19'] for r in DOCS if r['Text_Class'] == k]), 3) for k in CLASSES}
d['class_level_range'] = {k: [min([r['Readability_Level_19'] for r in DOCS if r['Text_Class'] == k]),
                              max([r['Readability_Level_19'] for r in DOCS if r['Text_Class'] == k])] for k in CLASSES}
d['class_level'] = {k: {str(l): sum(1 for r in DOCS if r['Text_Class'] == k and r['Readability_Level_19'] == l) for l in LEVELS} for k in CLASSES}
d['class_words_mean'] = {k: round(st.mean([r['Word_Count'] for r in DOCS if r['Text_Class'] == k]), 3) for k in CLASSES}

src = {}
for s in SOURCES:
    sub = [r for r in DOCS if r['Source'] == s]
    src[s] = {'n': len(sub), 'words': sum(r['Word_Count'] for r in sub),
              'mean_level': round(st.mean([r['Readability_Level_19'] for r in sub]), 3),
              'splits': {sp: sum(1 for r in sub if r['split'] == sp) for sp in SPLITS},
              'domains': sorted({r['Domain'] for r in sub}),
              'wps': round(st.mean([r['Word_Count'] / r['Sentence_Count'] for r in sub]), 3)}
d['sources'] = src
d['n_sources'] = len(SOURCES)
d['top_sources_docs'] = sorted(src.items(), key=lambda kv: -kv[1]['n'])[:10]
d['top_sources_words'] = sorted(src.items(), key=lambda kv: -kv[1]['words'])[:10]
d['sources_single_split'] = sorted([s for s, v in src.items() if sum(1 for v2 in v['splits'].values() if v2 > 0) == 1])
d['sources_missing_test'] = sorted([s for s, v in src.items() if v['splits']['test'] == 0])
d['top5_share'] = round(pct(sum(v['n'] for s, v in sorted(src.items(), key=lambda kv: -kv[1]['n'])[:5]), len(DOCS)), 2)
d['hhi_sources'] = round(sum((v['n'] / len(DOCS) * 100) ** 2 for v in src.values()), 1)
d['hardest_source'] = max(src.items(), key=lambda kv: kv[1]['mean_level'])
d['easiest_source'] = min(src.items(), key=lambda kv: kv[1]['mean_level'])
d['largest_source'] = max(src.items(), key=lambda kv: kv[1]['words'])

d['long_docs'] = sum(1 for r in DOCS if r['Word_Count'] >= 500)
d['long_docs_share'] = round(pct(d['long_docs'], len(DOCS)), 2)
d['long_docs_word_share'] = round(pct(sum(r['Word_Count'] for r in DOCS if r['Word_Count'] >= 500), d['words_total']), 2)
d['short_docs'] = sum(1 for r in DOCS if r['Word_Count'] < 50)
d['short_docs_share'] = round(pct(d['short_docs'], len(DOCS)), 2)
d['one_sentence_docs'] = sum(1 for r in DOCS if r['Sentence_Count'] == 1)
d['author_hash'] = sum(1 for r in DOCS if r['Author'] == '#')
d['book_hash'] = sum(1 for r in DOCS if r['Book'] == '#')
d['author_hash_share'] = round(pct(d['author_hash'], len(DOCS)), 2)
d['book_hash_share'] = round(pct(d['book_hash'], len(DOCS)), 2)
d['hard_share_16plus'] = round(pct(sum(1 for r in DOCS if r['Readability_Level_19'] >= 16), len(DOCS)), 2)
d['easy_share_12minus'] = round(pct(sum(1 for r in DOCS if r['Readability_Level_19'] <= 12), len(DOCS)), 2)

# split balance
d['split_dev_vs_target'] = {sp: round(d['split_share'][sp] - t, 2) for sp, t in zip(SPLITS, (80, 10, 10))}
# chi-square level x split
chi = 0.0
for l in LEVELS:
    tot_l = d['level_counts'][str(l)]
    for sp in SPLITS:
        obs = d['level_counts_by_split'][sp][str(l)]
        exp = tot_l * d['split_n'][sp] / len(DOCS)
        if exp > 0:
            chi += (obs - exp) ** 2 / exp
d['chi2_level_split'] = round(chi, 2)
d['chi2_df'] = (len(d['levels_present']) - 1) * (len(SPLITS) - 1)
d['class_by_split'] = {sp: {k: sum(1 for r in DOCS if r['split'] == sp and r['Text_Class'] == k) for k in CLASSES} for sp in SPLITS}
d['domain_by_split'] = {sp: {k: sum(1 for r in DOCS if r['split'] == sp and r['Domain'] == k) for k in DOMAINS} for sp in SPLITS}
d['split_class_share'] = {sp: {k: round(pct(v, d['split_n'][sp]), 2) for k, v in d['class_by_split'][sp].items()} for sp in SPLITS}

# mapping 19 -> 7/5/3
mp = collections.defaultdict(set)
for r in DOCS:
    mp[r['Readability_Level_19']].add((r['Readability_Level_7'], r['Readability_Level_5'], r['Readability_Level_3']))
d['mapping'] = {str(k): sorted(list(v)) for k, v in sorted(mp.items())}
d['mapping_consistent'] = all(len(v) == 1 for v in mp.values())
d['level_string_mismatch'] = sum(1 for r in DOCS if not r['Readability_Level'].startswith(str(r['Readability_Level_19']) + '-'))
d['level_names'] = {str(k): sorted({r['Readability_Level'] for r in DOCS if r['Readability_Level_19'] == k})[0] for k in d['levels_present']}

# duplicates
d['dup_ids'] = len(DOCS) - len({r['ID'] for r in DOCS})
d['dup_docs'] = len(DOCS) - len({r['Document'] for r in DOCS})
d['dup_text'] = len(DOCS) - len({r['Sentences'] for r in DOCS})

# bands for docs
bd = {}
for bid, lo, hi in BANDS:
    sub = [r for r in DOCS if lo <= r['Readability_Level_19'] <= hi]
    bd[bid] = {'lo': lo, 'hi': hi, 'n': len(sub), 'share': round(pct(len(sub), len(DOCS)), 2),
               'words_mean': round(st.mean([r['Word_Count'] for r in sub]), 3) if sub else None,
               'wps_mean': round(st.mean([r['Word_Count'] / r['Sentence_Count'] for r in sub]), 3) if sub else None,
               'sent_mean': round(st.mean([r['Sentence_Count'] for r in sub]), 3) if sub else None}
stats['bands']['d'] = bd

# ---------- cross ----------
c = stats['c']
sent2lvl = {r['sentence'].strip(): r['readability_level'] for r in A if r['sentence'].strip()}
c['x_sentences'] = len(sent2lvl)
per_split_hits = {sp: 0 for sp in SPLITS}
docs_hits = 0
doc_hit_levels = []
for r in DOCS:
    txt = r['Sentences']
    lv = [v for s, v in sent2lvl.items() if s in txt]
    if lv:
        docs_hits += 1
        per_split_hits[r['split']] += len(lv)
        doc_hit_levels.append({'id': r['ID'], 'split': r['split'], 'doc_level': r['Readability_Level_19'],
                               'n': len(lv), 'max': max(lv), 'min': min(lv)})
c['overlap_sentences'] = sum(1 for s in sent2lvl if s in '\n'.join(x2['Sentences'] for x2 in DOCS))
c['overlap_share'] = round(pct(c['overlap_sentences'], len(sent2lvl)), 2)
c['docs_with_overlap'] = docs_hits
c['docs_with_overlap_share'] = round(pct(docs_hits, len(DOCS)), 2)
c['overlap_by_split'] = per_split_hits
c['multi_hit_docs'] = [h for h in doc_hit_levels if h['n'] >= 2]
c['multi_hit_n'] = len(c['multi_hit_docs'])
c['doc_eq_max'] = sum(1 for h in c['multi_hit_docs'] if h['doc_level'] == h['max'])
c['doc_ge_max'] = sum(1 for h in c['multi_hit_docs'] if h['doc_level'] >= h['max'])
c['doc_eq_max_share'] = round(pct(c['doc_eq_max'], c['multi_hit_n']), 2)
c['doc_above_max'] = sum(1 for h in c['multi_hit_docs'] if h['doc_level'] > h['max'])
c['doc_below_max'] = sum(1 for h in c['multi_hit_docs'] if h['doc_level'] < h['max'])
c['level_gap_mean'] = round(st.mean([h['doc_level'] - h['max'] for h in c['multi_hit_docs']]), 3)
c['mean_diff'] = round(d['mean_level'] - x['mean_level'], 3)
c['median_diff'] = d['median_level'] - x['median_level']
c['x_share_low'] = round(pct(sum(v for k, v in x['level_counts'].items() if int(k) <= 9), len(A)), 2)
c['d_share_low'] = round(pct(sum(v for k, v in d['level_counts'].items() if int(k) <= 9), len(DOCS)), 2)
c['x_share_high'] = round(pct(sum(v for k, v in x['level_counts'].items() if int(k) >= 16), len(A)), 2)
c['d_share_high'] = round(pct(sum(v for k, v in d['level_counts'].items() if int(k) >= 16), len(DOCS)), 2)
# Jensen-Shannon distance between level distributions
import math
def jsd(p, q):
    def norm(m):
        s = sum(m.values()); return {k: v / s for k, v in m.items()}
    P, Q = norm(p), norm(q)
    keys = set(P) | set(Q)
    M = {k: (P.get(k, 0) + Q.get(k, 0)) / 2 for k in keys}
    def kl(a, b):
        return sum(a[k] * math.log2(a[k] / b[k]) for k in keys if a.get(k, 0) > 0)
    return round((0.5 * kl(P, M) + 0.5 * kl(Q, M)) ** 0.5, 4)
c['jsd_levels'] = jsd({k: v for k, v in x['level_counts'].items()}, {k: v for k, v in d['level_counts'].items()})
# L1 distance
c['l1_levels'] = round(sum(abs(x['level_share'][k] - d['level_share'][k]) for k in map(str, LEVELS)) / 2, 3)
c['x_levels_absent_in_d'] = [k for k in LEVELS if d['level_counts'][str(k)] == 0]
c['d_levels_absent_in_x'] = [k for k in LEVELS if x['level_counts'][str(k)] == 0]
c['total_words_both'] = x['words_total'] + d['words_total']
c['avg_words_x'] = x['words_mean']
c['avg_words_d'] = d['words_mean']
c['ratio_words'] = round(d['words_mean'] / x['words_mean'], 3)

json.dump(stats, open(f'{OUT}/stats.json', 'w'), ensure_ascii=False, indent=1)

# duplicate sentence rows in BAREC-X
sentc = collections.Counter(r['sentence'] for r in A)
x['distinct_sentences'] = len(sentc)
x['dup_rows'] = len(A) - len(sentc)
x['dup_rows_share'] = round(pct(x['dup_rows'], len(A)), 3)
dup_by_level = collections.Counter(r['readability_level'] for r in A if sentc[r['sentence']] > 1)
x['dup_by_level'] = {str(k): dup_by_level.get(k, 0) for k in LEVELS}
x['dup_top'] = [{'sentence': s, 'n': n, 'level': next(r['readability_level'] for r in A if r['sentence'] == s)}
                for s, n in sentc.most_common(6) if n > 1]
x['dup_level_consistent'] = all(len({r['readability_level'] for r in A if r['sentence'] == s}) == 1 for s, n in sentc.items() if n > 1)

# OLS regressions (ordinary least squares, y = a + b*x)
def ols(xs, ys):
    n = len(xs); mx = st.mean(xs); my = st.mean(ys)
    sxx = sum((a - mx) ** 2 for a in xs); sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    b = sxy / sxx; a = my - b * mx
    ss_tot = sum((b2 - my) ** 2 for b2 in ys)
    ss_res = sum((b2 - (a + b * a2)) ** 2 for a2, b2 in zip(xs, ys))
    return {'a': round(a, 4), 'b': round(b, 4), 'r2': round(1 - ss_res / ss_tot, 4)}
x['ols_words'] = ols([r['readability_level'] for r in A], [len(words(r['sentence'])) for r in A])
x['ols_chars'] = ols([r['readability_level'] for r in A], [len(r['sentence']) for r in A])
d['ols_words'] = ols([r['Readability_Level_19'] for r in DOCS], [r['Word_Count'] for r in DOCS])
d['ols_wps'] = ols([r['Readability_Level_19'] for r in DOCS], [r['Word_Count'] / r['Sentence_Count'] for r in DOCS])
d['ols_sent'] = ols([r['Readability_Level_19'] for r in DOCS], [r['Sentence_Count'] for r in DOCS])

# Majed magazine by year (year taken from the file name, not from a data column)
maj = []
for r in DOCS:
    m = re.match(r'BAREC_Majed_(\d+)_(\d{4})_(\d+)\.txt', r['Document'])
    if m:
        maj.append({'year': int(m.group(2)), 'issue': int(m.group(1)), 'part': int(m.group(3)),
                    'level': r['Readability_Level_19'], 'words': r['Word_Count'], 'split': r['split']})
d['majed'] = {'n': len(maj),
              'years': sorted({m['year'] for m in maj}),
              'by_year': {str(y): {'n': sum(1 for m in maj if m['year'] == y),
                                   'mean_level': round(st.mean([m['level'] for m in maj if m['year'] == y]), 3),
                                   'words': sum(m['words'] for m in maj if m['year'] == y),
                                   'mean_words': round(st.mean([m['words'] for m in maj if m['year'] == y]), 1),
                                   'issues': sorted({m['issue'] for m in maj if m['year'] == y})}
                           for y in sorted({m['year'] for m in maj})}}
d['majed']['spearman_year_level'] = round(spearman([m['year'] for m in maj], [m['level'] for m in maj]), 3)
d['majed']['first_year'] = min(d['majed']['years']); d['majed']['last_year'] = max(d['majed']['years'])
d['majed']['span'] = d['majed']['last_year'] - d['majed']['first_year']

# ---------- row tables for the app ----------
sidx = {s: i for i, s in enumerate(SOURCES)}
xrows = []
for r in A:
    xrows.append([r['id'], r['readability_level'], len(words(r['sentence'])), len(r['sentence']),
                  r['spelling'], r['word_count'], r['morphology'], r['syntax'], r['vocabulary'], r['content'],
                  r['sentence']])
drows = []
for r in DOCS:
    drows.append([r['ID'], SPLITS.index(r['split']), r['Readability_Level_19'], r['Readability_Level_7'],
                  r['Readability_Level_5'], r['Readability_Level_3'], r['Word_Count'], tok[r['ID']],
                  r['Sentence_Count'], sidx[r['Source']], DOMAINS.index(r['Domain']), CLASSES.index(r['Text_Class']),
                  len(r['Sentences']), r['Document'], r['Author'], r['Sentences'][:180]])
json.dump({'x': xrows, 'd': drows, 'sources': SOURCES, 'splits': SPLITS, 'domains': DOMAINS, 'classes': CLASSES},
          open(f'{OUT}/rows.json', 'w'), ensure_ascii=False)

# ---------- digest ----------
print('X n', x['n'], 'mean', x['mean_level'], 'median', x['median_level'])
print('X level counts', x['level_counts'])
print('X words mean/med/min/max/p90', x['words_mean'], x['words_median'], x['words_min'], x['words_max'], x['words_p90'], 'chars/word', x['chars_per_word'])
print('X spearman level~words', x['spearman_level_words'], '~chars', x['spearman_level_chars'], '~cpw', x['spearman_level_charsperword'])
print('X dim share', x['dim_share'])
print('X labels total', x['labels_total'], 'mean', x['labels_mean'], 'dist', x['labels_dist'], 'multi', x['multi_label_n'])
print('X codes used', x['codes_distinct_used'], 'of', x['codes_distinct_inventory'], 'unused', x['codes_unused'], 'unknown', x['codes_unknown'])
print('X wrong-level codes', x['wrong_level_codes'], 'other-suffix', x['codes_other_suffix'], 'no-label n', x['no_label_n'], x['no_label_levels'])
print('X top codes', [(t['code'], t['n']) for t in x['top_codes'][:8]])
print('X diacritics', x['with_diacritics'], x['with_diacritics_share'])
print('X systems', {k: (v['exact'], v['category'], v['jaccard'], v['labels_mean']) for k, v in x['systems'].items() if k != 'pairwise'})
print('X pairwise', x['systems']['pairwise'])
print('X per-dim exact gpt', x['systems']['gpt']['per_dim'])
print('bands x', stats['bands']['x'])
print('D n', d['n'], 'splits', d['split_n'], d['split_share'], 'mean', d['mean_level'], 'median', d['median_level'])
print('D levels present', d['levels_present'], 'absent', d['levels_absent'])
print('D level counts', d['level_counts'])
print('D words total', d['words_total'], 'tokens', d['tokens_total'], 'mean', d['words_mean'], 'median', d['words_median'], 'max', d['words_max'])
print('D sent mean', d['sent_mean'], 'wps', d['wps_mean'], d['wps_median'])
print('D spearman words', d['spearman_level_words'], 'wps', d['spearman_level_wps'], 'sent', d['spearman_level_sent'])
print('D wc mismatch', d['wc_mismatch_n'], d['wc_mismatch_share'], 'ratio', d['wc_ratio_median'], 'sc mismatch', d['sc_mismatch_n'])
print('D domains', d['domain_n'], d['domain_mean_level'], d['domain_words'], d['domain_wps'])
print('D classes', d['class_n'], d['class_mean_level'], d['class_level_range'], d['class_words_mean'])
print('D top sources docs', [(s, v['n'], v['mean_level']) for s, v in d['top_sources_docs']])
print('D top sources words', [(s, v['words']) for s, v in d['top_sources_words']])
print('D single-split sources', d['sources_single_split'], 'no test', d['sources_missing_test'])
print('D hhi', d['hhi_sources'], 'top5', d['top5_share'], 'hardest', d['hardest_source'], 'easiest', d['easiest_source'])
print('D long', d['long_docs'], d['long_docs_share'], d['long_docs_word_share'], 'short', d['short_docs'], d['short_docs_share'], '1sent', d['one_sentence_docs'])
print('D hashes author/book', d['author_hash'], d['author_hash_share'], d['book_hash'], d['book_hash_share'])
print('D split dev', d['split_dev_vs_target'], 'chi2', d['chi2_level_split'], 'df', d['chi2_df'])
print('D split class share', d['split_class_share'])
print('D mapping ok', d['mapping_consistent'], 'mapping', d['mapping'])
print('D dup', d['dup_ids'], d['dup_docs'], d['dup_text'], 'level string mismatch', d['level_string_mismatch'])
print('bands d', stats['bands']['d'])
print('C overlap', c['overlap_sentences'], c['overlap_share'], 'docs', c['docs_with_overlap'], c['docs_with_overlap_share'], c['overlap_by_split'])
print('C multi-hit', c['multi_hit_n'], 'eq max', c['doc_eq_max'], c['doc_eq_max_share'], 'above', c['doc_above_max'], 'below', c['doc_below_max'], 'gap', c['level_gap_mean'])
print('C mean diff', c['mean_diff'], 'jsd', c['jsd_levels'], 'l1', c['l1_levels'], 'low shares', c['x_share_low'], c['d_share_low'], 'high', c['x_share_high'], c['d_share_high'])
print('C ratio words', c['ratio_words'], 'total', c['total_words_both'])
print('X dup rows', x['dup_rows'], x['dup_rows_share'], 'distinct', x['distinct_sentences'], 'consistent', x['dup_level_consistent'], 'top', x['dup_top'])
print('X ols', x['ols_words'], x['ols_chars'])
print('D ols', d['ols_words'], d['ols_wps'], d['ols_sent'])
print('Majed', d['majed'])

json.dump(stats, open(f'{OUT}/stats.json', 'w'), ensure_ascii=False, indent=1)
print('stats re-dumped with dup/ols/majed blocks')

# ---------- benchmark block: systems scored per readability level ----------
B = {'per_level': {}, 'per_band': {}, 'by_gold_count': {}, 'no_label_systems': {}, 'confusion': {}, 'best_worst': {}, 'cross_level': {}}
SYSK = ['gpt', 'gemini', 'rule_based']
def sets(r):
    return ({c for d in DIMS for c in r[d]}, {d for d in DIMS if r[d]})
for k in LEVELS:
    sub = [r for r in A if r['readability_level'] == k]
    if not sub:
        continue
    e = {'n': len(sub)}
    for sk in SYSK:
        t = {r['id']: r for r in SYS[sk]}
        ex = cat = 0; rec = []; jac = []; nl = []
        for r in sub:
            p = t[r['id']]
            gs, gd = sets(r); ps, pdm = sets(p)
            ex += gs == ps; cat += gd == pdm
            rec.append(len(gs & ps) / len(gs) if gs else 1.0)
            u = gs | ps
            jac.append(len(gs & ps) / len(u) if u else 1.0)
            nl.append(len(ps))
        e[sk] = {'exact': round(pct(ex, len(sub)), 2), 'category': round(pct(cat, len(sub)), 2),
                 'recall': round(100 * st.mean(rec), 2), 'jaccard': round(100 * st.mean(jac), 2),
                 'labels_mean': round(st.mean(nl), 3)}
    B['per_level'][str(k)] = e
# per band with per-dimension accuracy
for bid, lo, hi in BANDS:
    sub = [r for r in A if lo <= r['readability_level'] <= hi]
    e = {'lo': lo, 'hi': hi, 'n': len(sub)}
    for sk in SYSK:
        t = {r['id']: r for r in SYS[sk]}
        ex = cat = 0; per_dim = {d: 0 for d in DIMS}
        for r in sub:
            p = t[r['id']]
            gs, gd = sets(r); ps, pdm = sets(p)
            ex += gs == ps; cat += gd == pdm
            for d in DIMS:
                per_dim[d] += set(r[d]) == set(p[d])
        e[sk] = {'exact': round(pct(ex, len(sub)), 2), 'category': round(pct(cat, len(sub)), 2),
                 'per_dim': {d: round(pct(per_dim[d], len(sub)), 2) for d in DIMS}}
    B['per_band'][bid] = e
# by gold label count
for cnt in (0, 1, 2, 3, 4):
    sub = [r for r in A if sum(len(r[d]) for d in DIMS) == cnt]
    if not sub:
        continue
    e = {'n': len(sub)}
    for sk in SYSK:
        t = {r['id']: r for r in SYS[sk]}
        ex = sum(1 for r in sub if sets(r)[0] == sets(t[r['id']])[0])
        cat = sum(1 for r in sub if sets(r)[1] == sets(t[r['id']])[1])
        e[sk] = {'exact': round(pct(ex, len(sub)), 2), 'category': round(pct(cat, len(sub)), 2)}
    B['by_gold_count'][str(cnt)] = e
# no-label sentences
nl = [r for r in A if not any(r[d] for d in DIMS)]
e = {'n': len(nl)}
for sk in SYSK:
    t = {r['id']: r for r in SYS[sk]}
    e[sk] = {'empty': round(pct(sum(1 for r in nl if not any(t[r['id']][d] for d in DIMS)), len(nl)), 2)}
B['no_label_systems'] = e
# substitution: when gold dimension set differs, what does the system answer instead
for sk in SYSK:
    t = {r['id']: r for r in SYS[sk]}
    sub_count = 0; added = collections.Counter(); dropped = collections.Counter(); same = 0
    for r in A:
        p = t[r['id']]
        gd = {d for d in DIMS if r[d]}; pdm = {d for d in DIMS if p[d]}
        if gd == pdm:
            same += 1; continue
        sub_count += 1
        for d in pdm - gd: added[d] += 1
        for d in gd - pdm: dropped[d] += 1
    B['confusion'][sk] = {'differs': sub_count, 'same': same,
                          'added': added.most_common(6), 'dropped': dropped.most_common(6)}
# best and worst level (n>=20) per system
for sk in SYSK:
    cand = [(k, v[sk]['exact'], v['n']) for k, v in B['per_level'].items() if v['n'] >= 20]
    best = max(cand, key=lambda x: x[1]); worst = min(cand, key=lambda x: x[1])
    B['best_worst'][sk] = {'best': best, 'worst': worst}
# do systems fail on the same levels?
ks = sorted(B['per_level'], key=int)
B['cross_level']['spearman_gpt_gemini'] = round(spearman([B['per_level'][k]['gpt']['exact'] for k in ks],
                                                         [B['per_level'][k]['gemini']['exact'] for k in ks]), 3)
B['cross_level']['spearman_gpt_rule'] = round(spearman([B['per_level'][k]['gpt']['exact'] for k in ks],
                                                       [B['per_level'][k]['rule_based']['exact'] for k in ks]), 3)
B['cross_level']['level_of_max_gold_labels'] = max(((k, v['n']) for k, v in B['per_level'].items()), key=lambda x: x[1])
B['cross_level']['acc_spread_gpt'] = round(max(v['gpt']['exact'] for v in B['per_level'].values()) -
                                           min(v['gpt']['exact'] for v in B['per_level'].values()), 2)
B['cross_level']['acc_spread_rule'] = round(max(v['rule_based']['exact'] for v in B['per_level'].values()) -
                                            min(v['rule_based']['exact'] for v in B['per_level'].values()), 2)
B['cross_level']['cat_spread_gpt'] = round(max(v['gpt']['category'] for v in B['per_level'].values()) -
                                           min(v['gpt']['category'] for v in B['per_level'].values()), 2)
stats['bench'] = B
json.dump(stats, open(f'{OUT}/stats.json', 'w'), ensure_ascii=False, indent=1)
print('BENCH per_level', {k: (v['n'], v['gpt']['exact'], v['gpt']['category'], v['gemini']['exact'], v['rule_based']['exact'], v['rule_based']['category']) for k, v in B['per_level'].items()})
print('BENCH per_band', {k: (v['n'], v['gpt']['exact'], v['gpt']['category'], v['rule_based']['exact'], v['rule_based']['category']) for k, v in B['per_band'].items()})
print('BENCH by_gold_count', B['by_gold_count'])
print('BENCH no_label', B['no_label_systems'])
print('BENCH confusion', B['confusion'])
print('BENCH best_worst', B['best_worst'])
print('BENCH cross_level', B['cross_level'])
