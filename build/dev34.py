# 第33段：OData・API と権限オブジェクトの解説つきの厳選
DEVNOTE34 = {
  'api': 'S/4HANA とほかのシステムをつなぐときに使う、SAP の標準の API（OData・SOAP）です。何ができるか、注意、要る権限を、SAP ヘルプ（S/4HANA 2025）と公開の KBA にもとづいて書きます。索引の「OData」（Cloudification Repository）は画面などのためのサービスで、ここの API とは別のものです。',
  'auth': '権限を作るとき・足りない権限をさがすときの手順と、権限オブジェクトの一覧です。一覧の名前を押すと、項目と説明（現場 → 権限）に進みます。状態は、開発の索引（S/4HANA 2025 のオンプレミスのデータ）での状態です。',
}

# API をはじめに知っておくこと（[文, 確度]・出典）
DEVAPICARE = dict(care=[
  ['OData の API は同期で呼ぶ（その場で結果が返る）。SOAP の API はメッセージで送り、送った側には受けとったという知らせが返る。B2B では、結果を別の応答のメッセージで返すことが多い。', 'k1'],
  ['オンプレミスでは、使う前にサービスを有効にする。OData V2 は /IWFND/MAINT_SERVICE、OData V4 はサービスグループを /IWFND/V4_ADMIN で公開する。', 'k1'],
  ['呼ぶユーザーには、サービスを使う権限（S_SERVICE）と、業務の権限オブジェクト（例：購買依頼なら M_BANF_BSA など）の両方が要る。', 'k1'],
  ['URL の形：OData V2 は /sap/opu/odata/sap/サービス名/、OData V4 は /sap/opu/odata4/sap/サービス名/srvd_a2x/sap/名前/版/。', 'k1'],
  ['非推奨（Deprecated）になった API には、後継の API が示される。SAP は非推奨にしてから少なくとも12か月は残し、そのあと使えなくする（Decommissioned）。リリースされた CDS ビューも、同じく12か月が目安。', 'k1'],
  ['API の資料（SAP ヘルプ）は英語だけ。項目や操作は、SAP Business Accelerator Hub（api.sap.com）でも見られる（サンドボックスで試すには API キーが要る）。', 'k1'],
  ['Public の S/4HANA では、通信の取り決め（Communication Arrangement）で API を使えるようにする。', 'k2'],
], src=['h34_apiroot', 'h34_fioimpl', 'h34_v4grp', 'h34_srvsv', 'h34_pov4', 'h34_plnord', 'h34_podep', 'h34_cdslife', 'd25_hub', 'h35_actv2'])

def A(n, t, what, cards, src, care=(), tags=(), au=(), v='', p=''):
    return dict(n=n, t=t, what=what, cards=list(cards), src=list(src), care=[list(c) for c in care], tags=list(tags), au=list(au), v=v, p=p, lv='')

DEVAPI = [
 dict(g='購買', care=[], items=[
  A('API_PURCHASEREQ_PROCESS_SRV', 'OData V2', '購買依頼を登録・変更・読む。チェックだけをする操作（Validate）や、購買で使えるようにする操作（EnableForPurchasing）もある。',
    ['pr'], ['h34_prv2', 'h34_props', 'h34_prnew23', 'h34_prv4'],
    care=[['1つの変更のまとまり（change set）で更新できる購買依頼は1つだけ。いくつも更新するときは、change set を分ける。', 'k1'],
          ['明細を消すときは、DELETE ではなく PATCH で削除の印（IsDeleted）をつける（資料の例）。', 'k1'],
          ['資料では、標準の伝票タイプ NB・NBS などが対象。自社の伝票タイプで使う前に確かめる。', 'k1'],
          ['エラーを AIF（Application Interface Framework）で見られるようにする設定がある（/AIF/ERR で見る）。', 'k1'],
          ['S/4HANA 2023 の新機能の資料には、2024 で非推奨にする予定と書かれていた。OData V4 の版（api_purchaserequisition_2）もあるので、使う版の資料で状態を確かめる。', 'k1']],
    tags=['登録', '変更', '読む'], au=['M_BANF_BSA', 'M_BANF_EKG', 'M_BANF_EKO', 'M_BANF_WRK']),
  A('API_PURCHASEORDER_PROCESS_SRV', 'OData V2', '購買発注を登録・変更・読む。S/4HANA 2025 の資料では非推奨（Deprecated）で、後継は OData V4 の API_PURCHASEORDER_2。',
    ['po', 'sto'], ['h34_podep', 'k25_po', 'k25_posto'],
    care=[['この非推奨は、V2 と V4 の両方がある Private などで関係する（資料の注）。新しく作るつなぎは、V4 で考える。', 'k1'],
          ['V2 と V4 では、項目や操作にちがいがある。', 'k1'],
          ['在庫転送オーダー（STO）は、この API で思いどおりに作れないことがある。', 'k1']],
    tags=['非推奨', '登録', '変更', '読む']),
  A('API_PURCHASEORDER_2', 'OData V4', '購買発注を登録・変更・読む。API_PURCHASEORDER_PROCESS_SRV（V2）の後継。',
    ['po'], ['h34_pov4', 'h34_podep'],
    care=[['一度に読める件数には上限がある。資料には、$top で 5000 件まで広げる例がある。', 'k1']],
    tags=['後継', '登録', '変更', '読む'], p='/sap/opu/odata4/sap/api_purchaseorder_2/srvd_a2x/sap/purchaseorder/0001/'),
  A('API_PURCHASECONTRACT_PROCESS_SRV', 'OData V2', '購買契約を登録・変更・読む。承認・却下・承認の取り下げの操作もある。',
    ['contract', 'relstr'], ['h34_pcops'], tags=['登録', '変更', '承認'], v='0002'),
  A('API_SCHED_AGRMT_PROCESS_SRV', 'OData V2', '分納契約を扱う。ヘッダや明細のリリース（HeaderRelease・ItemRelease）と、承認の取り下げの操作がある。',
    ['schagr', 'relstr'], ['h34_saops'], tags=['リリース', '承認']),
  A('API_INFORECORD_PROCESS_SRV', 'OData V2', '購買情報（購買情報レコード）と、その条件（価格）を扱う。',
    ['inforec', 'condtype'], ['h34_pir']),
  A('API_SUPPLIERINVOICE_PROCESS_SRV', 'OData V2', '仕入先の請求書を登録する。購買発注・入出庫・サービスの確認を参照でき、G/L の明細と品目の明細、一回限りの仕入先も扱える。',
    ['iv', 'ap'], ['k25_siv1', 'k25_siv'],
    care=[['中で BAPI_INCOMINGINVOICE_CREATE を呼ぶ。送るデータにない利益センタなどは、自動では入らない（標準の設計）。', 'k1']], tags=['登録']),
 ]),
 dict(g='在庫・入荷', care=[], items=[
  A('API_MATERIAL_DOCUMENT_SRV', 'OData V2', '入出庫（入出庫伝票）を転記・読む。例：製造指図への構成品の出庫（移動タイプ 261）。',
    ['matdoc', 'mvt', 'gi261'], ['k25_matdoc'],
    care=[['移動タイプごとに、要る項目（指図・原価センタなど）がちがう。', 'k3']], tags=['転記', '読む']),
  A('API_MATERIAL_STOCK_SRV', 'OData V2', '品目の在庫の数量を読む。',
    ['it_inv', 'stocktype'], ['h34_stock'], tags=['読む']),
  A('API_RESERVATION_DOCUMENT_SRV', 'OData V2', '予約（出庫の予約）を読む・登録・変更・削除する。',
    ['resv'], ['h34_resv'], tags=['登録', '変更', '読む', '削除']),
  A('API_PHYSICAL_INVENTORY_DOC_SRV', 'OData V2', '実地棚卸の伝票を作り、棚卸の数を入れ、差異を転記する（PostDifferences）。明細ごとに再棚卸もできる（InitiateRecountOnItem）。',
    ['physinv', 'tana'], ['h34_pidoc'], tags=['登録', '転記']),
  A('API_INBOUND_DELIVERY_SRV', 'OData V2', '入荷伝票を扱う。棚入れの数を入れる操作（PutawayOneItem・PutawayAllItems）などがある。',
    ['inbdlv', 'gr'], ['h34_inbdlv'], v='2'),
 ]),
 dict(g='販売', care=[['販売伝票の承認を外のシステムでするときは、受注・見積・返品・クレジットメモ依頼・販売の契約の API で、承認の依頼をリリース・却下する。担当者への差し戻しは、API ではできない。', 'k1']], csrc=['h34_slsappr'], items=[
  A('API_SALES_INQUIRY_SRV', 'OData V2', '引合を読む（読むだけ）。', ['inq'], ['h34_inq'], tags=['読む']),
  A('API_SALES_QUOTATION_SRV', 'OData V2', '見積（販売）を扱う。', ['quot'], ['h34_quot', 'h34_slsappr']),
  A('API_SALES_ORDER_SRV', 'OData V2', '受注を登録・変更・読む（OData V2）。Public には OData V4 の API_SALESORDER もある。',
    ['so'], ['a25_so', 'k25_sov4p', 'k25_sov4', 'h34_slsappr'],
    care=[['オンプレミス・Private で V4 の版を使えるかは、版ごとに確かめる。', 'k1']], tags=['登録', '変更', '読む']),
  A('API_SALES_ORDER_SIMULATION_SRV', 'OData V2', '受注を保存せずに、価格・利用可能在庫確認（ATP）・与信のチェックを試す（POST で送る）。',
    ['so', 'condtype', 'atp', 'credit'], ['h34_sosim'],
    care=[['資料の例では、POST のヘッダに CSRF トークン（X-CSRF-Token）を入れる。先に GET でトークンを取ってから送る。', 'k2']], tags=['試す']),
  A('API_SALES_CONTRACT_SRV', 'OData V2', '販売の契約（数量契約・金額契約）を扱う。', ['scontract'], ['h34_scon', 'h34_slsappr']),
  A('API_CUSTOMER_RETURN_SRV', 'OData V2', '返品受注を扱う。外のシステムでの承認の結果で、承認の依頼をリリース・却下できる。', ['ret'], ['h34_slsappr']),
  A('API_CREDIT_MEMO_REQUEST_SRV', 'OData V2', 'クレジットメモ依頼を扱う。外のシステムでの承認の結果で、承認の依頼をリリース・却下できる。', ['cm'], ['h34_slsappr']),
  A('API_DEBIT_MEMO_REQUEST_SRV', 'OData V2', 'デビットメモ依頼（追加の請求のもとになる伝票）を扱う。', ['bill'], ['h34_dmr']),
  A('API_OUTBOUND_DELIVERY_SRV', 'OData V2', '出荷伝票を読み書きする（版 0002）。',
    ['dlv', 'pgi'], ['a25_dlv'],
    care=[['出庫転記のあとは、請求と会計の伝票がつながる。API で直すときは伝票フローを確かめる。', 'k3']], tags=['登録', '変更', '読む'], v='0002'),
  A('API_BILLING_DOCUMENT_SRV', 'OData V2', '請求伝票（A_BillingDocument・A_BillingDocumentItem）を読む・取り消す・PDF を取る。',
    ['bill', 'billcan'], ['a25_bill', 'k25_billread', 'k25_billtop', 'k25_billcan'],
    care=[['全部の明細を一度に読むと、実行時のエラーになることがある。$top で件数を区切る。', 'k1'],
          ['取り消すときは、先に読んで ETag を取る（ないと Precondition required）。', 'k1']], tags=['読む', '取消']),
 ]),
 dict(g='マスタ', care=[], items=[
  A('API_BUSINESS_PARTNER', 'OData V2', 'BP と、その得意先・仕入先のデータを読み書きする。',
    ['bp', 'bprole', 'cvi'], ['a25_bp', 'd25_hub'],
    care=[['得意先と仕入先は BP のロールで持つ。API で作る前に、BP のロールと CVI の決まりを確かめる。', 'k3']], tags=['登録', '変更', '読む']),
  A('API_PRODUCT_SRV', 'OData V2', '品目マスタ（A_Product）を読み書きする。OData V4 の版（API_PRODUCT）もある。',
    ['mat'], ['k25_prodpg', 'k25_prodcs', 'k25_prodv4', 'k25_prod404', 'h34_prodapi'],
    care=[['一度に読める件数は、既定のページングで区切られる。', 'k1'],
          ['1つの変更のまとまり（change set）で、複数の品目を処理できない。', 'k1'],
          ['V4 の API_PRODUCT では、内部の採番が使えない。', 'k1'],
          ['まだない品目を読むと 404 になる。', 'k1'],
          ['たくさんの品目をまとめて配るときは、SOAP の ProductMDMBulkReplicateRequest_In もある。', 'k1']], tags=['登録', '変更', '読む']),
  A('API_SALESORGANIZATION_SRV', 'OData V2', '販売組織のデータを扱う。', ['sorg'], ['h34_sorg']),
  A('API_BILL_OF_MATERIAL_SRV', 'OData V2', '品目の部品表（BOM）と明細を扱う。BOM や明細の登録は $batch で送る。', ['bom'], ['h34_bom'], v='2'),
 ]),
 dict(g='会計', care=[], items=[
  A('API_JOURNALENTRYITEMBASIC_SRV', 'OData V2', '仕訳の明細を、会社コード・原価センタ・利益センタなどの情報といっしょに読む。',
    ['acdoc'], ['h34_jeitem', 'h34_glapi'], tags=['読む']),
  A('JournalEntryCreateRequestConfirmation_In', 'SOAP', '仕訳（会計伝票）を転記する。', ['acdoc', 'dc'], ['h34_glapi'], tags=['転記']),
  A('JournalEntryBulkClearingRequest_In', 'SOAP', '未消込明細をまとめて消し込む（メッセージで送る）。', ['openitem'], ['h34_glapi'], tags=['消込']),
 ]),
 dict(g='生産・品質', care=[], items=[
  A('API_PRODUCTION_ORDER_2_SRV', 'OData V2', '製造指図を登録・変更・読む。計画手配から変換する操作（ConvertPlannedOrder）や、リリース（ReleaseOrder）もある。',
    ['prodord', 'plnord'], ['h34_prodord'], tags=['登録', '変更', 'リリース']),
  A('API_PROD_ORDER_CONFIRMATION_2_SRV', 'OData V2', '製造指図の確認（作業の実績）を扱う。作業の時間の確認と、時刻のイベント（始めた・終えたなど）の確認がある。',
    ['confirm', 'prodord'], ['h34_pconf'], tags=['確認']),
  A('API_PLANNED_ORDERS', 'OData V2', '計画手配を登録・変更し、日程計画をする。OData V4 の版（api_plannedorder）もある。',
    ['plnord'], ['h34_plnord'], tags=['登録', '変更']),
  A('API_INSPECTIONLOT_SRV', 'OData V2', '品質検査ロットと、検査の作業・結果を扱う。', ['qminsp'], ['h34_insp']),
 ]),
 dict(g='保全', care=[], items=[
  A('API_EQUIPMENT', 'OData', '設備（技術オブジェクト）を扱う。', ['techobj'], ['h34_equi', 'h34_pmapi']),
  A('API_FUNCTIONALLOCATION', 'OData', '機能場所を扱う。', ['techobj'], ['h34_pmapi']),
  A('API_MAINTNOTIFICATION', 'OData', '保全通知を扱う。', ['pmnotif'], ['h34_pmapi']),
  A('API_MAINTENANCEORDER', 'OData V2', '保全指図を扱う。', ['pmorder'], ['h34_pmapi']),
  A('API_MAINTENANCEPLAN', 'OData', '保全計画を扱う。', ['mplan'], ['h34_pmapi']),
  A('API_MEASUREMENTDOCUMENT', 'OData', '測定伝票（測定点で計った値）を扱う。', ['techobj', 'mplan'], ['h34_pmapi']),
 ]),
]

# 権限：作るとき・さがすときの手順
DEVAUTH = dict(steps=[
  dict(t='ロールの初期値：SU22 と SU24', d='SAP が出す初期値は SU22、会社で直す初期値は SU24 で保守する。初期値の状態が「はい」の権限オブジェクトは、プロファイルジェネレータ（PFCG）でロールに入る。アップグレードのあとは SU25 で見直す。', k='k1', cards=['it_acl'], src=['h34_fioup', 'h15_su24'], codes=['SU22', 'SU24', 'SU25', 'PFCG']),
  dict(t='ロールを作る：見本から始めない', d='本番のロールは、SAP の見本のロールをそのまま使わず、SU22 の初期値から新しく作る。値が * のところは、1つずつ確かめる。', k='k1', cards=['it_acl', 'it_sod'], src=['h34_demorole'], codes=['PFCG']),
  dict(t='足りない権限をさがす：SU53 とトレース', d='まず SU53 で、直前に失敗した権限チェックを見る。わからないときは、ST01 や STAUTHTRACE で権限チェックを記録する。', k='k1', cards=['it_acl'], src=['h34_trouble', 'l15_auth', 'h15_trace'], codes=['SU53', 'ST01', 'STAUTHTRACE']),
  dict(t='データが少ないとき：CDS のアクセス制御', d='CDS ビュー（と、その上の Fiori アプリや API）では、アクセス制御で権限のないデータが何も言わずに外される。エラーにならず、SU53 にも出ない。トレースでも成功だけが見えることがある。', k='k1', cards=['cds', 'it_acl'], src=['h34_nodata', 'a34_authchk'], codes=[]),
  dict(t='OData と API：S_SERVICE', d='OData のサービスを呼ぶには、S_SERVICE（サービスの名前 SRV_NAME と種類 SRV_TYPE）が要る。そのうえで、業務の権限オブジェクトも調べられる。', k='k1', cards=['odata'], src=['h34_srvsv', 'h34_prv2'], codes=[]),
  dict(t='RFC：S_RFC', d='RFC で呼ばれる関数は、S_RFC で調べる（RFC_TYPE：関数グループ FUGR か関数 FUNC、RFC_NAME：その名前、ACTVT：16 は実行）。', k='k1', cards=['rfc'], src=['h34_rfc'], codes=[]),
  dict(t='自社のプログラム：AUTHORITY-CHECK', d='アドオンでは AUTHORITY-CHECK OBJECT で権限を調べ、sy-subrc を見る。0 は成功、4 は権限はあるが値が合わない、12 はその権限オブジェクトの権限がない。', k='k1', cards=['it_acl'], src=['a34_authchk'], codes=[]),
  dict(t='更新タスクの中では調べられない', d='更新タスク（update task）の中では、AUTHORITY-CHECK は調べずに sy-subrc を 0 にする。権限は、更新を呼ぶ前に調べる。', k='k1', cards=['it_acl'], src=['a34_authchk'], codes=[]),
], care=[
  ['AUTHORITY-CHECK の FOR USER は、ほかのユーザーの権限を調べる。権限の多いユーザーを指定すると、チェックをすり抜けられてしまうので、外から渡されたユーザー名は使わない。', 'k1'],
  ['ABAP SQL で読むときは、クラス CL_AUTH_OBJECTS_TO_SQL で、権限から WHERE の条件を作れる（SELECT のループで1件ずつ調べなくてすむ）。', 'k1'],
  ['AS ABAP（BC）と人事（HR）の権限オブジェクトは、チェックの印を「調べない」にできない。', 'k1'],
  ['権限を調べるコードを入れなければ、その処理には権限の制限がかからない。アドオンのレビューで確かめる。', 'k3'],
], src=['a34_authchk'])

AUTHNOTE34 = '権限オブジェクトの名前と項目は、SAP ヘルプ（S/4HANA 2025 と、古い版の資料）にもとづきます。確度が「標準の場合」のものは、項目を SU21 で確かめてください。S/4HANA でトランザクションやアプリが調べる権限は、SU24 の初期値と会社のロールで確かめてください。Public の S/4HANA では、ビジネスロールとビジネスカタログ、制限（restrictions）で権限を決めます。'

def O(obj, name, fields, what, cards, k, src):
    return dict(obj=obj, name=name, fields=list(fields), what=what, cards=list(cards), k=k, src=list(src))

# 今のグループに足す
AUTH34ADD = {
 '購買': [
  O('M_BANF_EKG', '購買依頼の購買グループ', ['ACTVT', 'EKGRP'], '購買依頼を、購買グループ（担当者）で制限する。', ['pr', 'pgrp'], 'k2', ['h34_prauth', 'h34_prv2']),
  O('M_BANF_EKO', '購買依頼の購買組織', ['ACTVT', 'EKORG'], '購買依頼を、購買組織で制限する。', ['pr', 'porg'], 'k2', ['h34_prauth', 'h34_prv2']),
  O('M_RAHM_EKO', '契約・分納契約の購買組織', ['ACTVT', 'EKORG'], '契約と分納契約（アウトラインアグリーメント）を、購買組織で制限する。', ['contract', 'schagr', 'porg'], 'k2', ['h34_prauth']),
 ],
 '販売': [
  O('V_VBRK_FKA', '請求タイプ', ['FKART', 'ACTVT'], '請求伝票を、請求タイプで制限する。', ['bill'], 'k1', ['h34_bilauth', 'h34_sdauth']),
  O('V_VBRK_VKO', '請求の販売組織', ['VKORG', 'ACTVT'], '請求伝票を、販売組織で制限する。', ['bill', 'sorg'], 'k2', ['h34_bilauth', 'h34_sdauth']),
  O('V_LIKP_VST', '出荷伝票の出荷ポイント', ['VSTEL', 'ACTVT'], '出荷伝票（と入荷伝票）を、出荷ポイント・入荷ポイントで制限する。', ['dlv', 'shpt', 'inbdlv'], 'k1', ['h34_dlvauth']),
 ],
 '会計': [
  O('F_BKPF_GSB', '会計伝票の事業領域', ['ACTVT', 'GSBER'], '会計伝票を、事業領域で制限する。', ['acdoc'], 'k2', ['h25_fiauth']),
  O('F_BKPF_BED', '会計伝票の得意先の勘定', ['ACTVT', 'BRGRU'], '得意先の明細を、得意先マスタの権限グループで制限する。', ['acdoc', 'bp'], 'k2', ['h25_fiauth']),
  O('F_BKPF_BEK', '会計伝票の仕入先の勘定', ['ACTVT', 'BRGRU'], '仕入先の明細を、仕入先マスタの権限グループで制限する。', ['acdoc', 'ap'], 'k2', ['h25_fiauth']),
  O('F_KNA1_BUK', '得意先マスタの会社コード', ['ACTVT', 'BUKRS'], '得意先マスタ（会社コードのデータ）を、会社コードで制限する。', ['bp', 'ccode'], 'k2', ['h34_mdgauth']),
 ],
}
# 新しいグループ
AUTH34NEW = [
 dict(g='マスタ（BP）', care=[['得意先・仕入先は BP で保守するので、BP の権限（B_BUPA_*）と、得意先・仕入先の権限（F_KNA1_*・F_LFA1_*・V_KNA1_VKO など）の両方を考える。', 'k3']], csrc=['h34_mdgauth'], items=[
  O('B_BUPA_RLT', 'BP ロール', ['ACTVT', 'RLTYP'], 'ビジネスパートナを、BP ロール（得意先・仕入先など）で制限する。', ['bp', 'bprole'], 'k2', ['h34_mdgauth']),
  O('B_BUPA_GRP', 'BP の権限グループ', ['ACTVT', 'BEGRU'], 'ビジネスパートナを、BP の権限グループで制限する。', ['bp'], 'k2', ['h34_mdgauth']),
 ]),
 dict(g='基盤・開発', care=[['本番のシステムでは、S_DEVELOP の変更や、表の保守の広い権限（S_TABU_DIS・S_TABU_NAM の *）を、ふだんのユーザーに持たせない。', 'k3']], csrc=[], items=[
  O('S_TCODE', 'トランザクションの開始', ['TCD'], 'トランザクションを始められるかを、トランザクションコードで調べる。', ['it_acl'], 'k1', ['h34_srf']),
  O('S_START', 'TADIR のオブジェクトの開始', ['AUTHPGMID', 'AUTHOBJTYP', 'AUTHOBJNAM'], 'Web Dynpro のアプリやアプリケーションジョブのテンプレートなど、TADIR のオブジェクトを始められるかを調べる（例：AUTHOBJTYP が WDYA・SAJC）。', ['it_acl', 'bgjob'], 'k1', ['h34_srf', 'h34_icf']),
  O('S_PROGNAM', 'プログラムの実行', ['P_ACTION', 'P_PROGNAM'], 'プログラム（レポート）を名前で、実行する・バックグラウンドに出す・バリアントを使う（P_ACTION：SUBMIT・BTCSUBMIT・VARIANT）権限を調べる。', ['it_acl', 'bgjob'], 'k1', ['h34_btch']),
  O('S_BTCH_JOB', 'バックグラウンドジョブの操作', ['JOBACTION', 'JOBGROUP'], 'バックグラウンドジョブへの操作（消す・リリース・変える・ログを見るなど）を、ジョブのグループで制限する（JOBACTION：DELE・LIST・RELE・MODI・PLAN・PROT・SHOW）。', ['bgjob'], 'k1', ['h34_btch']),
  O('S_APPL_LOG', 'アプリケーションログ', ['ACTVT', 'ALG_OBJECT', 'ALG_SUBOBJ'], 'アプリケーションログを、オブジェクトとサブオブジェクトで制限する（ACTVT 03 は表示）。', ['it_acl'], 'k1', ['h34_applog', 'h34_srf']),
  O('S_TABU_DIS', '表の保守（権限グループ）', ['ACTVT', 'DICBERCLS'], 'SM30 などの標準のツールでの表の表示・保守を、表の権限グループで制限する。設定すると、許された表だけを保守できる。', ['it_acl', 'trreq'], 'k1', ['h34_tabudis']),
  O('S_TABU_NAM', '表の保守（表の名前）', ['ACTVT', 'TABLE'], '標準のツールでの表の表示・保守を、表の名前で制限する（ACTVT 02 は変更、03 は表示）。', ['it_acl'], 'k1', ['h34_tabunam']),
  O('S_DEVELOP', 'ABAP の開発のオブジェクト', ['DEVCLASS', 'OBJTYPE', 'OBJNAME', 'P_GROUP', 'ACTVT'], '開発のオブジェクトの作成・変更・表示・削除・有効化を、パッケージ・オブジェクトの種類・名前で制限する。', ['ar_dev', 'it_env'], 'k1', ['h34_develop']),
 ]),
 dict(g='連携（API・RFC）', care=[['外のシステムからの呼び出しは、コミュニケーションユーザー（またはシステムユーザー）で受け、要るサービスと業務の権限だけを持たせる。', 'k3']], csrc=[], items=[
  O('S_SERVICE', '外部のサービスの開始', ['SRV_NAME', 'SRV_TYPE'], 'OData のサービスなど外部のサービスを使えるかを、サービスの名前（例：R3TR IWSV や R3TR IWSG で始まる値）で調べる。', ['odata', 'it_api'], 'k1', ['h34_srvsv', 'h34_sdauth']),
  O('S_RFC', 'RFC の呼び出し', ['RFC_TYPE', 'RFC_NAME', 'ACTVT'], 'RFC で関数を呼べるかを、関数グループ（FUGR）か関数（FUNC）の名前で調べる（ACTVT 16 は実行）。', ['rfc'], 'k1', ['h34_rfc']),
  O('S_ICF', 'ICF のサービス', ['ICF_FIELD', 'ICF_VALUE'], 'SICF のサービスなどに権限の値を決めたとき、その値（ICF_VALUE）で使える人を制限する（例：ICF_FIELD が SERVICE）。', ['odata', 'usertype'], 'k2', ['h34_icf']),
 ]),
]

TROUBLES34 = [
 dict(id='t_appnodata', g='マスタ・権限', title='アプリに出るデータが少ない（エラーも SU53 の記録もない）', msg='', en='', type='動き', who=['app', 'basis', 'dev'],
  cause=['CDS ビューのアクセス制御で、権限のないデータが何も言わずに外されている。', 'この場合、権限のトレースでも成功だけが見えることがある。'],
  check=['権限の広いユーザーで、同じ条件で比べる', 'ロールの組織の値（会社コード・プラント・販売組織など）', 'CDS ビューのアクセス制御（DCL）が調べる権限オブジェクト'],
  fix=['足りない組織の値や権限を、ロールに足す（どこまで見せるかは業務の担当と決める）。'], k='k1', cards=['cds', 'it_acl'], why=[], src=['h34_nodata']),
 dict(id='t_apidepr', g='開発・拡張', title='使っている API が「非推奨（Deprecated）」になった', msg='', en='', type='動き', who=['dev', 'basis'],
  cause=['SAP が後継の API を出し、前の API を非推奨にした（例：購買発注の OData V2 から OData V4 へ）。'],
  check=['API の資料にある後継の API', '非推奨になった時期（非推奨のあと、少なくとも12か月は残る）', '前と後継の、項目と操作のちがい'],
  fix=['後継の API への切りかえを計画し、つなぎ先といっしょにテストする。'], k='k1', cards=['odata', 'it_api'], why=[], src=['h34_podep', 'k25_po']),
 dict(id='t_prapics', g='開発・拡張', title='購買依頼の API で、いくつもの購買依頼を1回で更新できない', msg='', en='', type='動き', who=['dev'],
  cause=['API_PURCHASEREQ_PROCESS_SRV では、1つの変更のまとまり（change set）で更新できる購買依頼は1つだけ。'],
  check=['$batch の中の change set の分け方'],
  fix=['購買依頼ごとに change set を分ける。'], k='k1', cards=['pr', 'odata'], why=[], src=['h34_prv2']),
 dict(id='t_odatanouse', g='開発・拡張', title='標準の OData の API を呼べない（サービスが使えない）', msg='', en='', type='動き', who=['basis', 'dev'],
  cause=['サービスが有効になっていない（オンプレミスでは、V2 は /IWFND/MAINT_SERVICE、V4 はサービスグループを /IWFND/V4_ADMIN で公開する）。', '呼ぶユーザーに、S_SERVICE の権限がない。'],
  check=['有効なサービスの一覧に、その API があるか', 'システムエイリアスの設定', 'SU53（S_SERVICE が出ていないか）'],
  fix=['サービスを有効にし、呼ぶユーザーのロールに S_SERVICE と業務の権限を足す。'], k='k2', cards=['odata'], why=[], src=['h34_fioimpl', 'h34_v4grp', 'h34_srvsv', 'h35_actv2']),
 dict(id='t_authnochk', g='開発・拡張', title='アドオンの権限チェックが効かない（だれでも通る）', msg='', en='', type='動き', who=['dev'],
  cause=['AUTHORITY-CHECK を更新タスクの中で呼んでいる（更新タスクの中では、調べずに 0 を返す）。', 'チェックの印が「調べない」になっていて、調べずに 0 を返している。'],
  check=['AUTHORITY-CHECK を呼ぶ場所（更新タスクの中か）', 'SU24 のチェックの印', 'テストに使ったユーザーのロールの値（* になっていないか）'],
  fix=['権限は、更新を呼ぶ前に調べる。', 'チェックの印を「調べる」にする。'], k='k1', cards=['it_acl'], why=[], src=['a34_authchk']),
]

MCQ34 = [
 dict(id='m34_v4path', q='OData V4 の API の URL は、どれで始まる？', a=['/sap/opu/odata4/sap/', '/sap/opu/odata/sap/', '/sap/bc/srt/', '/sap/bc/gui/sap/its/'], exp='OData V2 は /sap/opu/odata/sap/、OData V4 は /sap/opu/odata4/sap/サービス名/srvd_a2x/… の形。', card='odata', src=['h34_pov4', 'h34_plnord']),
 dict(id='m34_activate', q='オンプレミスで、OData V2 の標準の API を有効にするトランザクションは？', a=['/IWFND/MAINT_SERVICE', '/IWFND/V4_ADMIN', 'SICF', 'SM59'], exp='V2 は /IWFND/MAINT_SERVICE。V4 はサービスグループを /IWFND/V4_ADMIN で公開する。', card='odata', src=['h34_fioimpl', 'h34_v4grp']),
 dict(id='m34_dep12', q='SAP の API が非推奨（Deprecated）になってから、使えなくなる（Decommissioned）までは、少なくとも？', a=['12か月', '1か月', '3か月', '10年'], exp='SAP は、非推奨にしてから少なくとも12か月は残す。そのあいだに後継へ切りかえる。', card='it_api', src=['h34_podep']),
 dict(id='m34_posucc', q='S/4HANA 2025 で非推奨の API_PURCHASEORDER_PROCESS_SRV（OData V2）の後継は？', a=['API_PURCHASEORDER_2（OData V4）', 'API_PURCHASEREQ_PROCESS_SRV', 'API_SCHED_AGRMT_PROCESS_SRV', 'API_INFORECORD_PROCESS_SRV'], exp='後継は Purchase Order (OData V4)、サービスは API_PURCHASEORDER_2。', card='po', src=['h34_podep', 'h34_pov4']),
 dict(id='m34_soap', q='SAP の標準の API で、OData と SOAP のちがいとして正しいのは？', a=['OData は同期で呼び、SOAP はメッセージで送る', 'OData はメッセージで送り、SOAP は同期で呼ぶ', 'どちらも、画面から使うためだけのもの', 'SOAP はオンプレミスでは使えない'], exp='OData は同期。SOAP はメッセージで送り、送った側には受けとりの知らせが返る（B2B では別の応答のメッセージを使うことが多い）。', card='fe_if', src=['h34_apiroot']),
 dict(id='m34_prcs', q='API_PURCHASEREQ_PROCESS_SRV で、1つの change set で更新できる購買依頼の数は？', a=['1つ', '2つ', '10', '上限なし'], exp='1つの change set で更新できる購買依頼は1つだけ。いくつも更新するときは、change set を分ける。', card='pr', src=['h34_prv2']),
 dict(id='m34_srv', q='OData のサービスを呼ぶときに調べられる、サービスの権限オブジェクトは？', a=['S_SERVICE', 'S_TCODE', 'S_RFC', 'S_DEVELOP'], exp='S_SERVICE（SRV_NAME・SRV_TYPE）。そのうえで、業務の権限オブジェクトも調べられる。', card='odata', src=['h34_srvsv']),
 dict(id='m34_rfc', q='S_RFC で、関数を実行する ACTVT の値は？', a=['16', '01', '02', '03'], exp='S_RFC は RFC_TYPE（FUGR か FUNC）・RFC_NAME・ACTVT（16 は実行）で調べる。', card='rfc', src=['h34_rfc']),
 dict(id='m34_tabu', q='SM30 などでの表の保守を、表の権限グループで制限する権限オブジェクトは？', a=['S_TABU_DIS', 'S_TABU_NAM', 'S_DEVELOP', 'S_TCODE'], exp='S_TABU_DIS は権限グループ（DICBERCLS）、S_TABU_NAM は表の名前（TABLE）で制限する。', card='it_acl', src=['h34_tabudis', 'h34_tabunam']),
 dict(id='m34_cdsac', q='Fiori アプリのデータが少ないのに、エラーも SU53 の記録もない。いちばん考えられる理由は？', a=['CDS のアクセス制御で、権限のないデータが外されている', 'サービスが有効になっていない', 'バックグラウンドジョブが止まっている', '移送がまだ終わっていない'], exp='CDS のアクセス制御は、権限のないデータを何も言わずに外す。SU53 にも出ない。', card='cds', src=['h34_nodata']),
 dict(id='m34_su24', q='会社で権限の初期値（ロールに入る権限オブジェクト）を直すトランザクションは？', a=['SU24', 'SU22', 'SU53', 'SM59'], exp='SAP が出す初期値は SU22、会社で直す初期値は SU24。アップグレードのあとは SU25 で見直す。', card='it_acl', src=['h34_fioup', 'h15_su24']),
 dict(id='m34_subrc', q='AUTHORITY-CHECK で、その権限オブジェクトの権限がまったくないときの sy-subrc は？', a=['12', '0', '4', '40'], exp='0 は成功、4 は権限はあるが値が合わない、12 はその権限オブジェクトの権限がない、40 は FOR USER のユーザー名がまちがっている。', card='it_acl', src=['a34_authchk']),
 dict(id='m34_upd', q='更新タスクの中で AUTHORITY-CHECK を呼ぶと？', a=['調べずに sy-subrc が 0 になる', 'かならず 12 になる', 'ショートダンプになる', 'SU53 にかならず記録される'], exp='更新タスクの中では、AUTHORITY-CHECK は調べずに 0 を返す。権限は、更新を呼ぶ前に調べる。', card='it_acl', src=['a34_authchk']),
 dict(id='m34_btch', q='S_BTCH_JOB の項目 JOBACTION の値でないのは？', a=['EXEC', 'RELE', 'DELE', 'PROT'], exp='資料にある値は DELE・LIST・RELE・MODI・PLAN・PROT・SHOW。', card='bgjob', src=['h34_btch']),
 dict(id='m34_simu', q='受注を保存せずに、価格・ATP・与信を試す API は？', a=['API_SALES_ORDER_SIMULATION_SRV', 'API_SALES_INQUIRY_SRV', 'API_BILLING_DOCUMENT_SRV', 'API_SALES_CONTRACT_SRV'], exp='API_SALES_ORDER_SIMULATION_SRV に POST で送ると、受注を保存せずに価格・ATP・与信の結果が返る。', card='so', src=['h34_sosim']),
 dict(id='m34_pidiff', q='実地棚卸の API（API_PHYSICAL_INVENTORY_DOC_SRV）で、棚卸の差異を転記する操作は？', a=['PostDifferences', 'ReleaseOrder', 'HeaderRelease', 'ConvertPlannedOrder'], exp='PostDifferences で差異を転記する。ReleaseOrder と ConvertPlannedOrder は製造指図、HeaderRelease は分納契約の操作。', card='physinv', src=['h34_pidoc', 'h34_prodord', 'h34_saops']),
 dict(id='m34_slsappr', q='販売伝票の承認を外のシステムでするとき、API でできないことは？', a=['担当者への差し戻し', '承認', '却下', '承認の結果を返す'], exp='API で承認・却下はできるが、担当者への差し戻しはできない。', card='so', src=['h34_slsappr']),
]
