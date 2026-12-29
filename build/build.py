#!/usr/bin/env python3
# ERPコンサルタント学習ツール for SAP S/4HANA®：データを検査して index.html・sw.js・manifest を作る
import json, sys, os, datetime, shutil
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
from new42 import S42, CATS42, NEW42, FN42, CODES42, ABBR42, TG42, TROUBLES42, MCQ42, COURSE42, SKADD42, LALIAS42, NT42, NTSRC42, NREF42, NGROUPS42
AREAS = AREAS[:AREAS.index('技術')] + ['人事'] + AREAS[AREAS.index('技術'):]; CAT_AREA = dict(CAT_AREA); CAT_AREA['hcm'] = '人事'
from masters import MASTERS, CONFIG, CONFIG_NOTE
from codes import JANAME, JASRC
from sources6 import S6, GROUPS6
from cards6 import CATS6, NEW6
from start import OPS, BOOK, PROJ, CAREER
from quiz5 import CASES, ORDER5, MCQ5, PAIRS5, WHY5
from sources7 import S7
from cards7 import CATS7, NEW7, ABBR7
from start7 import TECH, AREA
from quiz7 import ORDER7, MCQ7, PAIRS7, WHY7, CASES7
from sources8 import S8
from cards8 import CATS8, NEW8, ABBR8
from start8 import SAPB, ECC, ITB, COVER, COOPS
from quiz8 import ORDER8, MCQ8, PAIRS8, WHY8, CASES8
from sources9 import S9
from whys9 import WG, WHYS, TG9, TROUBLES9, TR_UPD, CODES9
from quiz9 import WHY9, MCQ9, CASES9
from sources10 import S10
from cards10 import NEW10, ABBR10
from whys10 import WHYS10, TG10, TROUBLES10, CODES10
from close10 import CLOSE
from quiz10 import ORDER10, MCQ10, PAIRS10, WHY10, CASES10
from sources11 import S11
from sources12 import S12
from sources13 import S13
from cards12 import CATS12, NEW12, ABBR12
from guide12 import HG, HEAR, HEAR_NOTE, GG, WHO, GUIDE, ROLES
from quiz12 import MCQ12, WHY12, CASES12, CODES12
from sources14 import S14
from cards13 import NEW13, COURSE13
from cross13 import XG, MODN, XNOTE, XISSUES, RACI, RACI_COLS, RACI_NOTE, RACI_SEC, RACI_SRC
from quiz13 import MCQ13, WHY13, CASES13, CODES13
from sources15 import S15
from cards14 import NEW14, COURSE14
from cross14 import XG14, RON, RO_KEYS, RO13, XISSUES14, RACI14, RACI14_SRC
from hear14 import HG14, HEAR14, HEAR14_ADD, HEAR14_SRC
from quiz14 import MCQ14, WHY14, CASES14, CODES14
from sources16 import S16
from cards15 import CATS15, NEW15, COURSE15
from ed16 import ED16, EDT16, EDN, EDNOTE
from cross15 import XG15, XISSUES15, RACI15, RACI15_SRC
from train16 import TRAIN, TRAIN_NOTE
from quiz15 import MCQ15, WHY15, CASES15
from sources17 import S17
from cards17 import NEW17, COURSE17
from ed17 import ED17, Y27
from cross16 import XG16, XISSUES16, RACI16, RACI16_SRC
from hear17 import HG17, HEAR17
from train17 import apply as train_apply, STORYNOTE
from quiz17 import MCQ17, WHY17, CASES17
from sources18 import S18
from cards18 import NEW18, UPD18, COURSE18
from quiz18 import MCQ18, WHY18, CASES18
from skill18 import DROLES, SKNOTE, SKILLS, LKIND, LEARN, LNOTE, LPATH, CHG, CHGNOTE, CHGCHK
from sources19 import S19
from notes19 import NTNOTE, NT, NTSRC, NREF, NGROUPS, UPD19
from notes20 import NT2, NTSRC2, NREF2, TGROUPS
from sources21 import S21
from cards21 import NEW21, COURSE21
from biz21 import CO, CONOTE, WAY, CMP
from quiz21 import MCQ21, WHY21, CASES21
from sources22 import S22
from sources23 import S23
from sources24 import S24
from cards22 import NEW22, COURSE22
from cards23 import NEW23, COURSE23, CATS23, EXT, EXTBASE, EXTNOTE
from fn22 import FN22
from fn22a import FN22A
from fn22b import FN22B
from fn22c import FN22C
from fn22d import FN22D
from fn22e import FN22E
from fn23 import FN23
from fnx_a import FNXA
from fnx_b import FNXB
from fnx_c import FNXC
from fnx_d import FNXD
from fn24 import FN24, FNXE
from quiz22 import MCQ22, WHY22, MCQ22F
from quiz23 import MCQ23
from quiz24 import MCQ24
from sources25 import S25
from std25 import SCOPE, SCOPENOTE, APIS, APINOTE, MIGO, MIGNOTE, AUTH, AUTHNOTE, SOD, SODTERM, SODNOTE, STDSRC
from cards25 import CATS25, NEW25, COURSE25
from fn25 import FN25, FNXF
from quiz25 import MCQ25
from sources26 import S26
from biz26 import BIZ
from biz29 import BIZ29
BIZ = BIZ + BIZ29
from sources29 import S29
from cards29 import NEW29, COURSE29
from quiz29 import MCQ29
from cards26 import NEW26, COURSE26
from quiz26 import MCQ26
from sources27 import S27
from sources28 import S28
from std28 import SIMPL, SIMPLNOTE, CDSV, CDSNOTE, BADIS, BADINOTE, BADIKIND, JOBS, JOBNOTE, STDSRC28
from quiz28 import MCQ28
from calc27 import CALC
from calc30 import CALC30
CALC = CALC + CALC30
from docs27 import DOCS, DOCNOTE
from docs30 import DOCS30, DOCORDER
DOCS = sorted(DOCS + DOCS30, key=lambda x_: DOCORDER.index(x_['id']))
from sources30 import S30
from sources31 import S31, DEVSRC, DEVREF
from sources32 import S32
from dev32 import DEVNOTE, DEVT, DEVC, DEVR, DEVB, DEVF, DEVL, DEVD
from sources33 import S33
from sources34 import S34
from dev34 import DEVNOTE34, DEVAPICARE, DEVAPI, DEVAUTH, AUTHNOTE34, AUTH34ADD, AUTH34NEW, TROUBLES34, MCQ34
_ag34 = {g_['g']: g_ for g_ in AUTH}
assert set(AUTH34ADD) <= set(_ag34) and not set(g_['g'] for g_ in AUTH34NEW) & set(_ag34)
for k_, v_ in AUTH34ADD.items():
    for x_ in v_:
        _L34 = _ag34[k_]['items']; _pf = '_'.join(x_['obj'].split('_')[:2]) + '_'
        _ii = [i_ for i_, y_ in enumerate(_L34) if y_['obj'].startswith(_pf)]
        _L34.insert(_ii[-1] + 1 if _ii else len(_L34), x_)
AUTH.extend(AUTH34NEW)
AUTHNOTE = AUTHNOTE34
from sources35 import S35
from dev35 import DEVNOTE35, CDSIN35, APIENT35, MAP35, FLOWS35, STEP35, CARE35, CARESRC35, CAREDROP35, TROUBLES35, MCQ35, APPNAME35, APPJP35
from sources36 import S36
from dev36 import STEPNOTE36, STEP36, MAP36, MAPNX36, FLOWS36, CODES36, NEW36, TROUBLES36, MCQ36, COURSE36
for m_ in MAP35:
    m_['nx'] = m_['nx'] + [x_ for x_ in MAPNX36.get(m_['id'], []) if x_ not in m_['nx']]
MAP35 = MAP35 + MAP36; FLOWS35 = FLOWS35 + FLOWS36; STEP35 = STEP35 + STEP36; DEVNOTE35['step'] = STEPNOTE36
from sources37 import S37, DROP37
from sources38 import S38, DROP38
from scope39 import S39, SX39, SCOPEADD39
from bp38 import BP38, BPIDX38, BPIDXNOTE38, SCOPEED38, TRBP38, MCQ38
for g_ in SCOPE:
    for x_ in g_['items']: x_['ed'] = SCOPEED38.get(x_['id'], 'both')
    g_['items'] += SCOPEADD39.get(g_['g'], [])
    for x_ in g_['items']:
        if x_['id'] in SX39['ts'] and 'h39_' + x_['id'].lower() not in x_['src']: x_['src'] = x_['src'] + ['h39_' + x_['id'].lower()]
from dev37 import MAP37, MAPNX37, FLOWS37
for m_ in MAP35:
    m_['nx'] = m_['nx'] + [x_ for x_ in MAPNX37.get(m_['id'], []) if x_ not in m_['nx']]
MAP35 = MAP35 + MAP37; FLOWS35 = FLOWS35 + FLOWS37
_cdsn = {x_['n'] for g_ in DEVC for x_ in g_['items']}
assert set(CDSIN35) <= _cdsn and set(CARE35) <= _cdsn and set(APIENT35) <= {x_['n'] for g_ in DEVAPI for x_ in g_['items']}
for g_ in DEVC:
    for x_ in g_['items']:
        if x_['n'] in CDSIN35: x_['in'] = CDSIN35[x_['n']]
        if x_['n'] in CARE35: _c0 = len(x_.get('care', [])); x_['care'] = [r_ for r_ in x_.get('care', []) if not r_[0].startswith(CAREDROP35.get(x_['n'], '@@none@@'))] + CARE35[x_['n']]; assert _c0 - len(x_['care']) + len(CARE35[x_['n']]) == (1 if x_['n'] in CAREDROP35 else 0); x_['src'] = x_.get('src', []) + [c_ for c_ in CARESRC35[x_['n']] if c_ not in x_.get('src', [])]
for g_ in DEVAPI:
    for x_ in g_['items']:
        if x_['n'] in APIENT35: x_['ent'] = APIENT35[x_['n']]
from dev33 import DEVNOTE33, DEVHOW, DEVI, DEVA, TG33, TROUBLES33, MCQ33, NT33, NTSRC33, NREF33, TGROUPS33
from eng27 import ENG, WORDS, ENGNOTE
MCQ27 = [dict(id='m27_' + x_['id'], q=x_['mcq']['q'], a=x_['mcq']['a'], exp=x_['mcq']['exp'], card=x_['cards'][0], src=x_['src']) for x_ in CALC]
assert not set(NT2) & set(NT) and not set(NREF2) & set(NREF)
NT.update(NT2); NTSRC.update(NTSRC2); NREF.update(NREF2)
assert not set(NT33) & set(NT); NT.update(NT33); NTSRC.update(NTSRC33); NREF.update(NREF33); TGROUPS = TGROUPS + TGROUPS33
assert not set(NT42) & set(NT), set(NT42) & set(NT); NT.update(NT42); NTSRC.update(NTSRC42); NGROUPS = NGROUPS + NGROUPS42
for k_, v_ in NREF42.items(): NREF[k_] = list(dict.fromkeys(NREF.get(k_, []) + v_))
from cards11 import CATS11, NEW11, ABBR11
from whys11 import WG11, WHYS11, TG11, TROUBLES11, CODES11
from quiz11 import ORDER11, MCQ11, PAIRS11, WHY11, CASES11
S.update(S6); S.update(S7); S.update(S8); S.update(S9); S.update(S10); S.update(S11); S.update(S12); S.update(S13); S.update(S14); S.update(S15); S.update(S16); S.update(S17); S.update(S18); S.update(S19); S.update(S21); S.update(S22); S.update(S23); S.update(S24); S.update(S25); S.update(S26); S.update(S27); S.update(S28); S.update(S29); S.update(S30); S.update(S31); S.update(S32); S.update(S33); S.update(S34); S.update(S35); S.update(S36); S.update(S37); S.update(S38); S.update(S39)
for k_ in DROP37 + DROP38: S.pop(k_, None)
from gl41 import S41, CFG41, REKIND41, CAT41, SOBKZ41, SOBKZ_SRC, SCNOTE, STK41, STKNOTE, MVT41, MVTEN41, MVTX41, MVTG, ABAP41, ABAPG, GKNOTE41, ABAPURL, UPD41, NEW41, ABBR41
assert not set(S41) & set(S), set(S41) & set(S); S.update(S41)
assert not set(S42) & set(S), set(S42) & set(S); S.update(S42)
TRAIN = train_apply()
for _k in ED17: assert _k not in ED16, _k
ED16 = {**ED16, **ED17}
# 第14段：職種と、ヒアリングの追加
for _x in XISSUES: _x['ro'] = RO13[_x['id']]
XISSUES = XISSUES + XISSUES14 + XISSUES15 + XISSUES16; XG = XG + XG14 + XG15 + XG16
RACI = RACI + RACI14 + RACI15 + RACI16; RACI_SRC = RACI_SRC + RACI14_SRC + RACI15_SRC + RACI16_SRC
for _h in HEAR: _h['qs'] = _h['qs'] + HEAR14_ADD.get(_h['id'], []); _h['src'] = _h['src'] + [x for x in HEAR14_SRC.get(_h['id'], []) if x not in _h['src']]
HEAR = HEAR + HEAR14 + HEAR17; HG = HG + HG14 + HG17
TG = TG + TG9 + TG10 + TG11 + TG33 + TG42
WG = WG + WG11
WHYS = WHYS + WHYS10 + WHYS11
for _t in TROUBLES: _t.update(TR_UPD.get(_t['id'], {}))
TROUBLES = TROUBLES + TROUBLES9 + TROUBLES10 + TROUBLES11 + TROUBLES33 + TROUBLES34 + TROUBLES35 + TROUBLES36 + TROUBLES42
CODES = CODES + CODES9 + CODES10 + CODES11 + CODES12 + CODES13 + CODES14 + CODES36 + CODES42
_cn35 = {r_[0]: r_ for r_ in CODES}
assert set(APPNAME35) <= set(_cn35) and set(APPJP35) <= set(_cn35)
for k_, v_ in APPNAME35.items(): _cn35[k_][2] = v_
for k_, v_ in APPJP35.items(): _cn35[k_][3] = v_
GROUPS = GROUPS + GROUPS6
import re
CATS = [CATS8[0], CATS6[0]] + CATS3[:7] + [('biz', '業務の用語')] + CATS11 + [CATS12[1]] + CATS3[7:] + [CATS6[1]] + CATS7 + [CATS12[0]] + CATS15 + CATS23 + CATS25
_i42 = [k_ for k_, _ in CATS].index('fin2'); CATS = CATS[:_i42 + 1] + CATS42 + CATS[_i42 + 1:]
CARDS = CARDS + NEW + NEW3 + NEW4 + NEW5 + NEW6 + NEW7 + NEW8 + NEW10 + NEW11 + NEW12 + NEW13 + NEW14 + NEW15 + NEW17 + NEW18 + NEW21 + NEW22 + NEW23 + NEW25 + NEW26 + NEW29 + NEW36 + NEW41 + NEW42
FN = dict(FN22)
for _F in (FN22A, FN22B, FN22C, FN22D, FN22E, FN23, FN24, FN25):
    assert not set(_F) & set(FN), set(_F) & set(FN)
    FN.update(_F)
assert not set(FN42) & set(FN), set(FN42) & set(FN); FN.update(FN42)
FNX = {}
for _F in (FNXA, FNXB, FNXC, FNXD, FNXE, FNXF):
    assert not set(_F) & set(FNX), set(_F) & set(FNX)
    FNX.update(_F)
for _k, (_h, _t) in FNX.items():
    if _k in FN: FN[_k]['hear'] = list(_h); FN[_k]['test'] = list(_t)
for _c in CARDS:
    if _c['id'] in FN: _c['fn'] = FN[_c['id']]
# 第17段：今あるカードの見直し
for _c in CARDS:
    _u = UPD18.get(_c['id'])
    if not _u: continue
    _c['df'] = _c['df'] + _u['df']
    _c['src'] = _c['src'] + [x for x in _u['src'] if x not in _c['src']]
    _k3 = [k for k in _c['ks'] if k[0] == 'k3']
    _c['ks'] = [k for k in _c['ks'] if k[0] != 'k3'] + _u['ks'] + _k3
assert set(UPD18) <= {c['id'] for c in CARDS}, set(UPD18) - {c['id'] for c in CARDS}
# 第18段：SAP for Me で確かめたこと
for _c in CARDS:
    _u = UPD19.get(_c['id'])
    if not _u: continue
    _k3 = [k for k in _c['ks'] if k[0] == 'k3']
    _c['ks'] = [k for k in _c['ks'] if k[0] != 'k3'] + _u + _k3
assert set(UPD19) <= {c['id'] for c in CARDS}, set(UPD19) - {c['id'] for c in CARDS}
CASES = CASES + CASES7 + CASES8 + CASES9 + CASES10 + CASES11 + CASES12 + CASES13 + CASES14 + CASES15 + CASES17 + CASES18 + CASES21
COURSE = COURSE + [dict(t='業務の用語と現場', goal='締め日・掛け・検収・棚卸・月次決算など、現場でよく聞く業務の用語を知る。「現場」で帳票とお困りごとも見る。', fig=['field', 'terms'],
  cards=[c['id'] for c in NEW4]), dict(t='業務の用語（2）と担当者の流れ', goal='承認・内示・引当・前受金・督促・発注点などの用語を知り、「流れ」の担当者の図で、だれが何をきっかけに動くかを見る。', fig=['flow', 'o2c', 'n'],
  cards=[c['id'] for c in NEW5])]
C0 = COURSE
C0[4]['cards'] = [x for x in C0[4]['cards'] if x not in ('dc', 'it_fs')]
C0[9]['cards'] = [x for x in C0[9]['cards'] if x != 'it_tcode']
COURSE = [C0[0],
  dict(t='SAP とは：会社・ERP・S/4HANA', goal='SAP（会社）・ERP（製品の種類）・SAP S/4HANA と SAP ECC（製品の名前）を分けて知る。「はじめの一歩」の SAP とはのページで、ERP の図と年表を見る。', fig=['start', 'sap'],
    cards=['sapco', 's4', 'ecc', 'edition', 'release', 'btp']),
  dict(t='SAP の画面と基本操作', goal='SAP Fiori と SAP GUI の画面の見方と、F1・F4・コマンド欄・メッセージ・バリアントなど、毎日使う操作を知る。「はじめの一歩」の SAP の操作のページで、画面の見本を見る。', fig=['start', 'ops'],
    cards=['doc', 'post', 'flp', 'gui', 'cmd', 'it_tcode', 'f1', 'f4', 'variant', 'msg', 'lr', 'upar']),
  dict(t='簿記の超入門', goal='資産・負債・純資産・収益・費用の5つのグループと、借方・貸方の決まりを知る。「はじめの一歩」の簿記のページで、架空のお店の仕訳を T 字の図で追う。', fig=['start', 'book'],
    cards=['bk5', 'dc', 'it_fs', 'tb', 'pkey'])] + C0[1:] + [
  dict(t='決算の流れ（月次・年次）', goal='月次決算と年次決算で、だれが・何を・どの順番でするかを知る。「図解」の決算のページで、段階と部門の図を見て、外貨評価・減価償却・配賦・残高繰越などの意味をつかむ。', fig=['close'],
    cards=['fiscyr', 'exrate', 'fxval', 'aa', 'alloc', 'wip', 'costest', 'docsplit', 'carryfwd']),
  dict(t='在庫と販売の、もう一歩', goal='在庫タイプ・品質検査・在庫転送・MRP タイプ・明細カテゴリ・条件契約を知る。「現場」のお困りごとで、関係するエラーと直し方を見る。', fig=['field', 'trouble'],
    cards=['stocktype', 'qminsp', 'sto', 'mrptype', 'itemcat', 'ccm']),
  dict(t='保全とプロジェクト', goal='機能場所と設備・保全通知・保全指図・保全計画と、プロジェクト定義・WBS 要素・ネットワーク・予算を知る。「現場」の保全・プロジェクトのお困りごとで、予算のエラーや保全コールの止まり方を見る。', fig=['field', 'trouble'],
    cards=['techobj', 'pmnotif', 'pmorder', 'mplan', 'wbs', 'network', 'psbudget']),
  dict(t='倉庫・分類・バッチ・シリアル番号', goal='EWM と在庫室管理・倉庫番号と棚番・倉庫タスクと、分類（特性とクラス）・バッチ・シリアル番号を知る。「現場」の「なぜ？」のほかの業務で、なぜ2段の在庫管理なのかを見る。', fig=['field', 'why'],
    cards=['ewm', 'ewmbin', 'ewmwt', 'clf', 'batch', 'serial']),
  dict(t='資金・債権・税・連結', goal='銀行取引明細の取り込み・回収管理・紛争管理・税コードと、連結（連結単位・会社間の消去）を知る。会計の「なぜ？」で、入金の消込と税コードの理由を見る。', fig=['field', 'why'],
    cards=['ebs', 'collect', 'dispute', 'taxcode', 'grcons', 'icelim']),
  dict(t='プロジェクトの進め方', goal='SAP Activate の6つのフェーズと、Fit-to-Standard・SAP Best Practices・拡張の考え方を知る。「はじめの一歩」のプロジェクトのページで、フェーズの図を見る。', fig=['start', 'prj'],
    cards=['activate', 'bestp', 'fts', 'yoken', 'ext', 'trans3']),
  dict(t='テスト・移行・本番稼働', goal='テストの種類・移送・データ移行・カットオーバーとハイパーケアを知る。', fig=['start', 'prj'],
    cards=['testtype', 'trreq', 'mig', 'cutover', 'hyper']),
  dict(t='IT の基礎（1）：OS・構成・通信・セキュリティ', goal='基本情報技術者試験の範囲の OS・3層・稼働率・クラウド・TCP/IP・暗号・認証・文字コードを、SAP の言葉と結びつける。「はじめの一歩」の IT の基礎のページで、通信の段と稼働率の図を見る。', fig=['start', 'it'],
    cards=['fe_os', 'fe_cs', 'fe_avail', 'fe_cloud', 'fe_net', 'fe_tls', 'fe_auth', 'fe_char']),
  dict(t='IT の基礎（2）：データベース・連携・開発・運用', goal='SQL・ロック・バックアップ・システム間連携・開発の進め方・テスト・サービスマネジメントを、SAP の言葉と結びつける。IT の基礎のページで、ロックとバックアップの図を見る。', fig=['start', 'it'],
    cards=['fe_sql', 'fe_lock', 'fe_backup', 'fe_if', 'fe_dev', 'fe_test', 'fe_itsm']),
  dict(t='技術のしくみ（1）：層とデータベース', goal='3層構造・ABAP Platform・SAP HANA・ワークプロセス・ABAP Dictionary・透過テーブルを知る。「はじめの一歩」の技術のしくみのページで、4つの段の図と、SAP GUI の画面が動くまでを見る。', fig=['start', 'tech'],
    cards=['arch3', 'abapp', 'hana', 'colstore', 'wp', 'ddic', 'transp', 'dtel', 'dump']),
  dict(t='技術のしくみ（2）：CDS・OData・つなぐ技術・運用', goal='CDS ビュー・VDM・互換性ビュー・OData と SAP Gateway・RAP・RFC と IDoc、バックグラウンドジョブと SAP Note、データのアーカイブと変更伝票を知る。技術のしくみのページで、Fiori のアプリが数字を出すまでの通り道を見る。', fig=['start', 'tech'],
    cards=['cds', 'vdm', 'compat', 'odata', 'fes', 'rap', 'rfc', 'idoc', 'bgjob', 'snote', 'archive', 'changedoc']),
  dict(t='ECC と S/4HANA のちがい', goal='保守の期限・データの持ち方の変化・できるようになったこと・なくなったこと・システムコンバージョンの道具と留意点を知る。「はじめの一歩」の ECC と S/4 のページで、タイムラインとくらべの表を見る。', fig=['start', 'ecc'],
    cards=['maint', 'simpl', 'dmodel', 'conv', 'cvi', 'mledger', 'mrplive']),
  dict(t='4つの領域と、これからのキャリア', goal='アプリ・開発・ベイシス・インフラの4つの領域のちがいと、いっしょに働く場面を知る。最後に「キャリア」のページで、1年目のチェックリストを見る。', fig=['start', 'area'],
    cards=['ar_app', 'ar_dev', 'ar_basis', 'ar_infra']),
  dict(t='ヒアリングと設計・テストの実務', goal='業務のヒアリング・課題と Q&A の管理・機能設計書・テストケース・変更管理を知る。「現場」のヒアリングの質問集と、実務の手引きの「設計と管理」を見る。', fig=['field', 'hear'],
    cards=['hearing', 'issue', 'fspec', 'testcase', 'chgreq']),
  dict(t='拡張と開発', goal='RICEFW・クリーンコアのレベル（A〜D）・キーユーザーの拡張と ABAP Cloud・BAdI・修正と SPAU を知る。実務の手引きの「作るか、作らないか」で、考える順番を見る。', fig=['field', 'guide'],
    cards=['ricefw', 'ccl', 'keyext', 'badi', 'modif']),
  dict(t='保守・運用と SAP サポート', goal='障害対応の流れ・SAP へのケースと優先度・KBA と SAP Note・EarlyWatch Alert・SAP Cloud ALM を知る。実務の手引きの「保守と運用」で、点検の画面を見る。', fig=['field', 'guide'],
    cards=['incident', 'scase', 'kba', 'ewa', 'calm']),
  dict(t='日本の商習慣・契約と SAP', goal='締め請求・全銀・消費税の端数処理・振込手数料と、請負と準委任・偽装請負を知る。実務の手引きの「日本の商習慣と SAP の対応」の表を見る。', fig=['field', 'guide'],
    cards=['isj', 'zengin', 'taxround', 'bankfee', 'ukeoi', 'gisou']), COURSE13, COURSE14, COURSE15, COURSE17, COURSE18, COURSE21] + COURSE22 + COURSE23 + COURSE25 + COURSE26 + COURSE29 + COURSE36 + COURSE42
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
ORDER = ORDER + ORDER2 + ORDER3 + ORDER5 + ORDER7 + ORDER8 + ORDER10 + ORDER11; MCQ = MCQ + MCQ2 + MCQ3 + MCQ5 + MCQ7 + MCQ8 + MCQ9 + MCQ10 + MCQ11 + MCQ12 + MCQ13 + MCQ14 + MCQ15 + MCQ17 + MCQ18 + MCQ21 + MCQ22 + MCQ22F + MCQ23 + MCQ24 + MCQ25 + MCQ26 + MCQ27 + MCQ28 + MCQ29 + MCQ33 + MCQ34 + MCQ35 + MCQ36 + MCQ38 + MCQ42; PAIRS = PAIRS + PAIRS2 + PAIRS3 + PAIRS5 + PAIRS7 + PAIRS8 + PAIRS10 + PAIRS11
WHY = WHY + WHY5 + WHY7 + WHY8 + WHY9 + WHY10 + WHY11 + WHY12 + WHY13 + WHY14 + WHY15 + WHY17 + WHY18 + WHY21 + WHY22
TRACE = dict(TRACE); TRACE.update(TRACE3)
for k, n in TRACE_NAMES.items(): TRACE[k]['name'] = n
TABLE_NAMES = dict(TABLE_NAMES); TABLE_NAMES.update(TABLE_NAMES3)
TABLE_NAMES.update({'CDHDR': '変更伝票ヘッダ', 'CDPOS': '変更伝票明細'})
# ---- 略語・コード一覧 ----
MVTN = {'101': '購買発注などに対する入庫', '102': '101 の取消', '122': '仕入先への返品', '124': '入庫保留在庫からの仕入先への返品', '201': '原価センタへの出庫',
  '261': '製造指図への出庫', '262': '261 の取消', '301': 'プラント間の転送（1ステップ）', '311': '保管場所間の転送（1ステップ）', '541': '外注先在庫への移動',
  '543': '外注先在庫の構成品の消費', '551': '廃棄', '561': '在庫の初期登録', '601': '出荷の出庫', '602': '601 の取消', '651': '得意先からの返品（返品在庫へ）',
  '653': '得意先からの返品', '453': '返品在庫から自社の在庫へ', '701': '在庫差異', '351': '在庫転送オーダーの出庫（輸送中在庫へ）'}
GL = {}
GMEAN = {'明細カテゴリ TAS': '第三者取引（直送）の受注の明細', '明細カテゴリ S': '第三者取引（直送）の購買の明細', '明細カテゴリ K': '受託品の購買の明細', '明細カテゴリ L': '外注の購買の明細',
  '特殊在庫 K': '仕入先の受託品の在庫', '特殊在庫 W': '得意先の委託在庫', '特殊調達 30': '外注で調達する（品目マスタの MRP 2）', '納入日程行カテゴリ CS': '第三者取引で購買依頼を作る',
  '請求関連 F': '仕入先の請求書の数量で請求する', 'ME21N': '購買発注の登録', 'ME51N': '購買依頼の登録', 'MD01': '全体の MRP の実行（従来の画面）', 'MD02': '1つの品目の多段階の MRP（従来の画面）',
  'MD03': '1つの品目の1段階の MRP（従来の画面）', 'MBST': '入出庫伝票の取消（入庫の取消など）', 'MIGO': '在庫移動の転記（入庫・出庫など）', 'MIR7': '請求書の保留', 'ME01': '供給元一覧の更新（Manage Source Lists）', 'ME06': '供給元一覧の分析（Analyze Source List）'}
MVTC = {'101': 'gr', '102': 'grcan', '122': 'retv', '124': 'retv', '201': 'mvt', '261': 'gi261', '262': 'gi261', '301': 'mvt', '311': 'mvt', '453': 'ret', '541': 'subcon',
  '543': 'subcon', '551': 'mvt', '561': 'mvt', '601': 'pgi', '602': 'pgican', '651': 'ret', '653': 'ret', '701': 'mvt', '351': 'sto'}
def gadd(term, kind, mean, card, area=None, src=None, en='', steps=None):
    if term not in GL: GL[term] = [term, kind, GMEAN.get(term, mean), card, area, src or [], en, steps or []]
for a in ABBR + ABBR7 + ABBR8 + ABBR10 + ABBR11 + ABBR12: gadd(a[0], '略語', a[1] + '：' + a[2], a[3])
KINDPRE = [('明細カテゴリ ', '区分・カテゴリ'), ('納入日程行カテゴリ ', '区分・カテゴリ'), ('特殊調達 ', '区分・カテゴリ'), ('特殊在庫 ', '区分・カテゴリ'), ('計画戦略 ', '区分・カテゴリ'), ('請求関連 ', '区分・カテゴリ'), ('伝票タイプ ', '伝票タイプ')]
for c in CARDS:
    for s in c.get('codes', []):
        if c['id'] == 'it_tables' or s.startswith('/'): continue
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
for t, m in [('/n', '今の処理を終えて SAP Easy Access にもどる（/n＋コードでその画面へ移る）'), ('/o', 'セッションの一覧を出す（/o＋コードで新しいセッションで開く）'), ('/i', '今のセッションを閉じる'),
  ('/nend', 'ログオフする（確認あり）'), ('/nex', 'ログオフする（確認なし）')]:
    gadd(t, 'コマンド', m, 'cmd', 'その他', ['x6_gui', 'x6_gui2'])
for t, m in [('40', 'G/L 勘定の借方'), ('50', 'G/L 勘定の貸方'), ('01', '得意先の借方（請求書など）'), ('11', '得意先の貸方（クレジットメモなど）'), ('21', '仕入先の借方（クレジットメモなど）'), ('31', '仕入先の貸方（請求書など）')]:
    gadd(t + '（転記キー）', '転記キー', m + '（標準の初期値）', 'pkey', '会計', ['x6_pkey'])
for t, m in [('S', '成功・状態（ステータスバー）'), ('I', '情報（小さな窓）'), ('W', '警告（確かめて Enter で進める）'), ('E', 'エラー（入力を直す）'), ('A', '中止'), ('X', '実行時エラー（ショートダンプ）')]:
    gadd(t + '（メッセージ）', 'メッセージの種類', m, 'msg', 'その他', ['x6_msg', 'x6_msgt'])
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
# ---- 第40段：略語・コードの拡充（設定・ABAP の命令・区分・カテゴリ・伝票タイプ・移動タイプ） ----
GLX = {}
def _gl41(t_, k_, m_, cd_, a_, s_, en_, over=False):
    if t_ in GL:
        g_ = GL[t_]
        g_[5] = list(dict.fromkeys(list(g_[5]) + list(s_)))
        if en_ and not g_[6]: g_[6] = en_
        if over: g_[1] = k_; g_[2] = m_; g_[3] = cd_; g_[4] = a_
        return g_
    GL[t_] = [t_, k_, m_, cd_, a_, list(s_), en_, []]
    return GL[t_]
for t_, (k_, a_) in REKIND41.items():
    assert t_ in GL, t_; GL[t_][1] = k_; GL[t_][4] = a_
for t_, s_ in UPD41.items():
    assert t_ in GL, t_; GL[t_][5] = list(dict.fromkeys(s_ + list(GL[t_][5])))
for t_, k_, en_, m_, p_, cd_, a_, s_ in CFG41:
    assert t_ not in GL, t_
    _gl41(t_, k_, m_, cd_, a_, s_, en_)
    if p_: GLX.setdefault(t_, {})['p'] = p_
for t_, k_, en_, m_, cd_, a_, s_, gg_ in CAT41:
    assert t_ not in GL, t_
    _gl41(t_, k_, m_, cd_, a_, s_, en_); GLX.setdefault(t_, {})['g'] = gg_
for t_, en_, m_, cd_, s_ in ABBR41:
    assert t_ not in GL, t_
    _gl41(t_, '略語', en_ + '：' + m_, cd_, '技術', s_, '')
for t_, en_, m_, cd_, s_ in ABBR42:
    if t_ in GL: GL[t_][5] = list(dict.fromkeys(list(GL[t_][5]) + s_))
    else: _gl41(t_, '略語', en_ + '：' + m_, cd_, None, s_, '')
for c_, en_, m_, cd_, n_ in SOBKZ41:
    t_ = '特殊在庫 ' + c_
    assert (t_ in GL) == (not m_), t_
    _gl41(t_, '区分・カテゴリ', m_, cd_, '在庫', SOBKZ_SRC.get(c_, ['h41_sobkz']), en_)
    if n_: GLX.setdefault(t_, {})['n'] = SCNOTE
for c_, en_, m_ in STK41:
    t_ = '在庫タイプ ' + c_; assert t_ not in GL, t_
    _gl41(t_, '区分・カテゴリ', m_, 'stocktype', '在庫', ['h41_stktype'], en_); GLX.setdefault(t_, {})['n'] = STKNOTE
for c_, (m_, cd_) in MVT41.items():
    if c_ in GL: assert GL[c_][1] == '移動タイプ', c_
    _gl41(c_, '移動タイプ', m_, cd_, '在庫', ['h_mvt'] + MVTX41.get(c_, []), MVTEN41[c_], over=True)
for t_, sl_, ac_, ob_, gg_, m_, cd_, en_ in ABAP41:
    if t_ in GL: assert GL[t_][1] == 'ABAP の命令', t_
    _gl41(t_, 'ABAP の命令', m_, cd_, '技術', ['h41_abver'] + (['h41_abov'] if ob_ else []), en_, over=True)
    x_ = GLX.setdefault(t_, {}); x_['g'] = gg_; x_['c'] = ac_
    if ob_: x_['o'] = 1
    if sl_: x_['u'] = ABAPURL(sl_)
# まとまり（種類の中の分け方）
_CATG = ['明細カテゴリ（販売）', '明細カテゴリグループ', '納入日程行カテゴリ', '請求関連', '明細カテゴリ（購買）', '勘定設定カテゴリ', '特殊調達', '特殊在庫', '在庫タイプ',
  '移動コード（GM_CODE）', '品目タイプ', '価格管理', 'MRP タイプ', '計画戦略', '指図タイプ', '通知タイプ', '検査タイプ', '条件タイプ']
_DOCG = ['販売', '出荷', '請求', '委託在庫（販売）', '購買', '会計']
GLG = {'ABAP の命令': ABAPG, '移動タイプ': [MVTG[k_] for k_ in sorted(MVTG)], '区分・カテゴリ': _CATG, '伝票タイプ': _DOCG}
for g_ in GL.values():
    t_, k_ = g_[0], g_[1]
    if 'g' in GLX.get(t_, {}): continue
    gg_ = None
    if k_ == '移動タイプ' and re.fullmatch(r'\d{3}', t_): gg_ = MVTG[t_[0]]
    elif k_ == '伝票タイプ': gg_ = '会計' if t_.endswith('（会計）') else {'KA': '委託在庫（販売）', 'KB': '委託在庫（販売）', 'KE': '委託在庫（販売）', 'KR': '委託在庫（販売）', 'RE': '販売', 'UB': '購買'}.get(t_)
    elif k_ == '区分・カテゴリ':
        m_ = re.match(r'^(明細カテゴリ|特殊在庫|特殊調達|納入日程行カテゴリ|計画戦略|請求関連|在庫タイプ) (.+)$', t_)
        if m_ and m_.group(1) == '明細カテゴリ': gg_ = '明細カテゴリ（販売）' if m_.group(2) in ('TAN', 'TAS') else '明細カテゴリ（購買）'
        elif m_: gg_ = m_.group(1)
        elif t_.endswith('（価格管理）'): gg_ = '価格管理'
    if gg_: GLX.setdefault(t_, {})['g'] = gg_
for t_, x_ in GLX.items():
    assert t_ in GL, t_
    if 'g' in x_: assert GL[t_][1] in GLG and x_['g'] in GLG[GL[t_][1]], (t_, x_['g'])
for k_ in GLG:
    _miss = [g_[0] for g_ in GL.values() if g_[1] == k_ and 'g' not in GLX.get(g_[0], {})]
    assert not _miss, (k_, _miss)
assert set(GKNOTE41) <= {g_[1] for g_ in GL.values()}
_u41 = {x_ for g_ in GL.values() for x_ in g_[5]} | {x_ for c_ in NEW41 for x_ in c_['src']}
assert set(S41) <= _u41, set(S41) - _u41
for g in GL.values(): g.append(JANAME.get(g[0], ''))
# Fiori アプリ参照ライブラリの技術データ（S/4HANA Cloud Private Edition 2025）
APPOD35 = {}
for l_ in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fioriapps35.tsv'), encoding='utf-8'):
    if l_.startswith('#') or not l_.strip(): continue
    p_ = l_.rstrip('\n').split('\t')
    APPOD35[p_[0]] = dict(n=p_[1].strip(), ty=p_[2], c=p_[3], v2=[x_ for x_ in p_[4].split(',') if x_], v4=[x_ for x_ in p_[5].split(',') if x_])
_appc = {r[0] for r in CODES if r[1] == 'アプリ'}
assert set(APPOD35) == _appc, (set(APPOD35) ^ _appc)
for k_, a_ in APPOD35.items():
    assert ' '.join(a_['n'].replace('( ', '(').replace(' )', ')').split()) == GL[k_][6], (k_, a_['n'], GL[k_][6])
    assert a_['v2'] or a_['v4'], k_
    GL[k_].append(dict(v2=a_['v2'], v4=a_['v4'], c=a_['c'], ty=a_['ty']))
for g in GL.values():
    if not g[4]: g[4] = '在庫' if g[1] == '移動タイプ' else CAT_AREA.get(CC[g[3]]['cat'], 'その他') if g[3] in CC else 'その他'
GLOSS = sorted(GL.values(), key=lambda g: (['略語', 'トランザクション', 'アプリ', '移動タイプ', 'テーブル', '取引キー', 'BP ロール', '伝票タイプ', '出力タイプ', '区分・カテゴリ', '設定', 'ABAP の命令', 'コマンド', '転記キー', 'メッセージの種類'].index(g[1]), g[0]))

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKED = '2026-12-29'
for _d in COURSE:
    if _d['t'] == '拡張と開発': _d['cards'] = _d['cards'] + ['abaplang']
assert sum('abaplang' in _d['cards'] for _d in COURSE) == 1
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
ANM = set(AREA['names'])
WIDS = [w['id'] for w in WHYS]
if len(WIDS) != len(set(WIDS)): err.append(('dup why',))
for t in TROUBLES:
    err += [('twhy', t['id'], x) for x in t.get('why', []) if x not in WIDS] + [('twho', t['id'], x) for x in t.get('who', []) if x not in ANM]
    if 'who' not in t: err.append(('nowho', t['id']))
TIDS = {t['id'] for t in TROUBLES}
for w in WHYS:
    if w['g'] not in WG or not w['sec'] or any(sc[1] not in KS or not sc[2] for sc in w['sec']) or w.get('fig') not in (None, 'mmpv', 'price', 'recon', 'fx', 'carry', 'split'): err.append(('why', w['id']))
    err += [('wcard', w['id'], x) for x in w['cards'] if x not in ids] + [('wsrc', w['id'], x) for x in w['src'] if x not in S] + [('wtr', w['id'], x) for x in w['tr'] if x not in TIDS]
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
fids = [x['id'] for x in FORMS + TROUBLES] + [w['id'] for w in WHY] + WIDS
if len(fids) != len(set(fids)) or set(fids) & (ids | set(qids)): err.append(('field ids',))
# ---- はじめの一歩・ケース ----
sid = lambda tag, a: [(tag, x) for x in a if x and x not in S]
for sh in OPS['shots']:
    err += sid('opssrc', sh['src']) + ([('opscard', sh['id'])] if sh['card'] not in ids else [])
err += sid('opssrc', OPS['cmdsrc'] + OPS['msgsrc']) + [('opscard', x) for x in OPS['cards'] + [t[2] for t in OPS['trouble'] if t[2]] + [k[2] for k in OPS['keys'] if k[2]] if x not in ids]
BAL = {}
for st in BOOK['steps']:
    d = sum(r[2] for r in st['rows'] if r[0] == 'dr'); c = sum(r[2] for r in st['rows'] if r[0] == 'cr')
    if d != c: err.append(('book bal', st['t']))
    for r in st['rows']:
        if r[1] not in BOOK['acct']: err.append(('book acct', r[1]))
        BAL[r[1]] = BAL.get(r[1], 0) + (r[2] if r[0] == 'dr' else -r[2])
    err += [('bookcard', x) for x in st['cards'] if x not in ids]
if sum(BAL.values()) != 0: err.append(('book tb',))
GRP = {g[0]: g[2] for g in BOOK['groups']}
if any(GRP[BOOK['acct'][a]] == 'dr' and v < 0 or GRP[BOOK['acct'][a]] == 'cr' and v > 0 for a, v in BAL.items()): err.append(('book sign', BAL))
err += sid('booksrc', BOOK['src'] + BOOK['pksrc']) + [('bookcard', x) for x in BOOK['cards'] if x not in ids]
for ph in PROJ['phases']: err += sid('phsrc', ph['src'])
err += sid('prjsrc', PROJ['qsrc'] + PROJ['landsrc'] + PROJ['testsrc'] + PROJ['scensrc'] + PROJ['migsrc'] + PROJ['cutsrc'] + PROJ['wsrc'])
err += [('prjcard', x) for x in PROJ['cards'] + [w[2] for w in PROJ['words']] if x not in ids] + [('wk', w[0]) for w in PROJ['words'] if w[3] not in KSET]
err += sid('certsrc', [c[2] for c in CAREER['cert']] + [l[2] for l in CAREER['learn']]) + [('certk', c[1]) for c in CAREER['cert'] if c[0] not in KSET]
def gospec(g):
    if g.startswith('card:'): return g[5:] in ids
    t = g.split('|')[0]; return t in ('start', 'flow', 'field', 'quiz', 'review', 'cards')
err += [('check', c[0]) for c in CAREER['check'] if not gospec(c[2])]
if len({c[0] for c in CAREER['check']}) != len(CAREER['check']): err.append(('dup check',))
for cs in CASES:
    if cs['card'] not in ids: err.append(('casecard', cs['id']))
    for st in cs['steps']:
        if len(set(st['a'])) != 4 or st['card'] not in ids or st['k'] not in KSET: err.append(('casestep', cs['id'], st['q']))
        err += sid('casesrc', st['src'])
for k in ('stack',):
    for row in TECH[k]:
        err += [('techcard', x[1]) for x in row[3] if x[1] not in ids] + [('techarea', x[0]) for x in row[4] if x[0] not in AREA['names']]
for k in ('fiori', 'gui', 'link'):
    err += [('techcard', k, r[-1]) for r in TECH[k] if r[-1] not in ids]
err += [('techcard', r[4]) for r in TECH['words'] if r[4] not in ids] + [('techcard', x) for x in TECH['cards'] if x not in ids]
err += sid('techsrc', TECH['stacksrc'] + TECH['fiorisrc'] + TECH['guisrc'] + TECH['vdmsrc'] + TECH['compatsrc'] + TECH['linksrc'])
GT0 = {r[0] for r in CODES}
err += [('techcode', c) for g in TECH['codes'] for c in g[1] if c not in GT0]
for a in AREA['areas']:
    if a['id'] not in AREA['names'] or a['card'] not in ids: err.append(('area', a['id']))
    err += [('areacode', c) for c in a['tools'] if c not in GT0] + sid('areasrc', [a['role'][2]] + [l[1] for l in a['learn']])
err += sid('areasrc', AREA['areasrc'])
for b in AREA['bound']:
    if b[1] not in AREA['names'] or any(x not in AREA['names'] for x in b[2]): err.append(('bound', b[0]))
for cp in AREA['coop']:
    err += [('coop', r[2]) for r in cp[1] if r[0] not in AREA['names'] or r[2] not in ids] + sid('coopsrc', cp[2])
err += [('areacard', x) for x in AREA['cards'] if x not in ids]
for k, sub in (('nest', 2), ('hist', 2), ('layers', 2)):
    err += [('sapbcard', k, r[sub]) for r in SAPB[k] if r[sub] not in ids]
err += [('sapbcard', x) for x in SAPB['edcards'] + SAPB['cards'] if x not in ids] + [('histk', r[0]) for r in SAPB['hist'] if r[3] not in KSET]
err += sid('sapbsrc', SAPB['nestsrc'] + SAPB['erpsrc'] + SAPB['histsrc'] + SAPB['layersrc'] + SAPB['edsrc'] + SAPB['aroundsrc'])
if any(len(r) != 4 for r in SAPB['ed']): err.append(('ed',))
for r in ECC['cmp']: err += ([('ecccard', r[3])] if r[3] not in ids else []) + sid('eccsrc', r[4])
for r in ECC['dm']: err += ([('ecccard', r[3])] if r[3] not in ids else []) + sid('eccsrc', r[4])
for r in ECC['gain']: err += ([('ecccard', r[1])] if r[1] not in ids else []) + sid('eccsrc', r[2]) + ([('gaink',)] if r[3] not in KSET else [])
for r in ECC['lost']: err += ([('ecccard', r[2])] if r[2] not in ids else []) + sid('eccsrc', r[3])
err += [('ecccard', r[3]) for r in ECC['flow'] if r[3] not in ids] + [('ecccard', r[2]) for r in ECC['care'] if r[2] not in ids] + [('carek', r[0]) for r in ECC['care'] if r[1] not in KSET]
err += [('ecccard', x) for x in ECC['cards'] if x not in ids] + sid('eccsrc', ECC['tlsrc'] + ECC['wayssrc'] + ECC['flowsrc'] + ECC['caresrc'])
for r in ITB['map']: err += [('itbcard', x) for x in r[3] if x not in ids]
err += [('itbcard', r[2]) for r in ITB['auth'] + ITB['dev'] if r[2] not in ids] + [('itbcard', x) for x in ITB['cards'] if x not in ids]
err += sid('itbsrc', ITB['freshsrc'] + ITB['mapsrc'] + ITB['netsrc'] + ITB['authsrc'])
if [r[0] for r in COVER] != [r[0] for r in TECH['stack']] or any(set(r[1]) != set(AREA['names']) for r in COVER): err.append(('cover',))
if len(COOPS) != len(AREA['coop']) or any(len(COOPS[i]) != len(AREA['coop'][i][1]) for i in range(len(COOPS))): err.append(('coops',))
cid = [c['id'] for c in CASES]
if len(cid) != len(set(cid)) or set(cid) & (ids | set(qids) | set(fids)): err.append(('case ids',))
# ---- 第12段：ヒアリング・実務の手引き・役割 ----
CFGIDS = {c[0] for c in CONFIG}
GT12 = {g[0] for g in GLOSS}
GCIDS = {g['id'] for g in GUIDE}
hids = [h['id'] for h in HEAR]
if len(hids) != len(set(hids)) or [h['g'] for h in HEAR] != HG: err.append(('hear ids/groups',))
for h in HEAR:
    err += sid('hearsrc', h['src'])
    for q in h['qs']:
        if not (q['q'] and q['why'] and q['sap']) or q['k'] not in KSET: err.append(('hearq', q['q'][:20]))
        err += [('hearcard', q['q'][:16], x) for x in q['cards'] if x not in ids] + [('hearcfg', x) for x in q['cfg'] if x not in CFGIDS]
if len(GCIDS) != len(GUIDE): err.append(('dup guide',))
for g in GUIDE:
    if g['g'] not in GG or not g['who'] or any(w not in WHO for w in g['who']): err.append(('guide g/who', g['id']))
    err += sid('guidesrc', g['src']) + [('guidecard', g['id'], x) for x in g['cards'] if x not in ids] + [('guidecode', g['id'], x) for x in g['codes'] if x not in GT12]
    for sc in g['sec']:
        if len(sc) != 3 or sc[1] not in KSET or not sc[2]: err.append(('guidesec', g['id'], sc[0]))
    if g['tbl']:
        n = len(g['tbl'][0])
        if any(len(r) != n for r in g['tbl']): err.append(('guidetbl', g['id']))
        if g['tbl'][0][-1] == 'カード': err += [('guidetblcard', r[-1]) for r in g['tbl'][1:] if r[-1] not in ids]
def gospec12(sp):
    if not gospec(sp): return False
    m = re.search(r'gc=(\w+)', sp)
    return not m or m.group(1) in GCIDS
for r in ROLES:
    if r['id'] not in WHO: err.append(('role id', r['id']))
    err += [('rolestep', r['id'], st[1]) for st in r['steps'] if not gospec12(st[1])]
# ---- 第13段：またがる課題・責任分担表 ----
XIDS = [x['id'] for x in XISSUES]
if len(XIDS) != len(set(XIDS)) or set(XIDS) & (ids | set(TIDS) | set(WIDS)): err.append(('xi ids',))
for x in XISSUES:
    if x['g'] not in XG or any(m not in MODN for m in x['mods']) or len(x['frm']) != 2 or len(x['to']) != 2 or not x['lead']: err.append(('xi', x['id']))
    for sc in x['sec']:
        if len(sc) != 3 or sc[1] not in KSET or not sc[2]: err.append(('xisec', x['id'], sc[0]))
    err += [('xicard', x['id'], c) for c in x['cards'] if c not in ids] + [('xitr', x['id'], t) for t in x['tr'] if t not in TIDS] + [('xiwy', x['id'], w) for w in x['wy'] if w not in WIDS]
    err += [('xisrc', x['id'], c) for c in x['src'] if c not in S] + [('xicode', x['id'], c) for c in x['codes'] if c not in GT12]
if [g for g in XG if not any(x['g'] == g for x in XISSUES)]: err.append(('xg empty',))
err += [('xi ro', x['id']) for x in XISSUES if not x.get('ro') or any(r not in RON for r in x['ro'])]
err += [('ron card', k) for k, v in RON.items() if v[1] and v[1] not in ids]
if set(RO13) - {x['id'] for x in XISSUES} or len(HEAR14_ADD) != len([h for h in HEAR if h['id'] in HEAR14_ADD]): err.append(('ro13/hearadd',))
for g in RACI:
    for r in g['rows']:
        if r['card'] not in ids or not all(r[k] for k in 'arci'): err.append(('raci', r['t']))
err += [('racisrc', c) for c in RACI_SRC if c not in S] + [('racisec', sc[0]) for sc in RACI_SEC if sc[1] not in KSET]
# ---- 第15段：提供形態のちがい・研修シナリオ ----
for cid, e in ED16.items():
    if cid not in ids or [r[0] for r in e['rows']] != list(EDN) or any(r[1] not in KSET or not r[2] for r in e['rows']): err.append(('ed', cid))
    err += [('edsrc', cid, x) for x in e['src'] if x not in S]
for r in EDT16:
    if len(r) != 6 or r[4] not in KSET or not all(r[:4]): err.append(('edt', r[0]))
    err += [('edtsrc', r[0], x) for x in r[5] if x not in S]
CSIDS = {c['id'] for c in CASES}
if len({t['id'] for t in TRAIN}) != len(TRAIN): err.append(('train ids',))
for t in TRAIN:
    err += [('trsrc', t['id'], x) for x in t['src'] if x not in S] + [('trcase', t['id'], x) for x in t['cases'] if x not in CSIDS]
    if not (t['t'] and t['lead'] and t['pre'] and t['wrap'] and len(t['steps']) >= 4): err.append(('train', t['id']))
    for st in t['steps']:
        if st['c'] not in GT12 or st['k'] not in KSET or not (st['t'] and st['do'] and st['why'] and st['chk']): err.append(('trstep', t['id'], st['t']))
        err += [('trcard', st['t'], x) for x in st['cards'] if x not in ids] + [('trtr', st['t'], x) for x in st['tr'] if x not in TIDS]
        if not st.get('trig') or 'out' not in st: err.append(('trtrig', t['id'], st['t']))
    sy = t.get('story') or {}
    if not (sy.get('when') and sy.get('who') and sy.get('how') and sy.get('say') and sy.get('ask') and sy.get('k') in KSET): err.append(('trstory', t['id']))
    if not t.get('data') or any(len(r) != 3 or not all(r) for r in t['data']): err.append(('trdata', t['id']))
# ---- 第16段：2027年から ----
for r in Y27['ev']:
    if len(r) != 5 or not r[0].isdigit() or r[2] not in ids or r[3] not in KSET or not r[1]: err.append(('y27ev', r[0]))
    err += [('y27src', r[0], x) for x in r[4] if x not in S]
err += [('y27job', j[0]) for j in Y27['jobs'] if j[1] not in ids]
err += [('y27role', ro['r'], c) for ro in Y27['roles'] for it in ro['items'] for c in it[1] if c not in ids]
# ---- 第17段：スキル診断・公式の学び・変化の記録 ----
LIDS = {x[0] for x in LEARN}
if len(LIDS) != len(LEARN): err.append(('learn ids',))
for x in LEARN:
    if len(x) != 6 or x[1] not in {k for k, _ in LKIND} or x[2] not in (True, False, None) or not (x[3] and x[4]) or x[5] not in S: err.append(('learn', x[0]))
DRK = {k for k, _ in DROLES}
assert set(SKADD42) <= {s_['id'] for s_ in SKILLS}
for s_ in SKILLS: s_['cards'] = s_['cards'] + [c_ for c_ in SKADD42.get(s_['id'], []) if c_ not in s_['cards']]
if len({s['id'] for s in SKILLS}) != len(SKILLS): err.append(('sk ids',))
for s_ in SKILLS:
    if set(s_['w']) != DRK or any(v not in (0, 1, 2) for v in s_['w'].values()) or len(s_['qs']) != 4 or not s_['lead']: err.append(('sk', s_['id']))
    err += [('skcard', s_['id'], c) for c in s_['cards'] if c not in ids] + [('sklearn', s_['id'], c) for c in s_['learn'] + s_['cert'] + s_['tri'] if c not in LIDS]
    if any(LEARN[[l[0] for l in LEARN].index(c)][1] != kk for kk, arr in (('cert', s_['cert']), ('try', s_['tri'])) for c in arr if c in LIDS): err.append(('skkind', s_['id']))
err += [('lpath', p_[0], c) for p_ in LPATH for c in p_[2] if c not in LIDS]
import re as _re
if [c['d'] for c in CHG] != sorted(c['d'] for c in CHG) or len({c['id'] for c in CHG}) != len(CHG): err.append(('chg order/ids',))
for c in CHG:
    if not _re.fullmatch(r'\d{4}-\d{2}-\d{2}', c['d']) or c['kind'] not in ('sap', 'jp') or c['k'] not in KSET or not (c['t'] and c['what'] and c['dl'] and c['ro']): err.append(('chg', c['id']))
    err += [('chgro', c['id'], r[0]) for r in c['ro'] if r[0] not in DRK | {'all'}] + [('chgcard', c['id'], x) for x in c['cards'] if x not in ids] + [('chgsrc', c['id'], x) for x in c['src'] if x not in S]
# ---- SAP for Me で確かめる ----
_XIDS = {x['id'] for x in XISSUES}; _CHIDS = {c['id'] for c in CHG}
for n_, v_ in NT.items():
    if not (n_.isdigit() and v_[0] in ('note', 'kba') and v_[1] and len(v_) == 3): err.append(('nt', n_))
for t_, ns_ in NREF.items():
    if t_ not in ids | TIDS | _XIDS | _CHIDS: err.append(('nref target', t_))
    err += [('nref', t_, n_) for n_ in ns_ if n_ not in NT] + ([('nref dup', t_)] if len(set(ns_)) != len(ns_) else [])
_ng = [n_ for g_ in NGROUPS + TGROUPS for n_ in g_[1]]
if sorted(_ng) != sorted(NT): err.append(('ngroups', set(NT) ^ set(_ng)))
err += [('nt unused', n_) for n_ in NT if not any(n_ in v_ for v_ in NREF.values())]
err += [('ntsrc', n_, s_) for n_, s_ in NTSRC.items() if n_ not in NT or s_ not in S]
# ---- 第21段：カードの設定・メリット・導入の注意 ----
err += [('fn card', k_) for k_ in FN if k_ not in ids]
for k_, f_ in FN.items():
    if not (f_.get('cfg') and f_.get('merit') and f_.get('care') and f_.get('src')): err.append(('fn empty', k_))
    err += [('fn cfg', k_, r_[0][:12]) for r_ in f_.get('cfg', []) if len(r_) != 3 or not r_[0] or not r_[1] or r_[2] not in KSET]
    err += [('fn line', k_, r_[0][:12]) for r_ in f_.get('merit', []) + f_.get('care', []) if len(r_) != 2 or not r_[0] or r_[1] not in KSET]
    err += [('fn src', k_, x_) for x_ in f_.get('src', []) if x_ not in S]
    if not (f_.get('hear') and f_.get('test')): err.append(('fn hear/test', k_))
    err += [('fn ht', k_, str(x_)[:12]) for x_ in f_.get('hear', []) + f_.get('test', []) if not isinstance(x_, str) or not x_.strip()]
err += [('fnx card', k_) for k_ in FNX if k_ not in FN]
# ---- 第23段：周辺ソリューションの地図 ----
for g_ in EXT:
    for x_ in g_['items']:
        if x_['id'] not in ids: err.append(('ext id', x_['id']))
        if not (x_['out'] and x_['inn'] and x_['how']) or x_['k'] not in KSET: err.append(('ext', x_['id']))
        err += [('ext src', x_['id'], s_) for s_ in x_['src'] if s_ not in S]
err += [('ext base', x_) for x_ in EXTBASE if x_ not in ids]
# ---- 第24段：SAP の標準と権限 ----
_scids = set()
for g_ in SCOPE:
    if g_['flow'] is not None and g_['flow'] not in FLOWS: err.append(('scope flow', g_['g']))
    for x_ in g_['items']:
        if x_['id'] in _scids or not (x_['en'] and x_['jp'] and x_['what'] and x_['cards']) or x_['k'] not in KSET: err.append(('scope', x_['id']))
        _scids.add(x_['id'])
        err += [('scope card', x_['id'], c_) for c_ in x_['cards'] if c_ not in ids] + [('scope src', x_['id'], s_) for s_ in x_['src'] if s_ not in S]
for x_ in APIS:
    if not (x_['id'] and x_['obj'] and x_['what'] and x_['cards']) or x_['k'] not in KSET or any(r_[1] not in KSET or not r_[0] for r_ in x_['care']): err.append(('api', x_['id']))
    err += [('api card', x_['id'], c_) for c_ in x_['cards'] if c_ not in ids] + [('api src', x_['id'], s_) for s_ in x_['src'] if s_ not in S]
for g_ in MIGO:
    for x_ in g_['items']:
        if not (x_['n'] and x_['what'] and x_['cards']) or x_['k'] not in KSET: err.append(('migo', x_['n']))
        err += [('migo card', x_['n'], c_) for c_ in x_['cards'] if c_ not in ids] + [('migo src', x_['n'], s_) for s_ in x_['src'] if s_ not in S]
_aos = set()
for g_ in AUTH:
    for x_ in g_['items']:
        if x_['obj'] in _aos or not (x_['name'] and x_['fields'] and x_['what'] and x_['cards']) or x_['k'] not in KSET: err.append(('auth', x_['obj']))
        _aos.add(x_['obj'])
        err += [('auth card', x_['obj'], c_) for c_ in x_['cards'] if c_ not in ids] + [('auth src', x_['obj'], s_) for s_ in x_['src'] if s_ not in S]
    err += [('auth care', g_['g']) for r_ in g_['care'] if r_[1] not in KSET or not r_[0]] + [('auth csrc', g_['g'], s_) for s_ in g_['csrc'] if s_ not in S]
for x_ in SOD:
    if not (x_['a'] and x_['b'] and x_['risk'] and x_['how']) or x_['k'] not in KSET: err.append(('sod', x_['a']))
    err += [('sod src', x_['a'], s_) for s_ in x_['src'] if s_ not in S]
err += [('sodterm', t_[0]) for t_ in SODTERM if t_[2] not in KSET or not t_[1]]
err += [('stdsrc', k_, s_) for k_, v_ in STDSRC.items() for s_ in v_ if s_ not in S]
# ---- 第27段：ECC→S/4・CDS と拡張・定期のジョブ ----
_smids = set()
for g_ in SIMPL:
    for x_ in g_['items']:
        if x_['id'] in _smids or not (x_['t'] and x_['jp'] and x_['ecc'] and x_['s4'] and x_['todo'] and x_['cards'] and x_['src']) or x_['k'] not in KSET: err.append(('simpl', x_['id']))
        _smids.add(x_['id'])
        err += [('simpl card', x_['id'], c_) for c_ in x_['cards'] if c_ not in ids] + [('simpl src', x_['id'], s_) for s_ in x_['src'] if s_ not in S]
for L_, nm_, kf_ in ((CDSV, 'cds', 'v'), (BADIS, 'badi', 'b'), (JOBS, 'job', 't')):
    for g_ in L_:
        for x_ in g_['items']:
            if not (x_[kf_] and x_['what'] and x_['cards'] and x_['src']) or x_['k'] not in KSET or any(r_[1] not in KSET or not r_[0] for r_ in x_['care']): err.append((nm_, x_[kf_]))
            if nm_ == 'badi' and x_['kind'] not in BADIKIND: err.append(('badi kind', x_['b']))
            if nm_ == 'job' and not (x_['app'] and x_['tmpl']): err.append(('job app', x_['t']))
            err += [(nm_ + ' card', x_[kf_], c_) for c_ in x_['cards'] if c_ not in ids] + [(nm_ + ' src', x_[kf_], s_) for s_ in x_['src'] if s_ not in S]
err += [('stdsrc28', k_, s_) for k_, v_ in STDSRC28.items() for s_ in v_ if s_ not in S]
# ---- 第25段：業務知識 ----
_bzids = set()
for g_ in BIZ:
    if not (g_['id'] and g_['g'] and g_['lead'] and g_['note'] and g_['items']): err.append(('biz', g_['id']))
    for x_ in g_['items']:
        _k = g_['id'] + ':' + x_['id']
        if _k in _bzids or not (x_['t'] and x_['what'] and x_['sap'] and x_['cards'] and x_['src']) or x_['k'] not in KSET: err.append(('biz item', _k))
        _bzids.add(_k)
        err += [('biz care', _k) for r_ in x_['care'] if len(r_) != 2 or not r_[0] or r_[1] not in KSET]
        err += [('biz card', _k, c_) for c_ in x_['cards'] if c_ not in ids] + [('biz src', _k, s_) for s_ in x_['src'] if s_ not in S]
# ---- 第26段：練習 ----
if len({x_['id'] for x_ in CALC}) != len(CALC): err.append(('calc ids',))
for x_ in CALC:
    if not (x_['g'] and x_['t'] and x_['given'] and x_['q'] and x_['steps'] and x_['ans'] and x_['sap'] and x_['cards'] and x_['src']) or x_['k'] not in KSET: err.append(('calc', x_['id']))
    for row in x_.get('je', []):
        if len(row) != 3 or (bool(row[0]) == bool(row[1])): err.append(('calc je', x_['id'], row))
    m_ = x_['mcq']
    if not (m_['q'] and len(m_['a']) == 4 and len(set(m_['a'])) == 4 and m_['exp']): err.append(('calc mcq', x_['id']))
    err += [('calc card', x_['id'], c_) for c_ in x_['cards'] if c_ not in ids] + [('calc src', x_['id'], s_) for s_ in x_['src'] if s_ not in S]
for x_ in DOCS:
    if not (x_['id'] and x_['t'] and x_['use'] and x_['f'] and x_['cards'] and x_['src']) or any(len(r_) != 3 or not all(r_) for r_ in x_['f']): err.append(('doc', x_['id']))
    err += [('doc tip', x_['id']) for r_ in x_['tips'] if r_[1] not in KSET or not r_[0]]
    err += [('doc card', x_['id'], c_) for c_ in x_['cards'] if c_ not in ids] + [('doc src', x_['id'], s_) for s_ in x_['src'] if s_ not in S]
for g_ in ENG:
    if not (g_['g'] and g_['items']) or g_['k'] not in KSET or any(len(r_) != 2 or not all(r_) for r_ in g_['items']): err.append(('eng', g_['g']))
    err += [('eng src', g_['g'], s_) for s_ in g_['src'] if s_ not in S]
err += [('eng word', w_[0]) for w_ in WORDS if len(w_) != 2 or not all(w_)]
# ---- 第20段：会社の例 ----
WAYK = {w[0] for w in WAY}
if len({c_['id'] for c_ in CO}) != len(CO): err.append(('co ids',))
for c_ in CO:
    if not all(c_.get(k) for k in ('id', 'short', 'name', 'kind', 'intro', 'feat', 'make', 'key', 'lawkey', 'steps', 'note', 'gap', 'law', 'hear', 'src')): err.append(('co', c_['id']))
    err += [('cokey', c_['id'], x) for x in c_['key'] if x not in ids]
    for st in c_['steps']:
        if not (st['t'] and st['who'] and st['what'] and st['sap'] and st['cards']) or st['k'] not in KSET: err.append(('costep', c_['id'], st['t']))
        err += [('cocard', st['t'], x) for x in st['cards'] if x not in ids]
    err += [('conote', c_['id'], n[0][:12]) for n in c_['note'] if n[1] not in KSET]
    for g_ in c_['gap']:
        if not (g_['t'] and g_['why'] and g_['how']) or g_['way'] not in WAYK or g_['k'] not in KSET: err.append(('cogap', c_['id'], g_['t']))
        err += [('cogcard', g_['t'], x) for x in g_['cards'] if x not in ids] + [('cogsrc', g_['t'], x) for x in g_['src'] if x not in S]
    for l_ in c_['law']:
        if l_['k'] not in KSET or (l_['card'] and l_['card'] not in ids): err.append(('colaw', c_['id'], l_['t'][:12]))
        err += [('colsrc', x) for x in l_['src'] if x not in S]
    err += [('cotr', c_['id'], x) for x in c_['tr'] if x not in TIDS] + [('coxi', c_['id'], x) for x in c_['xi'] if x not in _XIDS] + [('cosrc', c_['id'], x) for x in c_['src'] if x not in S]
    _cs = {x for st in c_['steps'] for x in st['cards']}
    err += [('cokey not in steps', c_['id'], x) for x in c_['key'] if x not in _cs]
err += [('cmp', x) for g_ in CMP for x in g_[1] if x not in ids or not any(x in {y for st in c_['steps'] for y in st['cards']} | {y for g2 in c_['gap'] for y in g2['cards']} for c_ in CO)]
# ---- 決算の流れ ----
GT0c = {g[0] for g in GLOSS}
for mk in ('m', 'y'):
    cl = CLOSE[mk]
    for st in cl['steps']:
        if not (0 <= st['ph'] < len(cl['ph'])) or st['row'] not in CLOSE['rows'] or st['area'] not in AREAS or st['k'] not in KSET or not (st['t'] and st['what'] and st['why']): err.append(('close', mk, st['t']))
        err += [('ccard', st['t'], x) for x in st['cards'] if x not in ids] + [('cwy', st['t'], x) for x in st['wy'] if x not in WIDS] + [('ctr', st['t'], x) for x in st['tr'] if x not in TIDS]
        err += [('csrc', st['t'], x) for x in st['src'] if x not in S] + [('ccode', st['t'], x) for x in st['codes'] if x not in GT0c]
    for pi in range(len(cl['ph'])):
        for r in CLOSE['rows']:
            if len([s_ for s_ in cl['steps'] if s_['ph'] == pi and s_['row'] == r]) > (3 if len(cl['ph']) > 2 else 4): err.append(('close cell', mk, pi, r))
err += [('csrc', x) for x in CLOSE['src'] if x not in S] + [('cnote', n[1]) for n in CLOSE['note'] if n[1] not in KSET]
# ---- 第37段：Best Practices の資料と使い方 ----
_bx = [it_[0] for g_ in BPIDX38 for it_ in g_['items']]
err += [('bpidx dup', x_) for x_ in set(_bx) if _bx.count(x_) > 1]
for g_ in BPIDX38:
    if not (g_['g'] and g_['dom'] and g_['n'] >= len(g_['items'])): err.append(('bpidx g', g_['g']))
    for it_ in g_['items']:
        if len(it_) != 4 or not (len(it_[0]) == 3 and it_[1] and it_[2]): err.append(('bpidx', it_[0]))
        err += [('bpidx card', it_[0], c_) for c_ in it_[3] if c_ not in ids]
_bpsrc = [s_ for r_ in BP38['basics'] for s_ in r_[3]] + [s_ for a_ in BP38['acc'] for s_ in a_['src']] + [s_ for f_ in BP38['find'] for r_ in f_['steps'] for s_ in r_[2]] + [s_ for r_ in BP38['tips'] for s_ in r_[2]] + [s_ for u_ in BP38['use'] for s_ in u_['src']]
err += [('bp src', s_) for s_ in _bpsrc if s_ not in S]
err += [('bp k', r_[0][:20]) for r_ in BP38['basics'] + [r2_ for f_ in BP38['find'] for r2_ in f_['steps']] + BP38['tips'] if r_[-2] not in KSET]
err += [('bp acc', a_['n']) for a_ in BP38['acc'] if a_['k'] not in KSET or not (a_['what'] and a_['use'] and a_['where'] and a_['fmt'])]
for u_ in BP38['use']:
    if u_['k'] not in KSET or not u_['do']: err.append(('bp use', u_['id']))
    err += [('bp use card', u_['id'], c_) for c_ in u_['cards'] if c_ not in ids]
    if u_.get('doc') and u_['doc'] not in [d_['id'] for d_ in DOCS]: err.append(('bp use doc', u_['id']))
_trids = [x_['id'] for x_ in TRAIN]
_scall = [x_['id'] for g_ in SCOPE for x_ in g_['items']]
for k_, v_ in TRBP38.items():
    if k_ not in _trids: err.append(('trbp train', k_))
    err += [('trbp id', k_, x_) for x_ in v_ if x_ not in _scall and x_ not in _bx]
err += [('scope ed', k_) for k_ in SCOPEED38 if k_ not in _scall]
# ---- 第38段：スコープ項目の全部の番号とテストスクリプトの流れ ----
_scall = [x_['id'] for g_ in SCOPE for x_ in g_['items']]
err += [('scope dup', x_) for x_ in set(_scall) if _scall.count(x_) > 1]
_sxi = SX39['it']
if len(_sxi) != SX39['priTotal']: err.append(('sx total', len(_sxi)))
for di_, g_ in enumerate(SX39['doms']):
    if not (g_['d'] and g_['g'] and g_['n'] == len(g_['ids'])): err.append(('sx dom', g_['d']))
    err += [('sx dom id', g_['d'], x_) for x_ in g_['ids'] if x_ not in _sxi or di_ not in _sxi[x_]['d']]
for k_, x_ in _sxi.items():
    if not (len(k_) == 3 and x_['en'] and x_['jp'] and x_['d']): err.append(('sx it', k_))
    err += [('sx card', k_, c_) for c_ in x_['c'] if c_ not in ids]
for k_, x_ in SX39['ts'].items():
    if k_ not in _scall or k_ not in _sxi: err.append(('sx ts id', k_))
    if 'h39_' + k_.lower() not in S: err.append(('sx ts src', k_))
    if not (x_['jp'] and x_['aim'] and x_['url'].startswith('https://help.sap.com/') and x_['secs']): err.append(('sx ts', k_))
    for s_ in x_['secs']:
        for r_ in s_['r']:
            if len(r_) != 4 or not r_[0] or r_[3] not in (0, 1): err.append(('sx row', k_, r_[0]))
err += [('sx pub', r_[0]) for r_ in SX39['pubOnly'] if r_[0] in _sxi or not (r_[1] and r_[2])]
if sum(r_[1] for r_ in SX39['pubDom']) < SX39['pubTotal']: err.append(('sx pubdom',))
err += [('trbp sx', k_, x_) for k_, v_ in TRBP38.items() for x_ in v_ if x_ not in _scall and x_ not in _sxi]
used = json.dumps([DEVSRC, DEVT, DEVC, DEVR, DEVB, DEVF, DEVL, DEVD, DEVHOW, DEVI, DEVA, DEVAPICARE, DEVAPI, DEVAUTH, MAP35, STEP35, FN, CO, EXT, BIZ, CALC, DOCS, ENG, SCOPE, BP38, BPIDX38, MIGO, AUTH, SOD, STDSRC, SIMPL, JOBS, STDSRC28, CARDS, FLOWS, OPS, BOOK, PROJ, CAREER, CASES, ORDER, MCQ, WHY, GLOSS, FORMS, TROUBLES, MASTERS, CONFIG, LANES, LAWV, TECH, AREA, CODES, SAPB, ECC, ITB, WHYS, CLOSE, HEAR, GUIDE, ROLES, XISSUES, RACI, RACI_SRC, ED16, EDT16, TRAIN, Y27, SKILLS, LEARN, CHG, NTSRC], ensure_ascii=False) + ' "p39_pnpri" "p39_pnpub" "x8_lock" "x8_lock2" "x8_sm12" "x8_bkp" "x8_bkp2" "x9_dblclk"'
unused = [k for k in list(S6) + list(S7) + list(S8) + list(S9) + list(S10) + list(S11) + list(S12) + list(S13) + list(S14) + list(S15) + list(S16) + list(S17) + list(S18) + list(S19) + list(S21) + list(S22) + list(S23) + list(S24) + list(S25) + list(S26) + list(S27) + list(S28) + list(S29) + list(S30) + list(S31) + list(S32) + list(S33) + list(S34) + list(S35) + list(S36) + list(S37) + list(S38) + list(S39) if '"' + k + '"' not in used]
unused = [k for k in unused if k not in DROP37 + DROP38 and k in S]
if unused: print('UNUSED S6/S7', unused)
if err:
    print('ERRORS', err); sys.exit(1)
# ---- 説明の中の用語のリンク ----
LNOAUTO = {'sapco', 's4', 'confirm', 'settle', 'site', 'law_point', 'it_tables', 'it_erp', 'it_master', 'it_tx', 'it_key', 'it_acl', 'it_sod', 'it_batch', 'it_onprem', 'it_env', 'it_api', 'it_fs', 'it_inv', 'it_acdoca', 'it_tcode', 'dc', 'openitem', 'shime', 'kake', 'bk5', 'pkey', 'testtype', 'trans3', 'ext', 'cutover', 'hyper', 'mig', 'trreq', 'fts', 'bestp', 'activate', 'yoken', 'msg', 'f1', 'f4', 'lr', 'upar', 'cmd', 'gui', 'flp', 'kariharai', 'maeuke', 'law_rev', 'law_ship', 'law_inv', 'law_jsox', 'law_itgc', 'block', 'pay', 'grir', 'bom', 'mrp', 'variant'}
LALIAS = {'伝票': 'doc', '明細': 'doc', 'ヘッダ': 'doc', '転記': 'post', '仕訳': 'dc', '借方': 'dc', '貸方': 'dc', '勘定': 'gl', '資産': 'bk5', '負債': 'bk5', '純資産': 'bk5',
  '試算表': 'tb', '転記キー': 'pkey', '財務諸表': 'it_fs', '貸借対照表': 'it_fs', '損益計算書': 'it_fs', 'ERP': 'it_erp', 'マスタデータ': 'it_master', 'トランザクションデータ': 'it_master',
  'SAP LUW': 'it_tx', '主キー': 'it_key', '伝票番号': 'it_key', '権限': 'it_acl', 'ロール': 'it_acl', '職務分掌': 'it_sod', 'バッチ処理': 'it_batch', 'オンプレミス': 'it_onprem', 'SaaS': 'it_onprem',
  '移送': 'it_env', '本番環境': 'it_env', 'OData': 'it_api', '在庫管理': 'it_inv', 'ユニバーサルジャーナル': 'it_acdoca', 'ACDOCA': 'it_acdoca', 'トランザクションコード': 'it_tcode',
  '消込': 'openitem', '未消込': 'openitem', '締め日': 'shime', '支払サイト': 'shime', '掛け取引': 'kake', '掛け': 'kake', 'SAP Activate': 'activate', '品質ゲート': 'activate', 'Q ゲート': 'activate',
  'バックログ': 'activate', 'スプリント': 'activate', 'Fit-to-Standard': 'fts', 'デルタ要件': 'fts', 'SAP Best Practices': 'bestp', '要件定義': 'yoken', '単体テスト': 'testtype', 'ストリングテスト': 'testtype',
  '統合テスト': 'testtype', 'ユーザー受入テスト': 'testtype', '回帰テスト': 'testtype', '新規導入': 'trans3', 'システムコンバージョン': 'trans3', '選択的データ移行': 'trans3', 'データ移行': 'mig',
  'マイグレーションコックピット': 'mig', '移送依頼': 'trreq', 'カスタマイジング依頼': 'trreq', 'ワークベンチ依頼': 'trreq', 'カットオーバー': 'cutover', 'リハーサル': 'cutover', 'ハイパーケア': 'hyper',
  'クリーンコア': 'ext', 'キーユーザーの拡張': 'ext', 'ステータスバー': 'msg', 'コマンド欄': 'cmd', 'SAP Easy Access': 'gui', 'SAP GUI': 'gui', 'ラウンチパッド': 'flp', 'SAP Fiori ラウンチパッド': 'flp', 'タイル': 'flp',
  'パラメータ ID': 'upar', 'リストレポート': 'lr', 'オブジェクトページ': 'lr', '入力ヘルプ': 'f4', 'バリアント': 'variant', '仮払消費税': 'kariharai', '仮受消費税': 'kariharai', '前受金': 'maeuke', '前払金': 'maeuke',
  '収益認識': 'law_rev', '出荷基準': 'law_ship', '検収基準': 'law_ship', 'インボイス': 'law_inv', '適格請求書': 'law_inv', '下請法': 'law_tori', 'J-SOX': 'law_jsox', 'IT 全般統制': 'law_itgc',
  '支払ブロック': 'block', '許容範囲': 'block', '自動支払': 'pay', 'GR/IR 勘定': 'grir', '部品表': 'bom', 'BOM': 'bom', 'MRP': 'mrp', '与信': 'credit', '移動タイプ': 'mvt', 'BP': 'bp', '棚卸資産': 'hyoka', '固定資産': 'genka', '販売伝票': 'so', '購買伝票': 'po',
  '列ストア': 'colstore', '行ストア': 'colstore', 'デルタストア': 'colstore', 'ディスパッチャ': 'wp', 'ワークプロセス': 'wp', 'データ要素': 'dtel', 'ABAP SQL': 'ddic',
  'CDS ビューエンティティ': 'cds', 'ABAP CDS': 'cds', 'VDM': 'vdm', '消費ビュー': 'vdm', '基本ビュー': 'vdm', '複合ビュー': 'vdm', 'インターフェースビュー': 'vdm',
  'SAP Gateway': 'odata', 'OData サービス': 'odata', 'SAP Web Dispatcher': 'fes', 'RFC 接続先': 'rfc', 'RFC': 'rfc', 'BAPI': 'rfc', 'IDoc': 'idoc', 'ALE': 'idoc',
  'ダンプ': 'dump', 'ベイシス': 'ar_basis', 'Basis': 'ar_basis', 'インフラ': 'ar_infra', 'サイジング': 'ar_infra', 'Quick Sizer': 'ar_infra', 'IMG': 'ar_app', 'ADT': 'rap',
  'Software Update Manager': 'conv', 'Maintenance Planner': 'conv', 'SAP Readiness Check': 'conv', 'SI チェック': 'conv', 'CVI': 'cvi', '延長保守': 'maint', 'メインストリーム保守': 'maint',
  '合計テーブル': 'dmodel', 'インデックステーブル': 'dmodel', 'ジョブ管理': 'fe_os', 'OS': 'fe_os', 'クライアントサーバ': 'fe_cs', '稼働率': 'fe_avail', '冗長化': 'fe_avail', 'MTBF': 'fe_avail', 'MTTR': 'fe_avail',
  'RPO': 'fe_avail', 'RTO': 'fe_avail', 'IaaS': 'fe_cloud', 'PaaS': 'fe_cloud', 'SQL': 'fe_sql', '排他制御': 'fe_lock', 'ロックテーブル': 'fe_lock', 'エンキューサーバ': 'fe_lock', 'SAP のロック': 'fe_lock',
  'バックアップ': 'fe_backup', 'TCP/IP': 'fe_net', 'DNS': 'fe_net', 'HTTP': 'fe_net', 'HTTPS': 'fe_tls', 'TLS': 'fe_tls', 'SNC': 'fe_tls', 'デジタル証明書': 'fe_tls', '証明書': 'fe_tls', '認証': 'fe_auth',
  'シングルサインオン': 'fe_auth', 'Unicode': 'fe_char', '文字コード': 'fe_char', 'EDI': 'fe_if', 'JSON': 'fe_if', 'XML': 'fe_if', 'ウォーターフォール': 'fe_dev', 'アジャイル': 'fe_dev', 'ITIL': 'fe_itsm', 'SLA': 'fe_itsm',
  'インシデント': 'fe_itsm', '変更管理': 'fe_itsm', 'ブラックボックステスト': 'fe_test', 'SAP ECC': 'ecc', 'ECC': 'ecc', 'SAP Cloud ERP': 'edition', 'ビジネスパートナ（BP）': 'cvi'}
LNOAUTO |= {'clf', 'grcons', 'network', 'ewm'}
LALIAS.update({'機能場所': 'techobj', '保全計画': 'mplan', 'WBS 要素': 'wbs', 'プロジェクト定義': 'wbs', '有効予算チェック': 'psbudget', 'EWM': 'ewm', '在庫室管理': 'ewm',
  '棚番': 'ewmbin', '倉庫番号': 'ewmbin', '倉庫タスク': 'ewmwt', 'クラスタイプ': 'clf', 'バッチ決定': 'batch', 'バッチ管理': 'batch', 'シリアル番号': 'serial', '銀行取引明細': 'ebs',
  '紛争ケース': 'dispute', '税コード': 'taxcode', '連結単位': 'grcons', '連結グループ': 'grcons', '会社間の消去': 'icelim', 'アーカイブ': 'archive', 'ILM': 'archive'})
LALIAS.update({k_: v_ for k_, v_ in LALIAS42.items() if k_ not in LALIAS})
LK = {}
for c in CARDS:
    if c['id'] in LNOAUTO: continue
    b = re.split('（', c['name'])[0].strip()
    if len(b) >= 2: LK.setdefault(b, c['id'])
for t, i in LALIAS.items():
    if i in ids: LK[t] = i
    else: err.append(('lalias', t))
LINKS = sorted(LK.items(), key=lambda x: -len(x[0]))
if err:
    print('ERRORS', err); sys.exit(1)
EJ = sorted([[c['en'], c['name'], c['jp'], c['id']] for c in CARDS] + [[e[0], e[1], 'L', e[2]] for e in ENJP], key=lambda r: r[0].lower())

now = datetime.datetime.now(datetime.timezone.utc)
ver = 'erp-' + now.strftime('%Y%m%d%H%M')
data = dict(cats=CATS, cards=CARDS, flows=FLOWS, returns=RETURNS, orderNote=ORDER_NOTE, org=ORG, maps=MAPS, trace=TRACE, tnames=TABLE_NAMES,
            ind=IND, lawv=LAWV, close=CLOSE, course=COURSE, gloss=GLOSS, glx=GLX, gkn=GKNOTE41, glg=GLG, quiz=dict(order=ORDER, mcq=MCQ, pairs=PAIRS, why=WHY),
            field=dict(fg=FG, forms=FORMS, tg=TG, troubles=TROUBLES, wg=WG, whys=WHYS, asis=ASIS, asisNote=ASIS_NOTE, jargon=JARGON, hg=HG, hear=HEAR, hearNote=HEAR_NOTE, gg=GG, guide=GUIDE, xg=XG, xi=XISSUES, xnote=XNOTE, modn=MODN, ron=RON, rok=RO_KEYS, raci=dict(note=RACI_NOTE, cols=RACI_COLS, groups=RACI, sec=RACI_SEC, src=RACI_SRC)), enjp=EJ,
            lanes=LANES, laneNote=LANE_NOTE, masters=MASTERS, config=CONFIG, configNote=CONFIG_NOTE, areas=AREAS, jasrc=JASRC, links=LINKS,
            start=dict(ops=OPS, book=BOOK, proj=PROJ, career=CAREER, tech=TECH, area=AREA, sapb=SAPB, ecc=ECC, itb=ITB, cover=COVER, coops=COOPS, roles=ROLES, who=WHO), cases=CASES, ed=ED16, edt=EDT16, edn=EDN, ednote=EDNOTE, train=TRAIN, trainNote=TRAIN_NOTE, storyNote=STORYNOTE, y27=Y27, sk=dict(roles=DROLES, note=SKNOTE, skills=SKILLS), learn=dict(kinds=LKIND, items=LEARN, note=LNOTE, path=LPATH), chg=dict(items=CHG, note=CHGNOTE, chk=CHGCHK), nt=dict(items=NT, ref=NREF, groups=NGROUPS, tgroups=TGROUPS, note=NTNOTE, src=NTSRC), co=dict(list=CO, note=CONOTE, way=WAY, cmp=CMP), ext=dict(groups=EXT, base=EXTBASE, note=EXTNOTE), std=dict(bp=BP38, sx=SX39, trbp=TRBP38, scope=SCOPE, scopeNote=SCOPENOTE, mig=MIGO, migNote=MIGNOTE, auth=AUTH, authNote=AUTHNOTE, sod=SOD, sodTerm=SODTERM, sodNote=SODNOTE, src=STDSRC, simpl=SIMPL, simplNote=SIMPLNOTE, jobs=JOBS, jobNote=JOBNOTE, src28=STDSRC28), biz=BIZ, calc=CALC, docs=dict(list=DOCS, note=DOCNOTE), eng=dict(groups=ENG, words=WORDS, note=ENGNOTE), src=S, groups=GROUPS, checked=CHECKED, ver=ver)
err_ = [('devsrc', k) for k in DEVSRC if k not in S] + [('devref', k) for k in DEVREF if k not in {c['id'] for c in CARDS}]
if err_: print('ERRORS', err_); sys.exit(1)
data['devsrc'] = DEVSRC; data['devref'] = DEVREF
# 開発の厳選に、索引（Cloudification Repository）から状態・レベル・後継・前の API を入れる
_dx = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'devidx.json'), encoding='utf-8'))
_o, _T, _C = _dx['o'], _dx['t'], _dx['c']
_by = {}
for _i, _r in enumerate(_o): _by.setdefault((_T[_r[1]], _r[0]), _i)
_lv = lambda st: 'A' if 'r' in st else 'B' if ('d' in st or 'b' in st) else 'D' if 'x' in st else 'C'
_kd = lambda r: 'BAPI' if _T[r[1]] == 'FUNC' and r[0].startswith('BAPI_') else _T[r[1]]
_pred = {}
for _i, _r in enumerate(_o):
    for _s in (_r[4] if len(_r) > 4 else []):
        if isinstance(_s, int): _pred.setdefault(_s, []).append(_i)
_ids = {c['id'] for c in CARDS}
_SEC = [('tbl', DEVT, ['TABL']), ('cds', DEVC, ['CDS_STOB']), ('rap', DEVR, ['BDEF']), ('bapi', DEVB, ['FUNC']), ('fm', DEVF, ['FUNC']), ('cls', DEVL, ['CLAS', 'INTF']), ('badi', DEVD, ['BADI_DEF'])]
_err, _out, _seen = [], {}, set()
for _sk, _L, _ty in _SEC:
    _gs = []
    for _g in _L:
        _its = []
        for _x in _g['items']:
            _ix = next((_by[(t_, _x['n'])] for t_ in _ty if (t_, _x['n']) in _by), None)
            if (_sk, _x['n']) in _seen: _err.append(('devdup', _sk, _x['n']))
            _seen.add((_sk, _x['n']))
            if _x.get('miss'):
                if _ix is not None: _err.append(('devmiss_but_found', _x['n']))
                _y = dict(n=_x['n'], k=_x.get('t', _ty[0]), miss=True, s='', lv='', su=[], pred=[], cn='', lb=0, f=-1, c='', fg='')
            else:
                if _ix is None: _err.append(('devnotfound', _sk, _x['n'])); continue
                _r = _o[_ix]
                _su = [[_o[q][0], _lv(_o[q][3]), _kd(_o[q])] if isinstance(q, int) else [q[0], '', q[1]] for q in (_r[4] if len(_r) > 4 else [])]
                _pr = sorted(_pred.get(_ix, []), key=lambda q: (0 if _T[_o[q][1]] == 'TABL' else 1 if _o[q][0].startswith('BAPI_') else 2, _o[q][0]))
                _f = _r[7] if len(_r) > 7 else (0 if any(c in _r[3] for c in 'rdns') else -1)
                _y = dict(n=_x['n'], k=_kd(_r), s=_r[3], lv=_lv(_r[3]), su=_su, pred=[[_o[q][0], _lv(_o[q][3]), _kd(_o[q])] for q in _pr[:12]], cn=_r[5] if len(_r) > 5 else '', lb=_r[6] if len(_r) > 6 else 0, f=_f, c=_C[_r[2]], fg=_r[8] if len(_r) > 8 else '')
            for k_ in ('jp', 'what', 'care', 'cards', 'src', 'in'):
                if k_ in _x: _y[k_] = _x[k_]
            if _sk == 'tbl' and not _x.get('jp'): _err.append(('devjp', _x['n']))
            if _sk != 'tbl' and not _x.get('what'): _err.append(('devwhat', _x['n']))
            _err += [('devcard', _x['n'], c) for c in _x.get('cards', []) if c not in _ids] + [('devsrc', _x['n'], c) for c in _x.get('src', []) if c not in S] + [('devk', _x['n'], r_[1]) for r_ in _x.get('care', []) if r_[1] not in KSET]
            _its.append(_y)
        _gs.append(dict(g=_g['g'], items=_its))
    _out[_sk] = _gs
if set(DEVNOTE) != {k for k, _, _ in _SEC} or set(DEVNOTE33) != {'how', 'idoc', 'atc'} or set(DEVNOTE34) != {'api', 'auth'} or set(DEVNOTE35) != {'map', 'step'}: _err.append(('devnote',))
# 第35段：中身・地図・手順の確かめ
_aobj35 = {x_['obj'] for g_ in AUTH for x_ in g_['items']}
_nm = lambda L: {x_['n'] for g_ in L for x_ in g_['items']}
_N35 = dict(tbl=_nm(DEVT), cds=_nm(DEVC), rap=_nm(DEVR), api=_nm(DEVAPI), bapi=_nm(DEVB), badi=_nm(DEVD))
_tcs = {r[0] for r in CODES}
for n_, I_ in CDSIN35.items():
    if not (I_['nm'].upper() == n_ and I_['src'] and I_['fk'] in KSET): _err.append(('cdsin', n_))
    _err += [('cdsinsrc', n_, c) for c in I_['src'] if c not in S] + [('cdsinrel', n_, r_) for r_ in I_['rel'] if r_ not in _N35['cds']] + [('cdsink', n_) for r_ in I_['care'] if r_[1] not in KSET]
    _err += [('cdsintb', n_, t_) for t_ in I_['tb'] if (('TABL', t_) not in _by)] + [('cdsinf', n_, r_[0]) for r_ in I_['f'] if len(r_) != 3 or not r_[1]]
for n_, E_ in APIENT35.items():
    if not (E_['e'] and E_['src']): _err.append(('apient', n_))
    _err += [('apientsrc', n_, c) for c in E_['src'] if c not in S] + [('apientcds', n_, c) for c in E_['cds'] if c not in _N35['cds']]
_mid = [m_['id'] for m_ in MAP35]
if len(set(_mid)) != len(_mid): _err.append(('mapdup',))
for m_ in MAP35:
    for k_ in ('tbl', 'cds', 'rap', 'api', 'bapi', 'badi'):
        _err += [('map', m_['id'], k_, v_) for v_ in m_[k_] if v_ not in _N35[k_]]
    _err += [('mapidoc', m_['id'], v_) for v_ in m_['idoc'] if not any(gg['g'].startswith(v_[1]) and any(xx['n'] == v_[0] for xx in gg['items']) for gg in DEVI)]
    _err += [('mapau', m_['id'], v_) for v_ in m_['au'] if v_ not in _aobj35] + [('maptc', m_['id'], v_) for v_ in m_['tc'] if v_ not in _tcs] + [('mapcard', m_['id'], c) for c in m_['cards'] if c not in _ids]
    _err += [('mapnx', m_['id'], v_) for v_ in m_['nx'] if v_ not in _mid] + [('mapsrc', m_['id'], c) for c in m_['src'] if c not in S] + [('mapk', m_['id']) for r_ in m_['how'] if r_[1] not in KSET]
    if m_['how'] and not m_['src']: _err.append(('mapnosrc', m_['id']))
_err += [('flow', i_) for f_ in FLOWS35 for i_ in f_[1] if i_ not in _mid]
_cd36 = {r[0] for r in CODES36}
_err += [('code36dup', c) for c in _cd36 if sum(1 for r in CODES if r[0] == c) != 1]
_err += [('mapnxself', m_['id']) for m_ in MAP35 if m_['id'] in m_['nx']]
for g_ in STEP35:
    for x_ in g_['steps']:
        if not (x_['t'] and x_['d'] and x_['src']) or x_['k'] not in KSET: _err.append(('step', x_['t']))
        _err += [('stepsrc', x_['t'], c) for c in x_['src'] if c not in S] + [('stepcard', x_['t'], c) for c in x_['cards'] if c not in _ids]
    _err += [('stepk', g_['id']) for r_ in g_['care'] if r_[1] not in KSET] + [('stepsrc', g_['id'], c) for c in g_['src'] if c not in S]
    if g_['care'] and not g_['src'] and any(r_[1] != 'k3' for r_ in g_['care']): _err.append(('stepnosrc', g_['id']))
_aobj = {x_['obj'] for g_ in AUTH for x_ in g_['items']}
_seenapi = set()
_err += [('devapicare', r_[0][:20]) for r_ in DEVAPICARE['care'] if r_[1] not in KSET] + [('devapisrc', c) for c in DEVAPICARE['src'] if c not in S]
for _g in DEVAPI:
    _g.setdefault('csrc', [])
    _err += [('devapigk', _g['g']) for r_ in _g['care'] if r_[1] not in KSET] + [('devapigsrc', c) for c in _g['csrc'] if c not in S]
    for _x in _g['items']:
        if _x['n'] in _seenapi: _err.append(('devapidup', _x['n']))
        _seenapi.add(_x['n'])
        if not (_x['n'] and _x['t'] in ('OData V2', 'OData V4', 'OData', 'SOAP') and _x['what'] and _x['src'] and _x['cards']): _err.append(('devapi', _x['n']))
        _err += [('devapicard', _x['n'], c) for c in _x['cards'] if c not in _ids] + [('devapisrc', _x['n'], c) for c in _x['src'] if c not in S]
        _err += [('devapik', _x['n'], r_[1]) for r_ in _x['care'] if r_[1] not in KSET] + [('devapiau', _x['n'], o) for o in _x['au'] if o not in _aobj]
_out['api'] = DEVAPI
for _st in DEVAUTH['steps']:
    if not (_st['t'] and _st['d']) or _st['k'] not in KSET: _err.append(('devauth', _st['t']))
    _err += [('devauthcard', _st['t'], c) for c in _st['cards'] if c not in _ids] + [('devauthsrc', _st['t'], c) for c in _st['src'] if c not in S]
_err += [('devauthk', r_[0][:20]) for r_ in DEVAUTH['care'] if r_[1] not in KSET] + [('devauthsrc', c) for c in DEVAUTH['src'] if c not in S]
for g_ in AUTH:
    for x_ in g_['items']:
        _ix = _by.get(('SUSO', x_['obj'])); x_['st'] = _o[_ix][3] if _ix is not None else ''
for _st in DEVHOW['steps']:
    if _st['lv'] not in ('', 'A', 'B', 'C', 'D') or _st['k'] not in KSET or not (_st['t'] and _st['d']): _err.append(('devhow', _st['t']))
    _err += [('devhowcard', _st['t'], c) for c in _st['cards'] if c not in _ids] + [('devhowsrc', _st['t'], c) for c in _st['src'] if c not in S]
for _r in DEVHOW['rows']:
    if not (_r['n'] and (_r['ku'] or _r['dev'] or _r['cl'] or _r['sb']) and _r['src']): _err.append(('devhowrow', _r['n']))
    _err += [('devhowsrc', _r['n'], c) for c in _r['src'] if c not in S]
_err += [('devhowk', r_[0][:20]) for r_ in DEVHOW['care'] if r_[1] not in KSET] + [('devhowsrc', c) for c in DEVHOW['src'] if c not in S]
for _sk, _L in (('idoc', DEVI), ('atc', DEVA)):
    for _g in _L:
        for _x in _g['items']:
            if not (_x['n'] and _x['t'] and _x['what'] and _x['src'] and _x['cards']): _err.append(('devx', _sk, _x['n']))
            _err += [('devxcard', _x['n'], c) for c in _x['cards'] if c not in _ids] + [('devxsrc', _x['n'], c) for c in _x['src'] if c not in S] + [('devxk', _x['n'], r_[1]) for r_ in _x['care'] if r_[1] not in KSET]
    _out[_sk] = _L
if _err: print('ERRORS', _err); sys.exit(1)
data['devc'] = _out; data['devnote'] = dict(DEVNOTE, **DEVNOTE33, **DEVNOTE34, **DEVNOTE35); data['devmap'] = MAP35; data['devflow'] = FLOWS35; data['devstep'] = STEP35; data['devhow'] = DEVHOW; data['devapicare'] = DEVAPICARE; data['devauth'] = DEVAUTH
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
assert tpl.count('__DATA__') == 1
import theme
tpl = theme.apply(tpl)
html = tpl.replace('__DATA__', js)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)
sw = open(os.path.join(here, 'sw.template.js'), encoding='utf-8').read().replace('__V__', ver)
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
man = {"name": "ERPコンサルタント学習ツール for SAP S/4HANA®", "short_name": "ERP学習", "description": "SAP S/4HANA® 2025（オンプレミス）向けの非公式の学習ツール",
       "start_url": "./", "scope": "./", "display": "standalone", "background_color": "#f4f2ed", "theme_color": "#14263d", "lang": "ja",
       "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                 {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                 {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1))
# 開発オブジェクトの索引（SAP Cloudification Repository、Apache License 2.0）は、開いたときだけ読むので別のファイルにする
os.makedirs(os.path.join(OUT, 'api'), exist_ok=True)
shutil.copy(os.path.join(here, 'devidx.json'), os.path.join(OUT, 'api', 'objects.json'))
shutil.copy(os.path.join(here, 'LICENSE-cloudification.txt'), os.path.join(OUT, 'api', 'LICENSE.txt'))
print('built', ver, len(html), 'bytes;', len(CARDS), 'cards,', len(MCQ), 'mcq,', sum(len(p['s']) for p in PAIRS), 'pair items,', len(ORDER), 'order,', len(GLOSS), 'gloss,', len(CODES), 'codes,', len(MASTERS), 'masters,', len(CONFIG), 'config,', len(FORMS), 'forms,', len(TROUBLES), 'troubles,', len(EJ), 'enjp')
