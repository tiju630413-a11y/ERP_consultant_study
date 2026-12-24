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
from cards3 import CATS3, NEW3, PATCH3
from flows3 import IND, LAWV, TRACE3, TRACE_NAMES, TABLE_NAMES3, COURSE, ABBR
from quiz3 import ORDER3, MCQ3, PAIRS3
from cards4 import NEW4
from field import FG, FORMS, TG, TROUBLES, ASIS, ASIS_NOTE, JARGON, ENJP
from quiz4 import WHY
from cards5 import NEW5
from flows4 import LANES, LANE_NOTE
from codes import CODES, AREAS, CAT_AREA
from masters import MASTERS, CONFIG, CONFIG_NOTE
import re
CATS = CATS3[:7] + [('biz', '業務の用語')] + CATS3[7:]
CARDS = CARDS + NEW + NEW3 + NEW4 + NEW5
COURSE = COURSE + [dict(t='業務の用語と現場', goal='締め日・掛け・検収・棚卸・月次決算など、現場でよく聞く業務の用語を知る。「現場」で帳票とお困りごとも見る。', fig=['field', 'terms'],
  cards=[c['id'] for c in NEW4]), dict(t='業務の用語（2）と担当者の流れ', goal='承認・内示・引当・前受金・督促・発注点などの用語を知り、「流れ」の担当者の図で、だれが何をきっかけに動くかを見る。', fig=['flow', 'o2c', 'n'],
  cards=[c['id'] for c in NEW5])]
for c in CARDS:
    pt = PATCH3.get(c['id'])
    if pt:
        if pt.get('field_add'): c['field'] = c['field'] + pt['field_add']
        c['src'] = c['src'] + [x for x in pt.get('src_add', []) if x not in c['src']]
        c['ks'] = c['ks'] + pt.get('ks_add', [])
for c in CARDS:
    if c['id'] in MOVE: c['cat'] = MOVE[c['id']]
    if c['id'] in TABLES:
        c['tables'] = TABLES[c['id']]
        c['src'] = c['src'] + [x for x in TABLE_SRC.get(c['id'], []) if x not in c['src']]
FLOWS = dict(FLOWS); FLOWS['p2m'] = P2M
ORDER_NOTE = dict(ORDER_NOTE); ORDER_NOTE['p2m'] = P2M_ORDER
ORDER = ORDER + ORDER2 + ORDER3; MCQ = MCQ + MCQ2 + MCQ3; PAIRS = PAIRS + PAIRS2 + PAIRS3
TRACE = dict(TRACE); TRACE.update(TRACE3)
for k, n in TRACE_NAMES.items(): TRACE[k]['name'] = n
TABLE_NAMES = dict(TABLE_NAMES); TABLE_NAMES.update(TABLE_NAMES3)
TABLE_NAMES.update({'CDHDR': '変更伝票ヘッダ', 'CDPOS': '変更伝票明細'})
# ---- 略語・コード一覧 ----
MVTN = {'101': '購買発注などに対する入庫', '102': '101 の取消', '122': '仕入先への返品', '124': '入庫保留在庫からの仕入先への返品', '201': '原価センタへの出庫',
  '261': '製造指図への出庫', '262': '261 の取消', '301': 'プラント間の転送（1ステップ）', '311': '保管場所間の転送（1ステップ）', '541': '外注先在庫への移動',
  '543': '外注先在庫の構成品の消費', '551': '廃棄', '561': '在庫の初期登録', '601': '出荷の出庫', '602': '601 の取消', '651': '得意先からの返品（返品在庫へ）',
  '653': '得意先からの返品', '453': '返品在庫から自社の在庫へ', '701': '在庫差異'}
GL = {}
GMEAN = {'明細カテゴリ TAS': '第三者取引（直送）の受注の明細', '明細カテゴリ S': '第三者取引（直送）の購買の明細', '明細カテゴリ K': '受託品の購買の明細', '明細カテゴリ L': '外注の購買の明細',
  '特殊在庫 K': '仕入先の受託品の在庫', '特殊在庫 W': '得意先の委託在庫', '特殊調達 30': '外注で調達する（品目マスタの MRP 2）', '納入日程行カテゴリ CS': '第三者取引で購買依頼を作る',
  '請求関連 F': '仕入先の請求書の数量で請求する', 'ME21N': '購買発注の登録', 'ME51N': '購買依頼の登録', 'MD01': 'MRP の実行（従来の画面）', 'MD02': 'MRP の実行（従来の画面）',
  'MD03': 'MRP の実行（従来の画面）', 'MIGO': '在庫移動の転記（入庫・出庫など）', 'MIR7': '請求書の保留', 'ME01': '供給元一覧の更新（Manage Source Lists）', 'ME06': '供給元一覧の分析（Analyze Source List）'}
MVTC = {'101': 'gr', '102': 'grcan', '122': 'retv', '124': 'retv', '201': 'mvt', '261': 'gi261', '262': 'gi261', '301': 'mvt', '311': 'mvt', '453': 'ret', '541': 'subcon',
  '543': 'subcon', '551': 'mvt', '561': 'mvt', '601': 'pgi', '602': 'pgican', '651': 'ret', '653': 'ret', '701': 'mvt'}
def gadd(term, kind, mean, card, area=None, src=None, en='', steps=None):
    if term not in GL: GL[term] = [term, kind, GMEAN.get(term, mean), card, area, src or [], en, steps or []]
for a in ABBR: gadd(a[0], '略語', a[1] + '：' + a[2], a[3])
KINDPRE = [('明細カテゴリ ', '区分・カテゴリ'), ('納入日程行カテゴリ ', '区分・カテゴリ'), ('特殊調達 ', '区分・カテゴリ'), ('特殊在庫 ', '区分・カテゴリ'), ('計画戦略 ', '区分・カテゴリ'), ('請求関連 ', '区分・カテゴリ'), ('伝票タイプ ', '伝票タイプ')]
for c in CARDS:
    for s in c.get('codes', []):
        if c['id'] == 'it_tables': continue
        m = re.match(r'^(?:移動タイプ |取消 )?([0-9]{3}(?:[・,][0-9]{3})*)(?:（.*）)?$', s)
        if m:
            for x in re.split('[・,]', m.group(1)): gadd(x, '移動タイプ', MVTN.get(x, c['name']), MVTC.get(x, c['id']))
            continue
        m = re.match(r'^(BSX|WRX|GBB|PRD) (.+)$', s)
        if m: gadd(m.group(1), '取引キー', m.group(2), c['id']); continue
        m = re.match(r'^(000000|FLCU00|FLCU01|FLVN00|FLVN01|UKM000) (.+)$', s) or re.match(r'^(UKM000)（(.+)）$', s)
        if m: gadd(m.group(1), 'BP ロール', m.group(2), c['id']); continue
        m = re.match(r'^(.+)（アプリ）$', s)
        if m: gadd(m.group(1), 'アプリ', c['name'], c['id']); continue
        pre = next((k for k in KINDPRE if s.startswith(k[0])), None)
        if pre:
            m = re.match(r'^(.+?)(?:（(.+)）)?$', s); t = m.group(1)[len(pre[0]):] if pre[1] == '伝票タイプ' else m.group(1)
            gadd(t, pre[1], m.group(2) or c['name'], c['id']); continue
        m = re.match(r'^(K[BEAR])（(.+)）$', s)
        if m: gadd(m.group(1), '伝票タイプ', '委託在庫の' + m.group(2), c['id']); continue
        m = re.match(r'^([SV])＝(.+)$', s)
        if m: gadd(m.group(1) + '（価格管理）', '区分・カテゴリ', m.group(2), c['id']); continue
        if s == 'Configure Automatic Postings': gadd(s, '設定', '自動転記の設定（' + c['name'] + '）', c['id']); continue
        if s in ('COMMIT WORK', 'ROLLBACK WORK'): gadd(s, 'ABAP の命令', c['name'], c['id']); continue
        m = re.match(r'^([A-Z0-9_]+(?:・[A-Z0-9_]+)*)(?:（(.+)）)?$', s)
        if m:
            terms = m.group(1).split('・')
            if all(t in TABLE_NAMES for t in terms): continue
            for t in terms: gadd(t, 'トランザクション', m.group(2) or c['name'], c['id'])
            continue
        if s in ('定期請求', 'マイルストーン請求'): continue
        print('UNPARSED CODE', c['id'], s)
gadd('特殊在庫 O', '区分・カテゴリ', '外注先在庫（外注先に渡した構成品）', 'subcon')
for t, m, cd in [('PURCHASE_ORDER', '購買発注の出力タイプ（新しい出力管理）', 'po'), ('GOODS_RECEIPT_PO_SLIP', '入庫票の出力タイプ（新しい出力管理）', 'matdoc'),
  ('BA00', '受注確認の出力タイプ（従来の方式）', 'so'), ('LD00', '出荷伝票の出力タイプ（従来の方式）', 'dlv'), ('EK00', 'ピッキングリストの出力タイプ（従来の方式）', 'pick'),
  ('WE01', '入庫票の出力タイプ（従来の方式・版1）', 'matdoc'), ('WE02', '入庫票の出力タイプ（従来の方式・版2）', 'matdoc'), ('WE03', '入庫票の出力タイプ（従来の方式・まとめて）', 'matdoc'),
  ('WA01', '出庫票の出力タイプ（従来の方式・版1）', 'matdoc'), ('WA02', '出庫票の出力タイプ（従来の方式・版2）', 'matdoc'), ('WA03', '出庫票の出力タイプ（従来の方式・まとめて）', 'matdoc')]:
    gadd(t, '出力タイプ', m, cd)
for t, m, cd in [('F110', '自動支払', 'pay'), ('F.17', '得意先の残高確認（従来の画面）', 'openitem'), ('CO04N', '製造指図の印刷', 'prodord'), ('MMPV', '在庫管理の期間を進める', 'getsuji'),
  ('OB52', '会計の転記期間の開け閉め', 'getsuji'), ('MB5S', 'GR/IR の残高の一覧', 'grir'), ('MRBR', '支払ブロックの解除', 'block'), ('VKM1', '与信でブロックされた販売伝票', 'credit'),
  ('VF04', '請求の対象の一覧', 'bill'), ('SU53', '権限チェックの結果を見る', 'it_acl'), ('AFAB', '減価償却の転記（従来の画面）', 'genka')]:
    gadd(t, 'トランザクション', m, cd)
TCARD = {'EBAN': 'pr', 'EKKO': 'po', 'EKPO': 'po', 'EKBE': 'po', 'MATDOC': 'matdoc', 'ACDOCA': 'it_acdoca', 'BKPF': 'acdoc', 'BSEG': 'acdoc', 'RBKP': 'iv', 'RSEG': 'iv',
  'VBAK': 'so', 'VBAP': 'so', 'PRCD_ELEMENTS': 'cond', 'LIKP': 'dlv', 'LIPS': 'dlv', 'VBRK': 'bill', 'VBRP': 'bill', 'VBFA': 'docflow', 'AFKO': 'prodord', 'AFPO': 'prodord',
  'RESB': 'prodord', 'AFRU': 'confirm', 'CDHDR': 'law_itgc', 'CDPOS': 'law_itgc', 'BUT000': 'bp', 'KNA1': 'bp', 'LFA1': 'bp'}
for t, m in [('103', '入庫保留在庫への入庫（購買発注）'), ('105', '入庫保留在庫からの引渡（101 と同じ効果）')]:
    gadd(t, '移動タイプ', m, 'gr', '在庫', ['x_mvt46', 'x_mvtkba'])
for t, m, src in [('SA', '総勘定元帳の伝票', ['x_docfi2']), ('AB', '一般の伝票', ['x_docfi']), ('KR', '仕入先の請求書', ['x_docfi2']), ('KZ', '仕入先への支払', ['x_docfi2']),
  ('KG', '仕入先のクレジットメモ', ['x_docfi2']), ('DR', '得意先の請求書', ['x_docfi']), ('DZ', '得意先の入金', ['x_docfi']), ('DG', '得意先のクレジットメモ', ['x_docfi']),
  ('RE', '請求書照合でできる伝票（総額）', ['x_docrv', 'x_ivnum']), ('RN', '請求書照合でできる伝票（純額）', ['x_ivnum']), ('RV', '請求伝票から会計への転送', ['x_docrv']),
  ('WA', '出庫・振替・その他の入庫', ['x_docwawe']), ('WE', '購買発注・製造指図に対する入庫', ['x_docwawe'])]:
    gadd(t + '（会計）', '伝票タイプ', '会計伝票の伝票タイプ：' + m, 'acdoc', '会計', src)
for t, n in TABLE_NAMES.items(): gadd(t, 'テーブル', n, TCARD.get(t, 'it_tables'))
for c in CARDS:
    for t in c.get('tables', []): gadd(t[0], 'テーブル', t[1], TCARD.get(t[0], c['id']))
CC = {c['id']: c for c in CARDS}
APPN = {r[2] for r in CODES if r[1] == 'アプリ' and r[2]}
for t in [t for t, g in GL.items() if g[1] == 'アプリ' and t in APPN]: del GL[t]
for r in CODES:
    GL[r[0]] = [r[0], r[1], r[3], r[4], r[5], r[7], r[2], r[6]]
for g in GL.values():
    if not g[4]: g[4] = '在庫' if g[1] == '移動タイプ' else CAT_AREA.get(CC[g[3]]['cat'], 'その他') if g[3] in CC else 'その他'
GLOSS = sorted(GL.values(), key=lambda g: (['略語', 'トランザクション', 'アプリ', '移動タイプ', 'テーブル', '取引キー', 'BP ロール', '伝票タイプ', '出力タイプ', '区分・カテゴリ', '設定', 'ABAP の命令'].index(g[1]), g[0]))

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
        if k[0] not in ('k1', 'k2', 'k3', 'k4', 'k5'): err.append(('ks', c['id']))
    if c['cat'] == 'law' and not c.get('fresh'): err.append(('fresh', c['id']))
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
for ind in IND:
    for sc in ind['scenes']:
        for x in [sc['card']] + sc['cards']:
            if x not in ids: err.append(('ind', x))
        err += [('indsrc', x) for x in sc['src'] if x not in S]
        if len(sc['own']) != 2 or len(sc['cost']) != 2: err.append(('indk', sc['title']))
        for st in sc['steps']:
            if len(st) != 4: err.append(('indstep', sc['title']))
for lw in LAWV:
    if lw['card'] not in ids: err.append(('lawv', lw['card']))
    err += [('lawsrc', x) for x in lw['src'] if x not in S]
cc = [x for d in COURSE for x in d['cards']]
err += [('course', x) for x in cc if x not in ids]
if len(cc) != len(set(cc)): err.append(('course dup', [x for x in cc if cc.count(x) > 1]))
miss = [c['id'] for c in CARDS if c['id'] not in cc]
if miss: err.append(('course miss', miss))
err += [('gloss', g[0]) for g in GLOSS if g[3] not in ids]
for on in ORDER_NOTE.values():
    err += [('on', x) for x in on['src'] if x not in S]
KS = ('k1', 'k2', 'k3', 'k4', 'k5')
for f in FORMS:
    if f['card'] not in ids: err.append(('form card', f['id']))
    err += [('fsrc', f['id'], x) for x in f['src'] if x not in S]
    if f['g'] not in FG or f['law'][1] not in KS or f['sap'][1] not in KS: err.append(('form', f['id']))
    sm = f['sample']
    if any(len(r) != len(sm['cols']) for r in sm['rows']): err.append(('sample', f['id']))
for t in TROUBLES:
    if t['g'] not in TG or t['k'] not in KS or not (t['cause'] and t['check'] and t['fix']): err.append(('trouble', t['id']))
    err += [('tcard', t['id'], x) for x in t['cards'] if x not in ids]
    err += [('tsrc', t['id'], x) for x in t['src'] if x not in S]
for a in ASIS:
    err += [('acard', x) for x in a['cards'] if x not in ids] + [('asrc', x) for x in a['src'] if x not in S]
    if a['k'] not in KS: err.append(('ak', a['t']))
for n in ASIS_NOTE:
    err += [('ansrc', x) for x in n[3] if x not in S]
err += [('jargon', j[0]) for j in JARGON if j[3] not in ids]
err += [('enjp', e[0]) for e in ENJP if e[2] not in ids or e[3] not in S]
for w in WHY:
    if w['card'] not in ids or len(set(w['a'])) != 4: err.append(('why', w['id']))
    err += [('wsrc', w['id'], x) for x in w['src'] if x not in S]
KSET = {'k1', 'k2', 'k3', 'k4', 'k5'}
for g in GLOSS:
    if g[4] not in AREAS: err.append(('garea', g[0], g[4]))
    err += [('gsrc', g[0], x) for x in g[5] if x not in S]
    for st in g[7]:
        f, c = st.split(':')
        if f not in FLOWS or c not in [x['card'] for x in FLOWS[f]['steps']]: err.append(('gstep', g[0], st))
if len({r[0] for r in CODES}) != len(CODES): err.append(('dup codes',))
err += [('codek', r[0]) for r in CODES if r[8] not in KSET or r[1] not in ('トランザクション', 'アプリ')]
FMI = {f['id'] for f in FORMS}
for fk, L in LANES.items():
    lk = [l[0] for l in L['lanes']]
    steps = [x['card'] for x in FLOWS[fk]['steps']]
    if set(steps) != set(L['fx']): err.append(('lane steps', fk))
    for ck, x in L['fx'].items():
        if x['lane'] not in lk or x['lane'] == 'x' or x['k'] not in KSET: err.append(('lane', fk, ck))
        err += [('lform', ck, f) for f in x['forms'] + [e[2] for e in x['ext'] if e[2]] + ([x['inner']] if x['inner'] else []) if f not in FMI]
        err += [('lsrc', ck, s_) for s_ in x['src'] if s_ not in S]
        if not (x['trig'] and x['aim'] and x['focus'] and x['imp']): err.append(('lane empty', ck))
GT = {g[0] for g in GLOSS}
for m in MASTERS:
    if m['card'] not in ids: err.append(('mcard', m['id']))
    err += [('mcode', m['id'], c) for c in m['codes'] if c not in GT]
    for sg in m['segs']:
        err += [('msrc', m['id'], x) for x in sg[3] if x not in S]
        err += [('mk', m['id'], f[0]) for f in sg[2] if f[2] not in KSET]
for c in CONFIG:
    err += [('ccard', c[0], x) for x in c[6] if x not in ids] + [('csrc', c[0], x) for x in c[8] if x not in S]
    if c[7] not in KSET: err.append(('ck', c[0]))
if len({c[0] for c in CONFIG}) != len(CONFIG): err.append(('dup config',))
fids = [x['id'] for x in FORMS + TROUBLES] + [w['id'] for w in WHY]
if len(fids) != len(set(fids)) or set(fids) & (ids | set(qids)): err.append(('field ids',))
if err:
    print('ERRORS', err); sys.exit(1)
EJ = sorted([[c['en'], c['name'], c['jp'], c['id']] for c in CARDS] + [[e[0], e[1], 'L', e[2]] for e in ENJP], key=lambda r: r[0].lower())

now = datetime.datetime.now(datetime.timezone.utc)
ver = 'erp-' + now.strftime('%Y%m%d%H%M')
data = dict(cats=CATS, cards=CARDS, flows=FLOWS, returns=RETURNS, orderNote=ORDER_NOTE, org=ORG, maps=MAPS, trace=TRACE, tnames=TABLE_NAMES,
            ind=IND, lawv=LAWV, course=COURSE, gloss=GLOSS, quiz=dict(order=ORDER, mcq=MCQ, pairs=PAIRS, why=WHY),
            field=dict(fg=FG, forms=FORMS, tg=TG, troubles=TROUBLES, asis=ASIS, asisNote=ASIS_NOTE, jargon=JARGON), enjp=EJ,
            lanes=LANES, laneNote=LANE_NOTE, masters=MASTERS, config=CONFIG, configNote=CONFIG_NOTE, areas=AREAS, src=S, groups=GROUPS, checked=CHECKED, ver=ver)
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
print('built', ver, len(html), 'bytes;', len(CARDS), 'cards,', len(MCQ), 'mcq,', sum(len(p['s']) for p in PAIRS), 'pair items,', len(ORDER), 'order,', len(GLOSS), 'gloss,', len(CODES), 'codes,', len(MASTERS), 'masters,', len(CONFIG), 'config,', len(FORMS), 'forms,', len(TROUBLES), 'troubles,', len(EJ), 'enjp')
