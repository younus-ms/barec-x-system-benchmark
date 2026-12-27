"""Small helpers shared by the analysis modules."""
import json

S = json.load(open('.'))
X, D, C, M = S['x'], S['d'], S['c'], S['meta']
BX, BD = S['bands']['x'], S['bands']['d']
ANALYSES = []

def f(v, nd=None):
    if isinstance(v, str):
        return v
    if nd is None:
        if isinstance(v, float):
            v = round(v, 2)
        if isinstance(v, float) and v == int(v):
            v = int(v)
        return f'{v:,}'
    return f'{v:,.{nd}f}'

def pc(a, b, nd=2):
    """percentage string with the division shown"""
    v = 100.0 * a / b
    return f'{f(a)} ÷ {f(b)} × 100 = {v:,.{nd}f}%', round(v, nd)

def A(i, sec, tar, ten, figs, far, fen, aar, aen, car, cen):
    ANALYSES.append({'id': i, 'sec': sec, 'tar': tar, 'ten': ten, 'figs': figs,
                     'far': far, 'fen': fen, 'aar': aar, 'aen': aen, 'car': car, 'cen': cen})

R = json.load(open('.'))
RX, RD = R['x'], R['d']

def xw(row):
    return row[2]

ONE_WORD = sum(1 for r in RX if r[2] == 1)
LONG24 = sum(1 for r in RX if r[2] > 24)
LONG_EASY = sum(1 for r in RX if r[2] > 24 and r[1] <= 9)
LONG_HARD = sum(1 for r in RX if r[2] > 24 and r[1] >= 13)
LE12 = sum(1 for r in RX if r[1] <= 12)
LOW16 = sum(1 for r in RX if r[1] >= 16)
DOCS16 = sum(1 for r in RD if r[2] >= 16)
DOCS12 = sum(1 for r in RD if r[2] <= 12)
