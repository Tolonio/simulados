"""Uso: python3 shared/build.py <pasta>. Junta meta.json, p*.json, th_*.json e why_*.json no template."""
import json, sys, os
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
import re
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
