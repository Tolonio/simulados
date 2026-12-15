"""Uso: python3 shared/build.py <pasta>. Junta meta.json, p*.json, th_*.json e why_*.json no template."""
import json, sys, os, re
here = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1]
meta = json.load(open(os.path.join(folder, 'meta.json')))
D = {'meta': meta}
sp = os.path.join(folder, 'src.json'); SRC = json.load(open(sp)) if os.path.exists(sp) else {}
for k, _ in meta['provas']:
    q = os.path.join(folder, f'{k.lower()}.json'); th = os.path.join(folder, f'th_{k.lower()}.json'); wh = os.path.join(folder, f'why_{k.lower()}.json')
    if not os.path.exists(q): continue
    qs = json.load(open(q))
    for x in qs:
        if x['id'] in SRC: x['src'] = SRC[x['id']]
    D[k] = {'q': qs, 'th': json.load(open(th)) if os.path.exists(th) else []}
    if os.path.exists(wh):
        why = json.load(open(wh))
        for t in D[k]['th']:
            if t['topic'] in why: t['why'] = why[t['topic']]

# ---- fórmulas gerais e glossário de símbolos para a caixa de dica ----
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symx import symbols, math_parts
from glossario import ALL as GLOSS
GL = GLOSS.get(os.path.basename(os.path.normpath(folder)), {})
def keyset(latex_list):
    out = []
    for s in latex_list:
        for b, sub in symbols(s):
            k = b + ('_' + sub if sub else '')
            if k not in out: out.append(k)
    return out
def look(k, topic):
    for scope in (topic, '*'):
        d = GL.get(scope, {})
        if k in d: return d[k]
    return None
def tex(k):
    b, _, sub = k.partition('_')
    if not sub: return b
    return b + '_{' + (sub if len(sub) <= 3 and sub.isascii() else '\\text{' + sub + '}') + '}'


for k, _ in meta['provas']:
    if k not in D: continue
    th = {x['topic']: x for x in D[k].get('th', [])}
    for x in D[k]['q']:
        hm = [m for h in x['hint'] for m in math_parts(h)]
        hs = set(keyset([m for h in x['hint'] for m in math_parts(h, clean=False)]))
        cand = []
        for fx in th.get(x['topic'], {}).get('f', []):
            fs = keyset([fx[0]]); ov = len(hs & set(fs))
            if ov >= (2 if len(hs) >= 3 else 1): cand.append((ov, fx[0]))
        cand.sort(key=lambda z: -z[0])
        if not x.get('fx'):
            x['fx'] = [c[1] for c in cand[:5]]
        seen, gl = set(), []
        for kk in keyset(hm + x['fx']) + [w for w in ('MF', 'MG') if any(re.search(r'\b' + w + r'\b', h) for h in x['hint'] + x['fx'])]:
            m = look(kk, x['topic'])
            if m is None and '_' in kk:
                continue
            if m and kk not in seen:
                seen.add(kk); gl.append([tex(kk), m])
        x['gl'] = gl

for fi in meta.get('finas', []):
    fi['qs'] = []
    for k, _ in meta['provas']:
        for x in D.get(k, {}).get('q', []):
            m = x.get('src', {}).get('t', '')
            if re.search(fi['re'], m):
                n = re.search(r'quest[ãa]o\s*([\w]+)', m)
                fi['qs'].append([k, x['id'], (f"Questão {n.group(1)}" if n else x['id']) + ' · ' + x['title']])
    fi['qs'].sort(key=lambda z: z[2])
s = json.dumps(D, ensure_ascii=False).replace('</', '<\\/')
t = open(os.path.join(here, 'template.html')).read()
for a, b in (('__TITLE__', meta['title']), ('__H1__', meta['h1']), ('__SUB__', meta['sub']), ('__ACC__', meta['acc']), ('__ACC2L__', meta['acc2'][0]), ('__ACC2D__', meta['acc2'][1]), ('__DATA__', s)):
    t = t.replace(a, b)
open(os.path.join(folder, 'index.html'), 'w').write(t)
print(folder, {k: len(v['q']) for k, v in D.items() if k != 'meta'})
