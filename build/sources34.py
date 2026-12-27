# 第33段の出典：OData・API と権限オブジェクト
H = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/'
V = '?locale=en-US&state=PRODUCTION&version=2025.002'
PUR = H + '91af7f8d3acd47da90d33aaacfcd0d59/'
SLS = H + '19d48293097f4a2589433856b034dfa5/'
INV = H + 'eb2a39dd0c124fed8252f684002d55e1/'
PRD = H + 'a6f0333202384ba2b48a841a4a6deb1b/'
AU = H + 'c6c3ffd90792427a9fee1a19df5b0925/'
FIO = H + '22bbe89ef68b4d0e98d05f0d56a7f6c8/'
S34 = {
  # API のしくみ
  'h34_apiroot': ('help', 'SAP ヘルプ（S/4HANA 2025）「APIs for Sourcing and Procurement」（OData の API は同期で呼ぶ。SOAP の API はメッセージで送り、送った側は受けとりの知らせを受ける。B2B では別の応答のメッセージを使うことが多い。API の資料は英語だけ）', PUR + '5f7095b41b784745925dc5dea4158149.html' + V, ''),
  'h34_fioimpl': ('help', 'SAP ヘルプ（S/4HANA 2025）「Implement SAP Fiori Apps」（OData のサービスを有効にする：V2 は /IWFND/MAINT_SERVICE、V4 は /IWFND/V4_ADMIN）', H + '1317b7d3a93c4763a041b49532666fd7/8bc12306fb18453ab83d6d8ee75c925d.html' + V, ''),
  'h34_v4grp': ('help', 'SAP ヘルプ（S/4HANA 2025）「Activating OData Services via Service Groups」（OData V4 は、サービスグループを /IWFND/V4_ADMIN で公開して使う）', FIO + '10ac7f6e59fa43508d486aa8997384c1.html' + V, ''),
  'h34_srvsv': ('help', 'SAP ヘルプ（S/4HANA 2025）給与管理の権限の例（S_SERVICE の項目 SRV_NAME に、R3TR IWSV や R3TR IWSG のサービス名、SRV_TYPE にサービスの種類）', H + '43852b36d52c47b0809eddf419f203b9/3f9057a97687453694f949ef638db699.html' + V, ''),
  # 購買
  'h34_prv2': ('help', 'SAP ヘルプ（S/4HANA 2025）「Purchase Requisition - OData V2」（API_PURCHASEREQ_PROCESS_SRV：1つの変更のまとまりで更新できる購買依頼は1つ・使える HTTP のメソッド・対応する伝票タイプ・要る権限オブジェクト M_BANF_BSA・EKG・EKO・WRK・AIF でのエラーの監視）', PUR + '43c43f584eff2160e10000000a44147b.html' + V, ''),
  'h34_props': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Purchase Requisition」（登録・読む・Validate・EnableForPurchasing などの操作）', PUR + '9fcd8bf3ff7644faa16c92a010e53fa1.html' + V, ''),
  'h34_prnew23': ('help', 'SAP ヘルプ（S/4HANA 2023 の新機能）購買依頼の API（API_PURCHASEREQ_PROCESS_SRV は 2024 で非推奨にする予定と書かれている）', H + 'f5d3e1005efd4e86acf9a65abf428082/f397048b923f416eb5cb352ecc45646f.html?locale=en-US&state=PRODUCTION&version=2023.002', '2023 の版の資料'),
  'h34_prv4': ('help', 'SAP ヘルプ（新機能）「Use Contract for Limit as a Source of Supply for Purchase Requisitions」（購買依頼の OData V4 の API は api_purchaserequisition_2）', H + 'f5d3e1005efd4e86acf9a65abf428082/4fdc2983d4934ae4b70746651b6f4131.html' + V, ''),
  'h34_cdslife': ('help', 'SAP ヘルプ（S/4HANA 2025）「Lifecycle of a Released CDS View」（リリースされた CDS ビューは、非推奨から少なくとも12か月たち、使えなくする予定日を12か月前までに知らせてから使えなくなる）', H + 'ee6ff9b281d8448f96b4fe6c89f2bdc8/a83833b222a34414998d74fff2e86a34.html' + V, ''),
  'h34_podep': ('help', 'SAP ヘルプ（S/4HANA 2025）「Purchase Order (OData V2) - (Deprecated)」（後継は Purchase Order (OData V4)。非推奨は、V2 と V4 の両方がある Private などで関係する）', PUR + 'acd2da57df6cc525e10000000a4450e5.html' + V, ''),
  'h34_pov4': ('help', 'SAP ヘルプ（S/4HANA 2025）「Purchase Order (OData V4)」（サービス API_PURCHASEORDER_2・srvd_a2x・版 0001。一度に読める件数と、$top で広げる例）', PUR + 'c89eec80ec2043d980cb7b8c89e0a00a.html' + V, ''),
  'h34_pcops': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Purchase Contracts」（API_PURCHASECONTRACT_PROCESS_SRV;v=0002：承認・却下・承認の取り下げ）', PUR + '5f95ba30c1d048fd8621e7cdda120017.html' + V, ''),
  'h34_saops': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Purchase Scheduling Agreement」（API_SCHED_AGRMT_PROCESS_SRV：ヘッダと明細のリリース・承認の取り下げ）', PUR + 'fdd06a2f802c410d8c65736750770426.html' + V, ''),
  'h34_pir': ('help', 'SAP ヘルプ（S/4HANA 2025）「Purchasing Info Record」（API_INFORECORD_PROCESS_SRV：購買情報と条件）', PUR + 'ada6405e7f054130a3d409daec77de67.html' + V, ''),
  # 在庫・入荷
  'h34_stock': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Material Stock API」（API_MATERIAL_STOCK_SRV：在庫の数量を読む。保管場所・在庫タイプごとの例もある）', INV + 'dfc5b3e292874297843ed6cfb08eb83a.html' + V, ''),
  'h34_resv': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Reservation Document API」（API_RESERVATION_DOCUMENT_SRV：読む・登録・変更・削除）', INV + '025cdccd12e4438f95788d5e3acfdb12.html' + V, ''),
  'h34_pidoc': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Physical Inventory Document API」（API_PHYSICAL_INVENTORY_DOC_SRV：棚卸伝票の登録・数の入力・差異の転記 PostDifferences・再棚卸 InitiateRecountOnItem）', INV + '05902cf186d2490f974a72b465e7a89b.html' + V, ''),
  'h34_inbdlv': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Inbound Delivery API」（API_INBOUND_DELIVERY_SRV;v=2：PutawayOneItem・PutawayAllItems など）', H + '2f36056ae9a044bba55bcbad204b7bc5/f3ff58c5e7ec43c7b55a503be6633567.html' + V, ''),
  # 販売
  'h34_inq': ('help', 'SAP ヘルプ（S/4HANA 2025）「Sales Inquiry - Read (A2X)」（引合の API：API_SALES_INQUIRY_SRV。読むだけ）', SLS + '3913cc82abf14e5ca269ff691c7a2958.html' + V, ''),
  'h34_quot': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Sales Quotation (A2X)」（見積の API：API_SALES_QUOTATION_SRV）', SLS + '2b0518944d594650bc1f882c4e88e6ed.html' + V, ''),
  'h34_sosim': ('help', 'SAP ヘルプ（S/4HANA 2025）「Examples for Sales Order - Simulate (A2X, OData V2)」（API_SALES_ORDER_SIMULATION_SRV：価格・ATP・与信の確認を、受注を保存せずに試す）', SLS + '356340f1cd584bb899a5260115d24f13.html' + V, ''),
  'h34_scon': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Sales Contract (A2X, OData V2)」（販売の契約の API：API_SALES_CONTRACT_SRV）', SLS + 'e2257a45836042b2ae643135815a978d.html' + V, ''),
  'h34_dmr': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Debit Memo Request (A2X, OData V2)」（デビットメモ依頼の API：API_DEBIT_MEMO_REQUEST_SRV）', SLS + '532dc8b53fe0402d9f8d981eaaee24e1.html' + V, ''),
  'h34_slsappr': ('help', 'SAP ヘルプ（S/4HANA 2025）「Approval Workflows in an External System」（承認の依頼をリリース・却下できる API：受注 API_SALES_ORDER_SRV・見積 API_SALES_QUOTATION_SRV・返品 API_CUSTOMER_RETURN_SRV・クレジットメモ依頼 API_CREDIT_MEMO_REQUEST_SRV・販売の契約 API_SALES_CONTRACT_SRV。担当者への差し戻しはできない）', H + '7b24a64d9d0941bda1afa753263d9e39/32cbfc031df8468fb422813a2211f6e3.html' + V, ''),
  'h34_sdauth': ('help', 'SAP ヘルプ（S/4HANA 2025）「Customer Return - Simulate (A2X)」（要る権限：S_SERVICE、V_VBRK_FKA（請求タイプ）、V_VBRK_VKO（請求の販売組織）など）', SLS + '8b21e92ee26b4da29f0ce9654a1d587e.html' + V, ''),
  # マスタ
  'h34_prodapi': ('help', 'SAP ヘルプ（S/4HANA 2025）「APIs for Product Master」（OData の API_PRODUCT_SRV と、SOAP の ProductMDMBulkReplicateRequest_In など）', H + 'd761beaeedd949c18213f449f4617250/a8661dda13ef407abc16902e4da68361.html' + V, ''),
  'h34_sorg': ('help', 'SAP ヘルプ（S/4HANA 2025）販売組織の API（API_SALESORGANIZATION_SRV）', H + 'b3438d89db5040508a3873ad6c6e55bc/2418326d6009458ab7acb72b2b747cca.html' + V, ''),
  'h34_bom': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Bills of Material (Version 2)」（API_BILL_OF_MATERIAL_SRV;v=2：BOM と明細の登録は $batch で送る）', H + '9f047b05da4545ca8f9ebfc22acefd06/ac29c05833e44980ab6b236e409f2429.html' + V, ''),
  # 会計
  'h34_glapi': ('help', 'SAP ヘルプ（S/4HANA 2025）総勘定元帳の API の一覧（名前・技術名・種類：OData と SOAP。仕訳の転記 JournalEntryCreateRequestConfirmation_In、消込 JournalEntryBulkClearingRequest_In など）', H + '3ab6e6fc510f4840a5508e126ef01e22/610d1f7204d94644950928f575782f22.html' + V, ''),
  'h34_jeitem': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Journal Entry Item - Read (A2X)」（API_JOURNALENTRYITEMBASIC_SRV：仕訳の明細と、原価センタ・会社コードなどのマスタを読む）', H + '3ab6e6fc510f4840a5508e126ef01e22/8aa29c6ac8234f9a9b975b3900aa002d.html' + V, ''),
  # 生産・品質・保全
  'h34_prodord': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Production Order (Version 2)」（API_PRODUCTION_ORDER_2_SRV：計画手配からの変換 ConvertPlannedOrder・リリース ReleaseOrder）', PRD + 'ed408e9ecb144e6eb09e6883d25a7262.html' + V, ''),
  'h34_pconf': ('help', 'SAP ヘルプ（S/4HANA 2025）製造指図の確認の API（API_PROD_ORDER_CONFIRMATION_2_SRV：作業の時間の確認と、時刻イベントの確認）', PRD + 'e77b762e243b4045ad1f1f048f6aab87.html' + V, ''),
  'h34_plnord': ('help', 'SAP ヘルプ（S/4HANA 2025）「Operations for Planned Order」（計画手配の API：登録・変更・日程計画）', PRD + '9622aec3c7ce4b83a9d00cfb46d72ff0.html' + V, ''),
  'h34_insp': ('help', 'SAP ヘルプ（S/4HANA 2025）「Read Inspection Lot Data」（API_INSPECTIONLOT_SRV：検査ロット・検査の作業・結果）', H + 'a08e12a754cf4891b41a01a285d065bb/580e2068c2dc4951a6b91255fd668425.html' + V, ''),
  'h34_pmapi': ('help', 'SAP ヘルプ（S/4HANA 2025）「APIs for Maintenance Management」（設備・機能場所・保全通知・保全指図・保全計画・測定点などの API）', H + '9a02a02d849d4b38a7320d94a71d2a22/13d40bd35fc74d289e81fc284a928448.html' + V, ''),
  'h34_equi': ('help', 'SAP ヘルプ（S/4HANA 2025）設備の API（API_EQUIPMENT）', H + '9a02a02d849d4b38a7320d94a71d2a22/d1e3c797d3f44120b552d0e64680e445.html' + V, ''),
  # 権限
  'h34_tabudis': ('help', 'SAP ヘルプ（S/4HANA 2025）「S_TABU_DIS (Table Maintenance (Using Standard Tools Such as SM30))」（項目 DICBERCLS（権限グループ）と ACTVT。設定すると、許した表だけ保守できる）', AU + '6d04dd5321e8424de10000000a174cb4.html' + V, ''),
  'h34_tabunam': ('help', 'SAP ヘルプ（S/4HANA 2025）「Import Foreign Exchange Rates」（S_TABU_NAM「Table Access by Generic Standard Tools」：項目 ACTVT と TABLE）', H + '848f8ce21bcd4f67bce77494799e2257/103f7a57015b8a1be10000000a44147b.html' + V, ''),
  'h34_rfc': ('help', 'SAP ヘルプ（S/4HANA 2025）「Authorizations for Communication with SAP Convergent Charging」（S_RFC：RFC_TYPE・RFC_NAME・ACTVT 16 の例）', H + 'fc005cff24e9430691c1e05ffd5f0eee/51cca23808074600844d3aaa171f94b6.html' + V, ''),
  'h34_develop': ('help', 'SAP ヘルプ（S/4HANA 2025）「Backend Authorization for Predictive Scenarios」（S_DEVELOP：DEVCLASS・OBJTYPE・OBJNAME・P_GROUP・ACTVT の例）', H + '6b356c79dea443c4bbeeaf0865e04207/0166f255684c491da86d64e2f20f1669.html' + V, ''),
  'h34_btch': ('help', 'SAP ヘルプ（S/4HANA 2025）「Schedule Jobs for Cash Concentration」（S_BTCH_JOB：JOBACTION（DELE・LIST・RELE・MODI・PLAN・PROT・SHOW）と JOBGROUP。S_PROGNAM：P_ACTION と P_PROGNAM）', H + 'ac319d8fa4ea4624b40a58d23e3c4627/d9c06fe4202f43f68a87bbeb0b346dcc.html' + V, ''),
  'h34_srf': ('help', 'SAP ヘルプ（S/4HANA 2025）「App Implementation: Run Statutory Reports」（S_START（TADIR のオブジェクトの開始の権限）：AUTHPGMID・AUTHOBJTYP・AUTHOBJNAM、S_TCODE：TCD、S_APPL_LOG：ALG_OBJECT・ALG_SUBOBJ・ACTVT の例）', H + '3cc1da1e1e364fadb9b1af653a9597d2/d338d357ef1db40ce10000000a441470.html' + V, ''),
  'h34_applog': ('help', 'SAP ヘルプ（S/4HANA 2025）「App Implementation: Assortment Module Management」（S_APPL_LOG：ACTVT 03 でアプリケーションログを表示。ALG_OBJECT と ALG_SUBOBJ）', H + '9905622a5c1f49ba84e9076fc83a9c2c/4ba5068b2f784caca066c81a468e4e8b.html' + V, ''),
  'h34_icf': ('help', 'SAP ヘルプ（S/4HANA 2025）「Authorizations in SAP S/4HANA」（S_ICF：ICF_FIELD SERVICE と ICF_VALUE の例、S_START の例）', H + '738a456365c0414faba6426d05fd8674/1b18690b5b73489caeaa940d72621a6c.html' + V, ''),
  'h34_mdgauth': ('help', 'SAP ヘルプ（S/4HANA 2025）「Authorization Objects Used by MDG, Consolidation and Mass Processing and Central Governance」（F_KNA1_BUK：得意先の会社コード、B_BUPA_RLT：BP ロール、B_BUPA_GRP：BP の権限グループ など）', H + '6d52de87aa0d4fb6a90924720a5b0549/5ad168b300df44888dd3d8a66b7f7548.html' + V, ''),
  'h34_prauth': ('help', 'SAP ヘルプ（S/4HANA 2025）「API_PPS_PurchaseRequisition_2」（M_BANF_EKG：購買依頼の購買グループ、M_BANF_EKO：購買依頼の購買組織、M_RAHM_EKO：契約の購買組織）', H + '45a20bd578444c3ca88e4c1a84d8cadc/520cac3599e849a49c07645d95b86315.html' + V, ''),
  'h34_bilauth': ('help', 'SAP ヘルプ（S/4HANA 2025）「Authorizations (SD-BIL)」（請求伝票を読むときの V_VBRK_FKA：FKART・ACTVT と V_VBRK_VKO）', H + '7b24a64d9d0941bda1afa753263d9e39/797dc1536ca9b54ce10000000a174cb4.html' + V, ''),
  'h34_dlvauth': ('help', 'SAP ヘルプ（S/4HANA 2025）「Authorizations for Deliveries」（V_LIKP_VST：出荷ポイント・入荷ポイント VSTEL と ACTVT）', H + 'c7894a248ca14f74aca67f97528e5ad7/16c12c74b0264f51987e0226bf0ea878.html' + V, ''),
  'h34_nodata': ('help', 'SAP ヘルプ（S/4HANA 2025）「No Or Too Little Data Is Shown in the App」（CDS のアクセス制御で、権限のないデータは何も言わずに外される。SU53 にも出ず、トレースは成功だけを示すことがある）', FIO + '6a779d9b8bb642d3aa55a58b0dcdafe1.html' + V, ''),
  'h34_trouble': ('help', 'SAP ヘルプ（S/4HANA 2025）「Troubleshooting Authorization Problems」（SU53 と、ST01 の権限のトレース）', AU + '2204dd5321e8424de10000000a174cb4.html' + V, ''),
  'h34_fioup': ('help', 'SAP ヘルプ（S/4HANA 2025）「Follow-on Activities after SAP Fiori Upgrade」（SAP が出す初期値 SU22、会社で直す初期値 SU24、アップグレードの SU25、ロールの PFCG）', FIO + 'a4c2d0af134d46c8871da7bef01745c7.html' + V, ''),
  'h34_demorole': ('help', 'SAP ヘルプ（S/4HANA 2025）「Role for Mass Change」（本番では、見本のロールから始めず、SU22 の初期値で新しいロールを作る。* の値は1つずつ確かめる）', H + '1b4bdbde3faf42e7a1d477e7691646eb/2348dee66ce84f5dab519d3884de3bc0.html' + V, ''),
  'a34_authchk': ('help', 'ABAP キーワードドキュメント（7.58）「AUTHORITY-CHECK OBJECT」（sy-subrc 0・4・12、更新タスクの中では調べない、FOR USER の危険、CDS のアクセス制御は暗黙の権限チェック、SU53）', 'https://help.sap.com/doc/abapdocu_758_index_htm/7.58/en-US/abapauthority-check.htm', ''),
}
