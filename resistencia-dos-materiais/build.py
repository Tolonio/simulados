import json
D={}
for k in ['P1','P2','P3']:
    try: D[k]={'q':json.load(open(f'{k.lower()}.json')),'th':json.load(open(f'th_{k.lower()}.json'))}
    except FileNotFoundError: pass
s=json.dumps(D,ensure_ascii=False).replace('</','<\\/')
open('index.html','w').write(open('template.html').read().replace('__DATA__',s))
print({k:len(v['q']) for k,v in D.items()})
