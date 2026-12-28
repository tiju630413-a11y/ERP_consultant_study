# 第24段：現場の「SAP の標準」と「権限」のデータ
# SCOPE：SAP Best Practices のスコープ項目（ソリューションプロセス）。flow は図解の流れの id（ないときは None）
SCOPE = [
 dict(g='購買〜支払', flow='p2p', items=[
   dict(id='J45', en='Procurement of Direct Materials', jp='直接材の調達（在庫品の購買）',
     what='在庫で持つ品目を買う、基本の購買の流れ。ほかの購買のスコープ項目のもとになる。在庫品は、ふつう定期の MRP で計画する。',
     steps=['所要量の決定（ふつうは MRP）', '供給元の決定', '購買発注の処理', '購買発注の監視', '入庫', '請求書照合', '支払'],
     cards=['mrp', 'pr', 'po', 'gr', 'iv', 'pay'], k='k1', src=['l25_stockproc', 'l25_j45', 'l25_sc']),
   dict(id='2TX', en='Direct Procurement with Inbound Delivery', jp='入荷伝票を使う直接材の調達',
     what='J45 に、入荷伝票（いつ・何が届くかの予定）と、状況の通知（Situation Handling）を足した流れ。',
     cards=['inbdlv', 'po', 'gr'], k='k1', src=['l25_stockproc']),
   dict(id='2LH', en='Automated Invoice Settlement', jp='請求書の自動の決済',
     what='仕入先の請求書を待たずに、決まった間隔で請求書を自動で作る流れ（自動入庫決済 ERS のしくみ）。',
     cards=['ers', 'iv'], k='k1', src=['l25_stockproc']),
   dict(id='BMK', en='Return to Supplier', jp='仕入先への返品',
     what='仕入先へ品を返す流れ。基本の返品と、高度な返品管理の2つの形がある。',
     cards=['retv'], k='k1', src=['l25_stockproc']),
   dict(id='J60', en='Accounts Payable', jp='買掛金',
     what='仕入先の請求書・支払・未決済の明細を、会計で扱う流れ。54V などの参照のテストスクリプトにも出てくる。',
     cards=['ap', 'pay', 'openitem'], k='k2', src=['k25_j60', 'c25_di'])]),
 dict(g='受注〜入金', flow='o2c', items=[
   dict(id='BD9', en='Sell from Stock', jp='在庫からの販売',
     what='受注から、入金のあとに得意先の勘定を消し込むまでの、在庫品の標準の販売の流れ。見積から始めることもできる。',
     steps=['得意先と、標準の受注の登録', '受注の価格の決定など', '利用可能在庫の確認（ATP）', 'ピッキングの指示書を出し、ピッキング', '出庫転記（出荷の担当者）', '出荷の請求（売上が会計に記録される）', '入金のあと、得意先の勘定を消し込む'],
     apps=['Manage Sales Orders - Version 2（2022 より前は Process Sales Orders）', 'Manage Sales Quotations - Version 2', 'Sales Order Fulfillment Issues', 'Manage Sales Item Proposals'],
     roles=['Internal Sales Representative', 'Billing Clerk', 'Sales Manager'],
     cards=['so', 'atp', 'dlv', 'pick', 'pgi', 'bill', 'inpay'], k='k1', src=['l25_bd9']),
   dict(id='5MQ', en='Sell from Stock with Valuated Stock in Transit', jp='評価済みの輸送中在庫を使う、在庫からの販売',
     what='S/4HANA 2022 で出た BD9 の変形。輸送中の在庫に値をつけて、自社の在庫の値をより正しく見る。SAP のブログでは、手での設定が要るとされる。',
     cards=['so', 'pgi'], k='k1', src=['l25_5mq', 'l25_bd9', 'c25_eml']),
   dict(id='BDD', en='Lean Customer Returns', jp='得意先からの返品（簡易）',
     what='苦情と返品をまとめて扱う、簡易な返品の流れ。返った品を仕入先へ返す・廃棄するなどの処理もある。Private と Public の両方のパッケージにある（SAP Learning の講座は Public のもの）。',
     cards=['ret', 'cm'], k='k1', src=['l25_bdd', 'p38_pnsrch']),
   dict(id='BKP', en='Customer Returns', jp='得意先からの返品（高度な返品管理）',
     what='SAP Best Practices for SAP S/4HANA の返品のスコープ項目で、高度な返品管理（ARM）を使う。返品は Manage Customer Returns のアプリで登録する。',
     cards=['ret'], k='k1', src=['l25_bkp', 'p38_pnsrch']),
   dict(id='1EZ', en='Credit Memo Processing', jp='クレジットメモの処理',
     what='クレジットメモ依頼から、得意先へのクレジットメモまでの流れ。承認の理由を決めて割り当てると、クレジットメモ依頼に承認を入れられる。',
     cards=['cm'], k='k1', src=['l25_1ez']),
   dict(id='J59', en='Accounts Receivable', jp='売掛金',
     what='得意先の売掛金・入金・消込を、会計で扱う流れ。54V などの参照のテストスクリプトにも出てくる。',
     cards=['openitem', 'inpay', 'tokusoku'], k='k2', src=['c25_di']),
   dict(id='2LN', en='Basic Available-to-Promise Processing', jp='基本の利用可能在庫確認',
     what='受注に約束できる数量と日を確かめる、Public の基本の ATP。Private のパッケージでは、6LJ（Available-to-Promise Processing）と、より高度な 1JW（Advanced Available-to-Promise Processing）。',
     cards=['atp'], k='k1', src=['l25_sc', 'k25_pnav', 'p38_pnsrch'])]),
 dict(g='計画〜生産・在庫', flow='p2m', items=[
   dict(id='BJ5', en='Make-to-Stock Production - Discrete Manufacturing', jp='見込生産（ディスクリート製造）',
     what='見込生産の基本の流れ。54V などの参照のテストスクリプトに出てくる。手順と担当者は SAP Signavio Process Navigator で確かめる。',
     cards=['demand', 'mrp', 'plnord', 'prodord', 'confirm', 'grprod'], k='k2', src=['c25_di', 'k25_pnav']),
   dict(id='21D', en='Make-to-Stock Production with Variant Configuration', jp='バリアント構成の品目の見込生産',
     what='構成できる品目（バリアント構成）を、見込で作る流れ。',
     cards=['vc', 'mts'], k='k1', src=['l25_21d']),
   dict(id='54V', en='Produce and Sell Standard Products - Warehouse Managed', jp='標準品の生産と販売（倉庫で管理）',
     what='見込生産の計画と実行に、在庫からの販売を合わせた流れ。倉庫で管理する在庫を、生産と出荷で使う。BD9・BJ5・J45・J59・J60 などの参照のスクリプトをもとにしている。',
     cards=['mts', 'ewm', 'so'], k='k1', src=['l25_54v', 'c25_di']),
   dict(id='BMC', en='Core Inventory Management', jp='基本の在庫管理',
     what='入出庫・在庫の移動など、在庫管理の基本のスコープ項目。',
     cards=['matdoc', 'mvt'], k='k1', src=['l25_sc'])]),
 dict(g='会計と決算', flow=None, items=[
   dict(id='J58', en='Accounting and Financial Close', jp='会計と決算',
     what='会計と決算の基本のスコープ項目。SAP のブログでも、会計の機能の説明先として出てくる。',
     cards=['getsuji', 'acdoc', 'ledger'], k='k2', src=['c25_eml'])]),
 dict(g='業界の例', flow=None, items=[
   dict(id='55F', en='Automotive Supply to Customer - Inventory Management', jp='自動車の部品の納入（在庫管理）',
     what='販売の分納契約で、得意先へ部品を納める自動車の業界の流れ。2105 の版で出た。',
     cards=['ssa', 'autojit'], k='k1', src=['c25_di']),
   dict(id='40G', en='Field Logistics Planning and Execution', jp='現場の物流の計画と実行（石油・ガス）',
     what='石油・ガスの上流の、離れた現場との物の行き来を扱う SAP Field Logistics の基本のスコープ項目。SAP のブログでは Base Field Logistics Scope の名前で出てくる。Private のパッケージでは、国はドイツと米国だけ。',
     cards=['fieldlog'], k='k1', src=['c25_fl', 'p38_pnsrch'])]),
]
SCOPENOTE = 'スコープ項目の名前・中身・番号は、版と提供形態で変わります。オンプレミスと Private は「SAP Best Practices for SAP S/4HANA Cloud Private Edition」、Public は「… Public Edition」のパッケージです。どちらにあるかは、番号の右に書きました（2026-12-28 に確かめた）。最新は SAP Signavio Process Navigator（SAP for Me に統合された無料のサービス）で、フロー図とテストスクリプトを見て確かめてください。'

# APIS：SAP Business Accelerator Hub にある標準の API（OData）
APIS = [
 dict(id='API_BUSINESS_PARTNER', obj='ビジネスパートナ（得意先・仕入先）', what='BP と、その得意先・仕入先のデータを読み書きする。',
   care=[['得意先と仕入先は BP のロールで持つ。API で作る前に、BP のロールと CVI の決まりを確かめる。', 'k3']],
   cards=['bp', 'bprole', 'cvi'], k='k1', src=['a25_bp', 'd25_hub']),
 dict(id='API_PRODUCT_SRV', obj='品目（製品）', what='品目マスタ（A_Product）を読み書きする。OData V4 の版（API_PRODUCT）もある。',
   care=[['一度に読める件数は、既定のページングで区切られる。', 'k1'], ['1つの変更のまとまり（change set）で、複数の品目を処理できない。', 'k1'], ['V4 の API_PRODUCT では、内部の採番が使えない。', 'k1'], ['まだない品目を読むと 404 になる。', 'k1']],
   cards=['mat'], k='k1', src=['k25_prodpg', 'k25_prodcs', 'k25_prodv4', 'k25_prod404']),
 dict(id='API_SALES_ORDER_SRV', obj='受注', what='受注を登録・変更・読む（OData V2）。Public には OData V4 の API_SALESORDER もある。',
   care=[['オンプレミス・Private で V4 の版を使えるかは、版ごとに確かめる。', 'k1']],
   cards=['so'], k='k1', src=['a25_so', 'k25_sov4p', 'k25_sov4']),
 dict(id='API_OUTBOUND_DELIVERY_SRV', obj='出荷伝票', what='出荷伝票を読み書きする（版 0002）。',
   care=[['出庫転記のあとは、請求と会計の伝票がつながる。API で直すときは伝票フローを確かめる。', 'k3']],
   cards=['dlv', 'pgi'], k='k2', src=['a25_dlv']),
 dict(id='API_BILLING_DOCUMENT_SRV', obj='請求伝票', what='請求伝票（A_BillingDocument・A_BillingDocumentItem）を読む・取り消す・PDF を取る。',
   care=[['全部の明細を一度に読むと、実行時のエラーになることがある。$top で件数を区切る。', 'k1'], ['取り消すときは、先に読んで ETag を取る（ないと Precondition required）。', 'k1']],
   cards=['bill', 'billcan'], k='k1', src=['a25_bill', 'k25_billread', 'k25_billtop', 'k25_billcan']),
 dict(id='API_PURCHASEORDER_PROCESS_SRV', obj='購買発注', what='購買発注を登録・変更・読む（OData V2）。OData V4 の版もあり、V2 とちがいがある。',
   care=[['在庫転送オーダー（STO）は、この API で思いどおりに作れないことがある。', 'k1']],
   cards=['po', 'sto'], k='k1', src=['k25_po', 'k25_posto']),
 dict(id='API_SUPPLIERINVOICE_PROCESS_SRV', obj='仕入先の請求書', what='仕入先の請求書を登録する。購買発注・入出庫・サービスの確認を参照でき、G/L の明細と品目の明細、一回限りの仕入先も扱える。',
   care=[['中で BAPI_INCOMINGINVOICE_CREATE を呼ぶ。送るデータにない利益センタなどは、自動では入らない（標準の設計）。', 'k1']],
   cards=['iv', 'ap'], k='k1', src=['k25_siv1', 'k25_siv']),
 dict(id='API_MATERIAL_DOCUMENT_SRV', obj='入出庫伝票', what='入出庫（入出庫伝票）を転記・読む。例：製造指図への構成品の出庫（移動タイプ 261）。',
   care=[['移動タイプごとに、要る項目（指図・原価センタなど）がちがう。', 'k3']],
   cards=['matdoc', 'mvt', 'gi261'], k='k1', src=['k25_matdoc']),
]
APINOTE = 'SAP Business Accelerator Hub（api.sap.com）で、標準の API の一覧・仕様・サンドボックスを見られます（サンドボックスで試すには API キーが要ります）。オンプレミスでは、標準の OData の API を SAP Gateway に登録して使います。Public では、通信の取り決め（Communication Arrangement）で使えるようにします。'

# MIGO：データ移行の対象（マイグレーションオブジェクト）。tech は技術名（版で変わる）
MIGO = [
 dict(g='マスタ', items=[
   dict(n='Customer（得意先）', tech='SIF_CUSTOMER_2', what='得意先のマスタ（BP）。仕入先は Supplier（SIF_VENDOR_2）。組織のレベルを足す SIF_CUST_EXT_2・SIF_VEND_EXT_2 もある。', cards=['bp'], k='k1', src=['h25_migpdf', 'k19_migbp']),
   dict(n='Material・Product（品目）', tech='SIF_MATERIAL・SIF_PRODUCT', what='品目のマスタ。Public では Product。組織のレベルを足す（extend）オブジェクトもある。', cards=['mat'], k='k1', src=['k25_matprod']),
   dict(n='Purchasing info record（購買情報）', tech='SIF_PURCH_INF_V2・SIF_PURCH_INFREC', what='仕入先と品目ごとの購買の条件。条件（価格）つきの「Purchasing info record with conditions」が SIF_PURCH_INF_V2。古い名前が SIF_PURCH_INFREC。足す（extend）のは SIF_PURCH_INF_EXT。', cards=['inforec'], k='k1', src=['h25_migpdf', 'k38_pir']),
   dict(n='Source list（供給元一覧）', tech='SIF_SOURCE_LIST', what='品目をどこから買ってよいかの一覧。並列のジョブでは移行できない（KBA 3294580）。', cards=['srclist'], k='k1', src=['h25_migpdf', 'k38_srcl']),
   dict(n='Activity type（活動タイプ）', tech='SIF_LSTAR_CREATE', what='管理会計の活動タイプ。', cards=['acttype'], k='k1', src=['h25_migpdf', 'k38_lstar']),
   dict(n='Exchange rate（為替レート）', tech='SIF_EXCH_RATE', what='通貨の換算のレート。技術名は、古い版（1709 まで）の KBA で確かめた。新しい版では、使う版の一覧で確かめる。', cards=['exrate'], k='k2', src=['h25_migpdf', 'k38_exch']),
   dict(n='Fixed asset（固定資産）', tech='SIF_FIXED_ASSET・SIF_FIXED_ASST_M', what='固定資産のマスタと残高。新しい版では、マスタと転記のオブジェクトに分かれている。', cards=['aa'], k='k1', src=['k25_fa', 'h25_migpdf'])]),
 dict(g='残高・未決済の明細', items=[
   dict(n='G/L account balance（G/L 勘定の残高）', tech='SIF_GL_BALANCES・SIF_GL_BALANCE', what='G/L 勘定の残高と未決済の明細（FI - G/L account balance and open/line item）。', cards=['gl', 'carryfwd'], k='k1', src=['k25_glap']),
   dict(n='AP open item（買掛金の未決済明細）', tech='SIF_AP_OPEN_ITEM・SIF_OPEN_ITEM_AP', what='まだ払っていない仕入先の明細。', cards=['ap', 'openitem'], k='k1', src=['k25_glap']),
   dict(n='AR open item（売掛金の未決済明細）', tech='SIF_AR_OPEN_ITEM・SIF_OPEN_ITEM_AR', what='まだ入金のない得意先の明細。', cards=['openitem'], k='k1', src=['k25_glap']),
   dict(n='Bank account balance（銀行口座の残高）', tech='', what='銀行の口座の残高。', cards=['housebank'], k='k1', src=['h25_migpdf']),
   dict(n='Material inventory balance（在庫の残高）', tech='SIF_INVENTORYBAL・SIF_INVENTORY_2', what='移行の日の在庫の数量と金額。古い版のテンプレートには転記日付の列がなく、移行した日が転記日付になる。', cards=['matdoc', 'mvt'], k='k1', src=['k25_inv', 'k25_invpd'])]),
 dict(g='未完了の伝票', items=[
   dict(n='Purchase order（購買発注：未完了だけ）', tech='SIF_PUR_ORDER_2・SIF_PURCH_ORDER', what='まだ入庫や請求の終わっていない購買発注。「MM - Purchase order (only open PO)」（SIF_PUR_ORDER_2）と「Purchase order (only open PO)」（SIF_PURCH_ORDER）がある。', cards=['po'], k='k1', src=['h25_migpdf', 'k38_po']),
   dict(n='Sales order（受注：未完了だけ）', tech='SIF_SALES_ORDER', what='まだ出荷や請求の終わっていない受注（Sales orders (only open SO)）。', cards=['so'], k='k1', src=['h25_migpdf', 'k38_so'])]),
]
MIGNOTE = '技術名は、SAP の KBA（公開のプレビュー）で確かめました（2026-12-28）。移行オブジェクトの名前・技術名・使える方法（ファイル・ステージングテーブル・直接の移行）は、版と提供形態で変わります。SAP ヘルプの「Migration Objects for SAP S/4HANA」の、使う版の一覧で確かめてください。移す順番（組織とマスタ → 残高 → 未完了の伝票）と、移したあとの照合（件数・金額）は、作成者の説明です。'

# AUTH：権限オブジェクト。fields は権限の項目、what は何を制限するか
AUTH = [
 dict(g='購買', items=[
   dict(obj='M_BANF_BSA', name='購買依頼の伝票タイプ', fields=['ACTVT', 'BSART'], what='購買依頼を、伝票タイプで制限する。', cards=['pr'], k='k1', src=['h25_crm']),
   dict(obj='M_BANF_WRK', name='購買依頼のプラント', fields=['ACTVT', 'WERKS'], what='購買依頼を、プラントで制限する。', cards=['pr', 'plant'], k='k1', src=['h25_crm']),
   dict(obj='M_BEST_BSA', name='購買発注の伝票タイプ', fields=['ACTVT', 'BSART'], what='購買発注を、伝票タイプで制限する。', cards=['po'], k='k1', src=['h25_crm', 'k25_bsa']),
   dict(obj='M_BEST_EKO', name='購買発注の購買組織', fields=['ACTVT', 'EKORG'], what='購買発注の保守を、購買組織で制限する。', cards=['po', 'porg'], k='k1', src=['h25_meko', 'h25_crm']),
   dict(obj='M_BEST_EKG', name='購買発注の購買グループ', fields=['ACTVT', 'EKGRP'], what='購買発注を、購買グループ（担当者）で制限する。', cards=['po', 'pgrp'], k='k1', src=['h25_crm']),
   dict(obj='M_BEST_WRK', name='購買発注のプラント', fields=['ACTVT', 'WERKS'], what='購買発注を、プラントで制限する。', cards=['po', 'plant'], k='k1', src=['h25_crm'])],
   care=[['購買発注の権限（M_BEST_BSA）は、入庫（MIGO）では調べられない。入庫は入庫の権限で制限する。', 'k1']], csrc=['k25_migo']),
 dict(g='在庫', items=[
   dict(obj='M_MSEG_BWA', name='入出庫の移動タイプ', fields=['ACTVT', 'BWART'], what='入出庫を、移動タイプで制限する。', cards=['mvt', 'matdoc'], k='k1', src=['h25_mseg', 'k25_imobj']),
   dict(obj='M_MSEG_WWA', name='入出庫のプラント', fields=['ACTVT', 'WERKS'], what='入出庫を、プラントで制限する。', cards=['plant', 'matdoc'], k='k1', src=['h25_mseg', 'k25_imobj']),
   dict(obj='M_MSEG_LGO', name='入出庫の保管場所', fields=['ACTVT', 'WERKS', 'LGORT', 'BWART'], what='入出庫を、プラントの保管場所と移動タイプで制限する。', cards=['sloc', 'mvt'], k='k1', src=['h25_lgo', 'h25_mseg']),
   dict(obj='M_MSEG_BWE', name='購買発注への入庫の移動タイプ', fields=['ACTVT', 'BWART'], what='購買発注への入庫を、移動タイプで制限する（MIGO の入庫で調べられる）。', cards=['gr'], k='k1', src=['k25_migo', 'k25_imobj']),
   dict(obj='M_MSEG_WWE', name='購買発注への入庫のプラント', fields=['ACTVT', 'WERKS'], what='購買発注への入庫を、プラントで制限する（MIGO の入庫で調べられる）。', cards=['gr', 'plant'], k='k1', src=['k25_migo', 'k25_imobj'])],
   care=[['品質検査の使用決定（QA11）のように、ほかの業務の中で在庫が動く操作では、移動タイプの権限で止まらないことがある。止めたい操作ごとにテストする。', 'k1']], csrc=['k25_qa11']),
 dict(g='販売', items=[
   dict(obj='V_VBAK_VKO', name='販売伝票の販売エリア', fields=['VKORG', 'VTWEG', 'SPART', 'ACTVT'], what='受注などの販売伝票を、販売組織・流通チャネル・製品部門で制限する。', cards=['so', 'sarea'], k='k1', src=['h25_crm', 'k25_vbak']),
   dict(obj='V_VBAK_AAT', name='販売伝票タイプ', fields=['AUART', 'ACTVT'], what='販売伝票を、伝票タイプで制限する。', cards=['so'], k='k2', src=['h25_crm']),
   dict(obj='V_KNA1_VKO', name='得意先マスタの販売組織', fields=['VKORG', 'VTWEG', 'SPART', 'ACTVT'], what='得意先マスタ（販売のデータ）を、販売エリアで制限する。', cards=['bp', 'sorg'], k='k1', src=['h25_crm'])],
   care=[['画面やアプリによって、調べる権限オブジェクトがちがうことがある。トランザクションとアプリの両方でテストする。', 'k3']], csrc=[]),
 dict(g='会計', items=[
   dict(obj='F_BKPF_BUK', name='会計伝票の会社コード', fields=['ACTVT', 'BUKRS'], what='会計伝票を、会社コードで制限する。', cards=['acdoc', 'ccode'], k='k1', src=['h25_fbuk', 'h25_fiauth']),
   dict(obj='F_BKPF_KOA', name='会計伝票の勘定タイプ', fields=['ACTVT', 'KOART'], what='会計伝票を、勘定タイプ（得意先・仕入先・G/L・資産など）で制限する。', cards=['acdoc', 'pkey'], k='k2', src=['h25_fiauth']),
   dict(obj='F_BKPF_BLA', name='会計伝票の伝票タイプ', fields=['ACTVT', 'BRGRU'], what='会計伝票を、伝票タイプで制限する。', cards=['acdoc'], k='k2', src=['h25_fiauth']),
   dict(obj='F_BKPF_BUP', name='会計伝票の転記期間', fields=['BRGRU'], what='転記期間（会計期間を開く・閉じる）の権限。', cards=['getsuji', 'fiscyr'], k='k2', src=['h25_fiauth']),
   dict(obj='F_LFA1_BUK', name='仕入先マスタの会社コード', fields=['ACTVT', 'BUKRS'], what='仕入先マスタ（会社コードのデータ）を、会社コードで制限する。', cards=['bp', 'ap'], k='k2', src=['h25_fiauth']),
   dict(obj='F_REGU_BUK', name='支払プログラムの会社コード', fields=['FBTCH', 'BUKRS'], what='自動支払を、会社コードで制限する。', cards=['pay'], k='k2', src=['h25_fiauth'])],
   care=[['会社コードの権限が、すべての画面で調べられるとはかぎらない（例：品目の価格の変更や、入力ヘルプの候補）。大事な操作ごとにテストする。', 'k1']], csrc=['k25_mr21', 'k25_glf4']),
 dict(g='生産', items=[
   dict(obj='C_AFKO_AWK', name='製造指図の指図タイプとプラント', fields=['WERKS', 'AUFART'], what='製造指図の保守を、プラントと指図タイプで制限する。', cards=['prodord', 'plant'], k='k1', src=['h25_afko'])],
   care=[], csrc=[]),
]
AUTHNOTE = '権限オブジェクトの名前と項目は SAP ヘルプ（古い版の資料もふくむ）にもとづきます。S/4HANA でトランザクションやアプリが調べる権限は、SU24 の初期値と会社のロールで確かめてください。Public の S/4HANA では、ビジネスロールとビジネスカタログ、制限（restrictions）で権限を決めます。'

# SOD：1人に持たせない組み合わせの例。a×b、risk は起きうること、how はふせぎ方
SOD = [
 dict(a='仕入先マスタの保守', b='仕入先の請求書の処理（支払を始める）', risk='架空の仕入先を作り、その仕入先へ支払える。', how='マスタの担当と、請求書・支払の担当を分ける。', k='k1', src=['l25_acrule']),
 dict(a='給与のマスタの変更（例：PA30）', b='給与計算の実行（例：PA03）', risk='自分や特定の人の給与を変えて、そのまま支払える。', how='人事のマスタの担当と、給与計算の担当を分ける。', k='k1', src=['l25_acrule']),
 dict(a='購買発注の登録', b='入庫の転記', risk='必要のない発注をして、届いていない品を届いたことにできる。', how='発注は購買、入庫は倉庫が行う。', k='k3', src=['g_ic_fsa']),
 dict(a='購買発注の登録', b='請求書照合・支払', risk='自分で発注した仕入先へ、確かめずに支払える。', how='発注と、請求書照合・支払を分ける。', k='k3', src=['g_ic_fsa']),
 dict(a='入庫の転記', b='棚卸の差異の転記', risk='入庫をごまかし、あとで棚卸の差異として消せる。', how='入庫と、棚卸の差異の承認・転記を分ける。', k='k3', src=['g_ic_fsa']),
 dict(a='銀行口座のマスタの変更（自社・仕入先）', b='支払の実行', risk='支払の行き先の口座を変えて、別の口座へ払える。', how='銀行のマスタの変更に、別の人の承認を入れる。', k='k3', src=['g_ic_fsa']),
 dict(a='得意先の与信限度額の変更', b='受注の登録と与信のブロックの解除', risk='与信を超えた受注を、自分の判断だけで通せる。', how='与信の管理は、営業から離れた担当が行う。', k='k3', src=['g_ic_fsa']),
 dict(a='請求（売上）の登録', b='入金の消込', risk='入金を別の明細に当て、ずれをかくせる。', how='請求と、入金の消込を分ける。', k='k3', src=['g_ic_fsa']),
]
SODTERM = [
 ['アクセスリスク', 'ユーザー・ロールなどに割り当てると、不正やまちがいが起きうる、アクションや権限の組み合わせ。', 'k1'],
 ['機能（ファンクション）', '業務の仕事のまとまり（例：仕入先マスタの保守）。その仕事に要るアクションと権限でできている。', 'k1'],
 ['アクション', 'トランザクションコード・Fiori のアプリ・OData のサービスなど、使えるもの。', 'k1'],
 ['権限（パーミッション）', 'アクションに要る権限オブジェクトと、その項目と値（SU24 で決める）。', 'k1'],
 ['リスクの種類', '職務分掌（ぶつかる機能の組み合わせ）・重要なアクション（1つのアクションだけで危ない）・重要な権限（1つの権限だけで危ない）。', 'k1'],
 ['ミティゲーションの統制', '分けられないリスクに対して、リスクの分析のときに、決めてある代わりの統制を選んで当てる。', 'k1'],
]
SODNOTE = 'どの組み合わせを分けるべきかは、会社の内部統制と監査の判断です（要専門家確認）。「SAP Learning」とある2つ以外の例は、内部統制の実施基準の考え方（承認・記録・資産の管理を分ける）にもとづく作成者の説明です。'

# 各ビューの全体の出典
STDSRC = dict(scope=['k25_pnav', 'l25_stockproc', 'l25_bd9'], api=['d25_hub', 'h34_fioimpl', 'h34_v4grp'], mig=['l25_migcl', 'h25_migpdf'], auth=['h25_fiauth', 'h25_crm', 'h25_mseg'], sod=['l25_acrule', 'g_ic_fsa'])
