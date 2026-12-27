# 第32段の出典：拡張の決め方・IDoc・ATC
H = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/'
K = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
L = 'https://learning.sap.com/courses/'
V = '?locale=en-US&state=PRODUCTION&version=2025.002'
S33 = {
  'h33_sdidoc': ('help', 'SAP ヘルプ（S/4HANA 2025）「Integration of Sales and Returns with External Buyers Using IDocs」（ORDERS・ORDRSP・DELVRY・INVOIC と、返品の流れ）', H + '7b24a64d9d0941bda1afa753263d9e39/6222a7ef62294a45b437e4d2e99525b7.html', ''),
  'h33_sdedi': ('help', 'SAP ヘルプ（S/4HANA 2025）「Electronic Data Interchange / IDoc Interface (SD-EDI)」（SAP は EDI の変換のしくみを用意していない）', H + '7b24a64d9d0941bda1afa753263d9e39/3854b753128eb44ce10000000a174cb4.html' + V, ''),
  'h33_aleedi': ('help', 'SAP ヘルプ（S/4HANA 2025）「ALE/EDI Business Processes」（EDI の標準への変換は外の EDI のしくみ・テストツール・IDoc の表示・SD と MM は出力の管理を使う）', H + '062ed7abd94a43a6a4bce8a906f9494e/840cc253d0a4b54ce10000000a174cb4.html' + V, ''),
  'h33_delins': ('help', 'SAP ヘルプ（S/4HANA 2025）「Intermediate Documents for Delivery Schedules」（納入日程の IDoc・IDOC_INPUT_DELINS・日程契約のさがし方）', H + '7b24a64d9d0941bda1afa753263d9e39/3f59b953495bb44ce10000000a174cb4.html' + V, ''),
  'h33_mmconf': ('help', 'SAP ヘルプ（S/4HANA 2025）「Receiving Vendor Confirmations via EDI」（発注確認と出荷通知・確認管理キー・分けて届いた確認の扱い）', H + 'af9ef57f504840d2b81be8667206d485/877db65334e6b54ce10000000a174cb4.html' + V, ''),
  'h33_mmiv': ('help', 'SAP ヘルプ（S/4HANA 2025）「Invoices Received via EDI (MM-IV)」（INVOIC・INVOIC01・処理コード INVL・できないこと・設定）', H + 'af9ef57f504840d2b81be8667206d485/2d6fb6531de6b64ce10000000a174cb4.html' + V, ''),
  'h33_snc': ('help', 'SAP ヘルプ（SAP SNC 7.0）「Purchase Order Collaboration」（IDoc ORDRSP.ORDERS05・DESADV.DELVRY03 の例）', 'https://help.sap.com/saphelp_snc70/helpdata/EN/48/196210886e4e6fe10000000a42189c/content.htm', ''),
  'h33_matale': ('help', 'SAP ヘルプ（SAP MDG）「Set Up Data Replication Using ALE」（MATMAS と CLFMAS・配布モデル・BD10 で試し BD87 で確かめる）', 'https://help.sap.com/saphelp_mdg80/helpdata/en/64/a5cb5285135721e10000000a423f68/content.htm', ''),
  'h33_chgptr': ('help', 'SAP ヘルプ「Activating Change Pointers」（メッセージタイプごとに有効にする BD50・変更を見る項目・全体を有効にする）', 'https://help.sap.com/saphelp_em92/helpdata/en/4a/6dcbe9c95261a3e10000000a421937/content.htm', ''),
  'k33_pocond': ('kba', 'KBA 2476238 - The Segment E1EDP05 / E1EDK05 is missing in the outbound IDoc - ERP and S/4HANA', K + '2476238', ''),
  'k33_mrparea': ('kba', 'KBA 2268203 - Not possible to Update / Transfer MRP Area when using Message Type MATMAS.', K + '2268203', ''),
  'k33_matmodel': ('kba', 'KBA 3602419 - No communication iDoc triggered for message type MATMAS due to missing distribution model', K + '3602419', ''),
  'k33_matcp': ('kba', 'KBA 3355391 - FAQ: Change pointers in Material Master', K + '3355391', ''),
  'k33_matbd21': ('kba', 'KBA 3727479 - No master iDoc set up for message type MATMAS in t-code BD21', K + '3727479', ''),
  'k33_bprole': ('kba', 'KBA 2969278 - BP role not created from data in CREMAS/DEBMAS IDoc', K + '2969278', ''),
  'k33_bpnum': ('kba', 'KBA 3645652 - Error CVI_MAPPING011 occurs during BP replication with DEBMAS/CREMAS Idoc', K + '3645652', ''),
  'k33_bpbank': ('kba', 'KBA 3344959 - DEBMAS and CREMAS do not delete Bank Details (LFBK or KNBK)', K + '3344959', ''),
  'k33_bpchg': ('kba', 'KBA 3781235 - IDOC Not Triggered Automatically Upon Customer/Vendor Updates', K + '3781235', ''),
  'k33_sdwarn': ('kba', 'KBA 2820950 - Message type W and I does not work for BADI SD_SLS_CHECK_BEFORE_SAVE', K + '2820950', ''),
  'l33_ext': ('learn', 'SAP Learning「Explaining the Extensibility Possibilities, Depending on the SAP S/4HANA Version」（画面・項目・CDS・ロジック・アプリ・帳票ごとの方法）', L + 'expanding-sap-s-4hana-using-key-user-side-by-side-extensibility/explaining-the-extensibility-possibilities-depending-on-the-sap-s-4hana-version', ''),
  'l33_ku': ('learn', 'SAP Learning「Explaining Key User Extensibility」（キーユーザーの道具は Fiori アプリで、すべての導入形態で使える）', L + 'practicing-clean-core-extensibility-for-sap-s-4hana-cloud/explaining-key-user-extensibility_c7f6cbcb-ed54-4f1d-8e76-4a6e311e3cfa', ''),
}
