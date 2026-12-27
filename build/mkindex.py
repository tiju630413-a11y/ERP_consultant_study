# 開発オブジェクトの索引を作る（SAP Cloudification Repository から）
# 入力：SAP/abap-atc-cr-cv-s4hc（Apache License 2.0）
#   src/objectReleaseInfo_PCE2025_0/1/2.json（S/4HANA 2025 FPS00/01/02、Private Edition とオンプレミス）
#   src/objectClassifications_SAP.json（Classic API。版によらない）
import json, sys, subprocess, collections
R = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/sap/abap-atc-cr-cv-s4hc'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/erp/stage31/devidx.json'
T = ['CDS_STOB', 'BADI_DEF', 'BDEF', 'FUNC', 'CLAS', 'INTF', 'TABL', 'SUSO', 'IWSV']
ST = {'released': 'r', 'deprecated': 'd', 'notToBeReleased': 'n', 'notToBeReleasedStable': 's', 'classicAPI': 'b', 'noAPI': 'x', 'internalAPI': 'i'}
LAB = {'remote-enabled': 1, 'transactional-consistent': 2}
ld = lambda f, k: json.load(open(f'{R}/src/{f}'))[k]
rel = [ld(f'objectReleaseInfo_PCE2025_{i}.json', 'objectReleaseInfo') for i in range(3)]
cls = ld('objectClassifications_SAP.json', 'objectClassifications')
key = lambda x: (x['objectType'], x['objectKey'])
old = [{key(x): x['state'] for x in r} for r in rel[:2]]
recs = collections.OrderedDict()
def get(x):
    k = key(x)
    if k not in recs:
        recs[k] = dict(n=x['objectKey'], t=x['objectType'], c=x.get('applicationComponent', ''), s=[], su=[], cn='', lb=0, f=None, g=x.get('tadirObjName', ''))
    return recs[k]
for x in rel[2]:
    if x['objectType'] not in T: continue
    e = get(x); e['s'].append(ST[x['state']])
    for s_ in x.get('successors', []): e['su'].append((s_['objectType'], s_['objectKey']))
    e['cn'] = x.get('successorConceptName', '') or ''
    st = x['state']; f = 2
    if old[1].get(key(x)) == st: f = 1
    if old[0].get(key(x)) == st and f == 1: f = 0
    e['f'] = f
for x in cls:
    if x['objectType'] not in T: continue
    e = get(x)
    if not e['c']: e['c'] = x.get('applicationComponent', '')
    e['s'].append(ST[x['state']])
    for s_ in x.get('successors', []):
        if (s_['objectType'], s_['objectKey']) not in e['su']: e['su'].append((s_['objectType'], s_['objectKey']))
    for l in x.get('labels', []): e['lb'] |= LAB[l]
# 並び：型の順、名前の順
L = sorted(recs.values(), key=lambda e: (T.index(e['t']), e['n']))
pos = {(e['t'], e['n']): i for i, e in enumerate(L)}
comps = sorted({e['c'] for e in L}); ci = {c: i for i, c in enumerate(comps)}
rows = []
miss = 0
for e in L:
    su = []
    for t_, n_ in e['su']:
        if (t_, n_) in pos: su.append(pos[(t_, n_)])
        else: su.append([n_, t_]); miss += 1
    r = [e['n'], T.index(e['t']), ci[e['c']], ''.join(e['s'])]
    tail = [su, e['cn'], e['lb'], -1 if e['f'] is None else e['f'], e['g'] if e['t'] == 'FUNC' else '']
    while tail and tail[-1] in ([], '', 0, -1): tail.pop()
    rows.append(r + tail)
head = subprocess.run(['git', '-C', R, 'log', '-1', '--format=%H %cs'], capture_output=True, text=True).stdout.split()
out = dict(v=1, repo='https://github.com/SAP/abap-atc-cr-cv-s4hc', commit=head[0], date=head[1], files=['objectReleaseInfo_PCE2025_0.json', 'objectReleaseInfo_PCE2025_1.json', 'objectReleaseInfo_PCE2025_2.json', 'objectClassifications_SAP.json'],
           note='Derived from SAP/abap-atc-cr-cv-s4hc (Apache License 2.0). Selected fields of selected object types were merged and converted to this compact format by the unofficial ERP consultant study tool.', license='Apache-2.0', copyright='SAP SE or an SAP affiliate company and abap-atc-cr-cv-s4hc contributors', t=T, c=comps, o=rows)
s = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
open(OUT, 'w').write(s)
print(len(rows), 'rows', len(comps), 'comps', len(s), 'bytes', 'missing successors', miss)
print(collections.Counter(T[r[1]] for r in rows))
print(collections.Counter(r[3] for r in rows))
