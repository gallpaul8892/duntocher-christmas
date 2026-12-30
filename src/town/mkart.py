"""the copy that lives inside Claude: the same game with its small street files packed nine to a file. python3 town/mkart.py outdir"""
import os, re, sys, json, shutil
R = '/home/claude/duntocher-christmas'; O = sys.argv[1]; shutil.rmtree(O, ignore_errors=True); os.makedirs(O + '/real'); G = {}; I = {}; n = 0
for f in sorted(os.listdir(R + '/real')):
    p = f'{R}/real/{f}'; m = re.match(r'([tf])_(-?\d+)_(-?\d+)_([dn])\.bin$', f)
    if m: k = 3 if m[1] == 't' else 4; G.setdefault((m[1], m[4], int(m[2]) // k, int(m[3]) // k), []).append(f)
    elif os.path.isfile(p): os.link(p, f'{O}/real/{f}') if os.stat(p).st_dev == os.stat(O).st_dev else shutil.copy(p, f'{O}/real/{f}')
for (a, b, i, j), L in G.items():
    q = f'pk_{a}{b}_{i}_{j}.bin'; o = 0
    with open(f'{O}/real/{q}', 'wb') as w:
        for f in L: d = open(f'{R}/real/{f}', 'rb').read(); w.write(d); I[f] = [q, o, len(d)]; o += len(d)
json.dump(I, open(O + '/real/packs.json', 'w'), separators=(',', ':'))
SH = r"""<script>(()=>{const F=window.fetch.bind(window),C=new Map();let P=null;const load=p=>{let q=C.get(p);if(q){C.delete(p);C.set(p,q);return q}q=F('real/'+p).then(r=>{if(!r.ok)throw Error(p+' '+r.status);return r.arrayBuffer()});q.catch(()=>C.delete(p));C.set(p,q);if(C.size>9)C.delete(C.keys().next().value);return q},idx=()=>P||(P=F('real/packs.json').then(r=>{if(!r.ok)throw Error('packs '+r.status);return r.json()}).catch(e=>{P=null;throw e}));window.fetch=async(u,o)=>{const m=typeof u==='string'&&/^real\/([tf]_-?\d+_-?\d+_[dn]\.bin)/.exec(u);if(!m)return F(u,o);const e=(await idx())[m[1]];if(!e)return new Response('',{status:404});const b=await load(e[0]);return new Response(b.slice(e[1],e[1]+e[2]))}})()</script>
"""
s = open(R + '/index.html', encoding='utf-8').read(); k = s.index('<script'); open(O + '/index.html', 'w', encoding='utf-8').write(s[:k] + SH + s[k:])
L = os.listdir(O + '/real'); print(len(L) + 1, 'files', sum(os.path.getsize(f'{O}/real/{f}') for f in L) >> 20, 'MB, biggest', max(os.path.getsize(f'{O}/real/{f}') for f in L) >> 10, 'KB')
