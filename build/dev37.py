# 第36段：つながりの地図に足す業務（固定資産・原価センタ・部品表・プロジェクト・品質通知）
MAP37 = [
 dict(id='fa', t='固定資産（資産の取得）', cards=['aa', 'genka'], nx=['acdoc'], tbl=['ACDOCA'], cds=['I_FIXEDASSET'], rap=[], api=[], bapi=['BAPI_FIXEDASSET_CREATE1'], badi=[], idoc=[], au=[], tc=['AFAB'],
      how=[['購買発注の明細で資産に勘定設定すると、最初の入庫か請求書の受取までは、資産を変えられる。', 'k1'],
           ['評価する入庫では、購買発注にもとづく金額が、固定資産に資産計上される。', 'k1'],
           ['投資のプロジェクトでは、CO の指図か WBS 要素を勘定設定に入れ、定期的に資産会計へ決済する。', 'k1']],
      src=['h37_faint', 'h37_capinv']),
 dict(id='cc', t='原価センタ（原価の勘定設定）', cards=['costctr'], nx=['acdoc'], tbl=['CSKS', 'ACDOCA'], cds=['I_COSTCENTER'], rap=['I_COSTCENTERTP_2'], api=[], bapi=['BAPI_COSTCENTER_CREATEMULTIPLE', 'BAPI_COSTCENTER_GETDETAIL1'], badi=[], idoc=[], au=[], tc=[],
      how=[['購買発注の明細を原価センタに勘定設定すると、評価する入庫を転記できる（勘定設定のカテゴリが原価センタ・資産・プロジェクトなどの明細）。', 'k1'],
           ['指図や WBS 要素の原価は、決済で原価センタなどへ最後に配分できる。', 'k1']],
      src=['h37_aa', 'h37_wbs']),
 dict(id='bom', t='部品表（BOM）', cards=['bom', 'prodord'], nx=['mrp', 'prodord'], tbl=[], cds=[], rap=['I_BILLOFMATERIALTP_2'], api=['API_BILL_OF_MATERIAL_SRV'], bapi=[], badi=[], idoc=[], au=[], tc=['CS01', 'CS02'],
      how=[['計画手配を作ると、部品表を展開し、部品表の明細を構成品目として計画手配にコピーする。', 'k1'],
           ['製造指図では、部品表の代替を選ぶ。製造バージョンに作業手順があれば、それも指図にコピーされる。製造指図は、計画手配の変換で自動でも作られる。', 'k1']],
      src=['h37_plo', 'h37_bomalt', 'h37_prodord', 'h34_bom']),
 dict(id='proj', t='プロジェクト（WBS 要素）', cards=['wbs', 'psbudget'], nx=['fa', 'cc'], tbl=['ACDOCA'], cds=[], rap=['I_ENTERPRISEPROJECTTP_3'], api=[], bapi=['BAPI_PROJECT_MAINTAIN'], badi=[], idoc=[], au=[], tc=['CJ20N'],
      how=[['購買の明細をプロジェクト（WBS 要素）に勘定設定できる（勘定設定のカテゴリのプロジェクト）。', 'k1'],
           ['指図や WBS 要素の原価は、決済で、原価センタ・プロジェクト・固定資産・G/L 勘定などへ最後に配分する。', 'k1'],
           ['投資のプロジェクトは、主な勘定設定の対象として、定期的に資産会計へ決済する。', 'k1']],
      src=['h37_aa', 'h37_wbs', 'h37_capinv']),
 dict(id='qn', t='品質通知', cards=['qminsp'], nx=[], tbl=[], cds=['I_QLTYNOTIFICATION'], rap=['I_QLTYNOTIFICATIONTP'], api=[], bapi=['BAPI_QUALNOT_CREATE'], badi=[], idoc=[], au=[], tc=['QA11'],
      how=[['お客さまの苦情や検査の結果から品質通知を作り、カタログのコードで不良・原因・作業を記録する。不良は、バッチ・検査ロット・製造指図などにひもづける。', 'k1'],
           ['検査で記録した不良（通知タイプ F2）は、手で、または自動で品質通知（Q2）にできる。品質通知から、検査ロットの使用決定（QA11）の記録へ進める。', 'k1']],
      src=['h37_qn', 'h37_qnret']),
]
MAPNX37 = {'po': ['fa', 'cc', 'proj'], 'mat': ['bom'], 'insp': ['qn']}
FLOWS37 = [['資産と原価', ['po', 'gr', 'fa', 'cc', 'proj', 'acdoc']], ['作るものの元', ['bom', 'mrp', 'prodord', 'insp', 'qn']]]
