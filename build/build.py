#!/usr/bin/env python3
# ERPコンサルタント学習ツール：データを検査して index.html・sw.js・manifest を作る
import json, sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sources import S, GROUPS
from cards import CARDS, CATS
from flows import FLOWS, RETURNS, ORDER_NOTE
from quiz import ORDER, MCQ, PAIRS
from cards2 import CATS2, MOVE, TABLES, TABLE_SRC, NEW
from flows2 import P2M, P2M_ORDER, ORG, MAPS, TRACE, TABLE_NAMES
from quiz2 import ORDER2, MCQ2, PAIRS2
CATS = CATS2
CARDS = CARDS + NEW
for c in CARDS:
    if c['id'] in MOVE: c['cat'] = MOVE[c['id']]
    if c['id'] in TABLES:
        c['tables'] = TABLES[c['id']]
        c['src'] = c['src'] + [x for x in TABLE_SRC.get(c['id'], []) if x not in c['src']]
FLOWS = dict(FLOWS); FLOWS['p2m'] = P2M
ORDER_NOTE = dict(ORDER_NOTE); ORDER_NOTE['p2m'] = P2M_ORDER
ORDER = ORDER + ORDER2; MCQ = MCQ + MCQ2; PAIRS = PAIRS + PAIRS2

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKED = '2026-12-24'
ids = {c['id'] for c in CARDS}
err = []
for c in CARDS:
    for k in ['one', 'df', 'easy', 'ana', 'field', 'why', 'ks', 'src', 'jp']:
        if not c.get(k): err.append(('missing', c['id'], k))
    err += [('src', c['id'], s) for s in c['src'] if s not in S]
    if c.get('pair') and c['pair'] not in ids: err.append(('pair', c['id']))
    if c['cat'] == 'it' and not (c.get('ipa') and c.get('text')): err.append(('it', c['id']))
    for k in c['ks']:
        if k[0] not in ('k1', 'k2', 'k3', 'k4'): err.append(('ks', c['id']))
for f in FLOWS.values():
    for st in f['steps']:
        for x in [st['card']] + st['masters'] + st['orgs'] + [r['card'] for r in st.get('rev', [])]:
            if x not in ids: err.append(('flow', x))
        for row in st['je']:
            if len(row) != 3 or (bool(row[0]) == bool(row[1])): err.append(('je', st['card'], row))
for r in RETURNS.values():
    err += [('ret', s['card']) for s in r['steps'] if s['card'] not in ids]
for q in ORDER + MCQ:
    if q['card'] not in ids: err.append(('qcard', q['id']))
    err += [('qsrc', q['id'], s) for s in q['src'] if s not in S]
for m in MCQ:
    if len(m['a']) != 4 or len(set(m['a'])) != 4: err.append(('mcq', m['id']))
for p in PAIRS:
    for k in ('a', 'b'):
        if ('l' + k) not in p and p[k] not in ids: err.append(('pair', p['id'], k))
    if 'la' in p and p.get('card') not in ids: err.append(('pcard', p['id']))
catids = {k for k, _ in CATS}
err += [('cat', c['id']) for c in CARDS if c['cat'] not in catids]
cids = [c['id'] for c in CARDS]
if len(cids) != len(set(cids)): err.append(('dup card', [x for x in cids if cids.count(x) > 1]))
for g in ORG['groups']:
    for r in g['rels']:
        if r[0] not in ids or (r[1] and r[1] not in ids): err.append(('org', r[:2]))
        err += [('orgsrc', x) for x in r[5] if x not in S]
for m in MAPS:
    for nd in m.get('nodes', []) + m.get('inputs', []) + ([m['result']] if 'result' in m else []):
        if nd[1] not in ids: err.append(('map', m['id'], nd[1]))
    err += [('mapsrc', x) for x in m['src'] if x not in S]
for t in TRACE.values():
    for st in t['steps']:
        if st['card'] not in ids: err.append(('trace', st['card']))
        err += [('tname', x) for x in st['tables'] if x not in TABLE_NAMES]
    err += [('trsrc', x) for x in t['src'] if x not in S]
qids = [q['id'] for q in ORDER + MCQ] + [p['id'] for p in PAIRS]
if len(qids) != len(set(qids)): err.append(('dup qid',))
for on in ORDER_NOTE.values():
    err += [('on', x) for x in on['src'] if x not in S]
if err:
    print('ERRORS', err); sys.exit(1)

now = datetime.datetime.now(datetime.timezone.utc)
ver = 'erp-' + now.strftime('%Y%m%d%H%M')
data = dict(cats=CATS, cards=CARDS, flows=FLOWS, returns=RETURNS, orderNote=ORDER_NOTE, org=ORG, maps=MAPS, trace=TRACE, tnames=TABLE_NAMES,
            quiz=dict(order=ORDER, mcq=MCQ, pairs=PAIRS), src=S, groups=GROUPS, checked=CHECKED, ver=ver)
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
assert tpl.count('__DATA__') == 1
html = tpl.replace('__DATA__', js)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)
sw = open(os.path.join(here, 'sw.template.js'), encoding='utf-8').read().replace('__V__', ver)
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
man = {"name": "ERPコンサルタント学習ツール", "short_name": "ERP学習", "description": "SAP S/4HANA® 2025（オンプレミス）向けの非公式の学習ツール",
       "start_url": "./", "scope": "./", "display": "standalone", "background_color": "#f4f2ed", "theme_color": "#14263d", "lang": "ja",
       "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                 {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                 {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1))
print('built', ver, len(html), 'bytes;', len(CARDS), 'cards,', len(MCQ), 'mcq,', sum(len(p['s']) for p in PAIRS), 'pair items,', len(ORDER), 'order')
