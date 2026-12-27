# 第35段の出典：CDS・OData の中身とつながり、探し方・有効化・実装の手順
H = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/'
V = '?locale=en-US&state=PRODUCTION&version=2025.002'
VDM = H + 'ee6ff9b281d8448f96b4fe6c89f2bdc8/'
PUR = H + '91af7f8d3acd47da90d33aaacfcd0d59/'
PRC = H + 'af9ef57f504840d2b81be8667206d485/'
FIO = H + '22bbe89ef68b4d0e98d05f0d56a7f6c8/'
AB = 'https://help.sap.com/doc/abapdocu_758_index_htm/7.58/en-US/'
S35 = {
  # CDS ビュー（VDM）の資料
  'h35_vb': ('help', 'SAP ヘルプ（S/4HANA 2025）「View Browser」（CDS ビューを、説明・テーブル・列・注釈・タグでさがす。View Definition・Cross Reference・Annotations のタブ。キーユーザー用と開発用の状態。Released を使うのがおすすめ。ほかのアプリから #CDSView-browse?View=名前 で開く）', H + '6b356c79dea443c4bbeeaf0865e04207/0bde695751505c08e10000000a441470.html' + V, ''),
  'h35_supcap': ('help', 'SAP ヘルプ（S/4HANA 2025）「Supported Capabilities for CDS Views」（自社の CDS ビューは、再利用にリリースされた CDS ビューをもとに作る。ANALYTICAL_PROVIDER などの使い方の印）', VDM + '6a6ff32b25dd473080e6aeddbefecfca.html' + V, ''),
  'h35_vdm': ('help', 'SAP ヘルプ（S/4HANA 2025）「Virtual Data Model and CDS Views in SAP S/4HANA」（VDM の資料の入口）', VDM + '8573b810511948c8a99c0672abc159aa.html' + V, ''),
  'h35_poapi': ('help', 'SAP ヘルプ（S/4HANA 2025）「API CDS Views for Purchase Order」（I_PurchaseOrderAPI01＝EKKO、明細＝EKPO、履歴＝EKBE・EKBEH、取引先＝EKPA、価格の要素＝PRCD_ELEMENTS、日程行＝EKET。データの保護は同じ名前の DCL。項目とテーブルの項目の対応表）', PRC + '1d6f6bea1c3b4f049742e15a81ff86a0.html' + V, ''),
  'h35_poh': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_PurchaseOrderAPI01」（権限 M_BEST_BSA・M_BEST_EKO・M_BEST_EKG と、大事な項目）', VDM + 'ae766bee9c7b4e938098c935f5962814.html' + V, ''),
  'h35_pohist': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「Purchase Order History」（I_PurchaseOrderHistoryAPI01：発注明細を参照した取引の履歴）', VDM + '1c5ef1f414f74b1bba6967346c59c1d6.html' + V, ''),
  'h35_pri': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_PurchaseRequisitionItemAPI01」（Basic・Released。ロール SAP_BR_PURCHASER）', VDM + '2ebe7775e8c44876896064e765091f52.html' + V, ''),
  'h35_prdep': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_PurchaseRequisition_Api01」（非推奨。後継は I_PurchaseRequisitionAPI01 と I_PurchaseRequisitionItemAPI01）', VDM + '96dac48d2e26438cb14a603e5495fe2e.html' + V, ''),
  'h35_sinv': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_SupplierInvoiceAPI01」（仕入先の請求書。I_JournalEntry と結合する例）', VDM + '9d726dde11a445f29cb5b705ec6433d4.html' + V, ''),
  'h35_so': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_SalesOrder」（Basic・Released。キー SalesOrder。販売組織・受注先・受注タイプ・受注日）', VDM + '955a323799624bd79221780675ada090.html' + V, ''),
  'h35_soi': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「Sales Order Item」（I_SalesOrderItem：Basic・Released。キー SalesOrder・SalesOrderItem。大事な項目と、非推奨の要素：Material → Product など）', VDM + '4cb98651bcae44c3a2924681ca194988.html' + V, ''),
  'h35_dlv': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「Delivery Document」（I_DeliveryDocument：Interface・Dimension、Released、テーブル LIKP。出荷・入荷・返品の出荷の基本のビュー。上に自分の消費ビューを作れる）', VDM + 'e2966bcba73a455299b4937151dfd0a3.html' + V, ''),
  'h35_bd': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_BillingDocument」（Dimension。キー BillingDocument）', VDM + '116ddcc5a4f244a1a138c4a8146f8dc9.html' + V, ''),
  'h35_bdi': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「Billing Document Item」（I_BillingDocumentItem：権限 V_VBRK_FKA・V_VBRK_VKO。出せる伝票のカテゴリ。一時の請求伝票は BillingDocumentIsTemporary で除く。データの取り出しは Full と Delta）', VDM + '2485c474abf344b8b25756b29ac18c1a.html' + V, ''),
  'h35_mdi': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_MaterialDocumentItem_2」（Dimension・Released、I_MaterialDocumentItem の後継。権限 M_MSEG_WMB・M_MSEG_BMB・M_MSEG_LGO の表示。仕入先・得意先のデータには F_LFA1_BEK・V_KNA1_BRG）', VDM + '14305f6e8cb842bbb1647ffd5a30ca31.html' + V, ''),
  'h35_mdh': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_MaterialDocumentHeader_2」（Dimension・Released、I_MaterialDocumentHeader の後継）', VDM + '9a4ee78fc8de46ed8cdf081e266a8f94.html' + V, ''),
  'h35_stk': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「I_MaterialStock_2」（Interface・Cube。上に自分の消費ビューを作るためのビュー）', VDM + '0bb40d9e5cd14a6c8c556bacc8056e02.html' + V, ''),
  'h35_jei': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「Journal Entry Item」（I_JournalEntryItem：Cube。ACDOCA の明細の全部。Custom Fields・Custom Logic で広げるのはこのビュー。期間 000 の残高繰越は出さない。元帳・会社コード・勘定タイプ・セグメントの権限。非推奨の要素）', VDM + '47dce95760521070e10000000a44147b.html' + V, ''),
  'h35_bp': ('help', 'SAP ヘルプ（S/4HANA 2025）VDM「Business Partner」（I_BusinessPartner：Dimension・Released。ロール SAP_BR_BUPA_MASTER_SPECIALIST。データの取り出し Full、エクストラクタ IBUSINESSPARTNER）', VDM + '35a5898d9b584438abfc178650d12d50.html' + V, ''),
  # キーユーザーの拡張
  'h35_dsext': ('help', 'SAP ヘルプ（S/4HANA 2025）「App Extensibility: Overview Inventory Management」（Custom Fields アプリの Data Source Extensions で、SAP のデータソースに項目を足す。先に I のビュー、次に C のビュー）', H + '91b21005dded4984bcccf4a69ae1300c/08be2bd8153f4c459e03a958c2511036.html' + V, ''),
  'h35_cf': ('help', 'SAP ヘルプ（S/4HANA 2025）「Manage Characteristics as Custom Fields」（Custom Fields（F1481）アプリで、データソースの拡張に項目を足して公開する）', H + '36802406aebb4b96b1598246e1d316ee/ed8ef9ad029a421d829e5d393873d741.html' + V, ''),
  # OData：有効化・権限・テスト・エラー
  'h35_actv2': ('help', 'SAP ヘルプ（S/4HANA 2025）「Activating OData Services for Individual Apps」（/IWFND/MAINT_SERVICE で Add Service → システムエイリアス → 技術名（版の番号なし）→ エイリアスを確かめる → 一度呼ぶ）', FIO + 'e4d8492f6f9845b6b24eafffefc7b7dc.html' + V, ''),
  'h35_odauth': ('help', 'SAP ヘルプ（S/4HANA 2025）「App Implementation: Purchase Order Value」（OData サービスの権限を、バックエンドとフロントエンドの両方の PFCG ロールに入れる）', PRC + '5fa90956f92d612de10000000a441470.html' + V, ''),
  'h35_appimpl': ('help', 'SAP ヘルプ（S/4HANA 2025）「App Implementation: Compare Supply Assignment Runs」（アプリを使えるようにする段：OData サービスの有効化・SAPUI5 アプリ（ICF）の有効化・ランチパッドのカタログ・OData の権限。技術の内容は Fiori アプリ参照ライブラリで見る）', H + '9905622a5c1f49ba84e9076fc83a9c2c/98e3b477d28c4766be9b021a8c8dd3b3.html' + V, ''),
  'h35_matdocov': ('help', 'SAP ヘルプ（S/4HANA 2025）「App Implementation: Material Documents Overview」（OData サービス MMIM_MATDOC_OV_SRV・MMIM_GR_CANCELLATION_SRV と、その権限）', H + '91b21005dded4984bcccf4a69ae1300c/faed135668bb792de10000000a44538d.html' + V, ''),
  'h35_gwerr': ('help', 'SAP ヘルプ（S/4HANA 2025）「Mobile Adapter Troubleshooting」（エラーログ：Gateway のハブで /IWFND/ERROR_LOG、バックエンドで /IWBEP/ERROR_LOG。/IWFND/GW_CLIENT で、呼ぶ側なしにサービスを試す。/IWFND/APPS_LOG）', H + 'e322becd165844e5868e590bc8efafaf/5dced63f3d7248eba4c8479c880e2864.html' + V, ''),
  'h35_gwtrace': ('help', 'SAP ヘルプ（S/4HANA 2025）「Logging and Tracing」（/IWFND/ERROR_LOG の SAP Gateway Error Log と、ペイロードを見る /IWFND/TRACES）', H + 'e1d9bfb257d54a5fbdd0f1545de13b22/359f62cee3b74f989b6c19e1d232a186.html' + V, ''),
  'h35_cache': ('help', 'SAP ヘルプ（S/4HANA 2025）「New BAdI for Handling Field Properties」（BAdI の実装を有効にしたら、サービスのメタデータのキャッシュを /IWBEP/CACHE_CLEANUP と /IWFND/CACHE_CLEANUP で消す）', H + 'f5d3e1005efd4e86acf9a65abf428082/e252a647e7994e3fb980c76f3f96bd7a.html' + V, ''),
  'h35_csrf': ('help', 'SAP ヘルプ（S/4HANA 2025）「Create Equipment Warranty」（POST の前に、X-CSRF-Token: fetch で CSRF トークンを取り、本当の要求のヘッダに入れる）', H + '9a02a02d849d4b38a7320d94a71d2a22/160114be692b4fa6b1f2134aa1715b1c.html' + V, ''),
  'h35_csrf2': ('help', 'SAP ヘルプ（S/4HANA 2025）「Create Maintenance BOM Header」（API への GET の要求に X-CSRF-Token: fetch をつけると、トークンをもらえる）', H + '9a02a02d849d4b38a7320d94a71d2a22/5a2f90fec68943258f90082d0c2648ef.html' + V, ''),
  'h35_poops': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Purchase Order」（API_PURCHASEORDER_PROCESS_SRV：読む GET と $expand=to_PurchaseOrderItem、作る POST …/A_PurchaseOrder、明細を変える PATCH・MERGE …/A_PurchaseOrderItem(…)）', PUR + '46dcde53d7964b768dcf75f97f4e3db9.html' + V, ''),
  'f35_lib': ('help', 'SAP Fiori アプリ参照ライブラリ（SAP Fiori apps reference library）：アプリごとの技術データ（OData サービス・アプリケーションコンポーネント・ロール）。新しい場所は fal.cloud.sap で、見るには SAP のアカウントでサインインする。前の場所（fioriappslibrary.hana.ondemand.com）は廃止の予定で、そのあとは新しい場所に転送される。この画面のアプリの OData は、2026-12 に前の場所から取った S/4HANA Cloud Private Edition 2025 のデータ', 'https://fal.cloud.sap/', '2026-12 に確認'),
  # BAdI・BAPI・RAP（EML）
  'h35_se19': ('help', 'SAP ヘルプ（S/4HANA 2025）「Create Enhancement Implementation of BAdI EDOC_ADAPTOR」（SE19 → New BAdI → 拡張スポットを入れて Create。BAdI は SE18 でもさがせる）', H + 'bf397e5f8d4d49c7b4e660f0ab982334/b34020bdbae9406182f0081d6410b4ad.html' + V, ''),
  'a35_getbadi': ('help', 'ABAP キーワードドキュメント（7.58）「GET BADI」（有効な実装・スイッチ・フィルタで実装クラスを選ぶ。なければ標準の実装、次に fallback。1つだけ使う BAdI で0件・2件以上は例外。呼ぶのは CALL BADI）', AB + 'abapget_badi.htm', ''),
  'a35_eml': ('help', 'ABAP キーワードドキュメント（7.58）「ABAP EML - Consuming RAP BOs」（READ ENTITIES・MODIFY ENTITIES・COMMIT ENTITIES・ROLLBACK ENTITIES・SET LOCKS・GET PERMISSIONS）', AB + 'abeneml.htm', ''),
  'a35_commit': ('help', 'ABAP キーワードドキュメント（7.58）「COMMIT ENTITIES」（保存の流れを始める。全部か無し。sy-subrc 0・4・8。振る舞いの実装の中と、Fiori アプリ（OData）では書かない。EML をループの中で使わない）', AB + 'abapcommit_entities.htm', ''),
  'h35_bapiexp': ('help', 'SAP ヘルプ（S/4HANA 2025）「BAPIs for the Transaction Manager」（Tools → Business Framework → BAPI Explorer（トランザクション BAPI））', H + '848f8ce21bcd4f67bce77494799e2257/4ebbac42e50c657fe10000000a42189b.html' + V, ''),
  'h35_bapiret': ('help', 'SAP ヘルプ（S/4HANA 2025）「BAPI BAPI_FMCABILLDOC_CREATE_MULT」（BAPI の例：エラーは RETURN の表に入る。TESTRUN を立てると DB を変えない）', H + '2240005993f2429088e42085ebf697c5/07b50af50e534065b642319b5a5e0526.html' + V, ''),
  'h35_bpapi': ('help', 'SAP ヘルプ（S/4HANA 2025）「Business Partner (A2X)」（API_BUSINESS_PARTNER：A_BusinessPartner と、得意先・仕入先などへのナビゲーション）', H + '44e06f22436c43e582db6ccd5250e29b/85043858ea0f9244e10000000a4450e5.html' + V, ''),
  'h35_bapiexp2': ('help', 'SAP ヘルプ（S/4HANA 2025）「BAPIs for Appropriation Requests」（BAPI とパラメータは BAPI Explorer（トランザクション BAPI）で見る）', H + 'a6bcb3e6679b4a31a9441939ec9430db/8ea2c6535e601e4be10000000a174cb4.html' + V, ''),
}
