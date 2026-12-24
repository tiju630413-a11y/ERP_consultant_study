# 出典の一覧（確認日 2026-12-24）
# g: グループ  t: 題名  u: URL  n: 補足（対象の製品・版など）
H = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/'
V = '?version=2025.002'
L = 'https://learning.sap.com/courses/'
LJ = 'https://learning.sap.com/learning-journeys/'
K = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
JP = L + 'executing-basic-erp-processes-with-sap-s-4hana-jp/'
EN = L + 'executing-basic-erp-processes-with-sap-s-4hana/'

S = {
  # SAP ヘルプ（S/4HANA 2025 FPS02 オンプレミス）
  'h_s4': ('help', 'SAP S/4HANA（オンプレミス）製品ページ', 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE' + V, '2025 FPS02'),
  'h_cancel': ('help', 'Cancellation of Goods Movements（在庫移動の取消）', H + '36802406aebb4b96b1598246e1d316ee/7bdbc353b677b44ce10000000a174cb4.html' + V, '2025 FPS02'),
  'h_grir': ('help', 'Postings at Goods Receipt and Invoice Receipt（入庫と請求書受領の転記）', H + 'af9ef57f504840d2b81be8667206d485/825eb6531de6b64ce10000000a174cb4.html' + V, '2025 FPS02'),
  'h_mr11': ('help', 'GR/IR Clearing Account Maintenance（GR/IR 勘定の清算）', H + 'af9ef57f504840d2b81be8667206d485/d95eb6531de6b64ce10000000a174cb4.html' + V, '2025 FPS02・検索の抜粋で確認'),
  'h_ivrev': ('help', 'Reversals（請求書照合の取消）', H + 'ed84b70c199d4470ae2e5ccb93b2e45b/4071b6531de6b64ce10000000a174cb4.html' + V, '2025 FPS02'),
  'h_retdel': ('help', 'Return Delivery（仕入先への返品）', H + '91b21005dded4984bcccf4a69ae1300c/e263bd534f22b44ce10000000a174cb4.html' + V, '2025 FPS02'),
  'h_mvt': ('help', 'Goods Movement Type（移動タイプの値の一覧）', H + 'ee6ff9b281d8448f96b4fe6c89f2bdc8/8b7b5fe73ef54063a2bfcfbe83cebd38.html' + V, '2025 FPS02'),
  # ABAP キーワードドキュメント
  'a_dbluw': ('help', 'ABAP Keyword Documentation: Database LUW', 'https://help.sap.com/http.svc/rc/abapdocu_750_index_htm/7.50/en-US/abendb_transaction.htm', 'ABAP 7.50'),
  'a_sapluw': ('help', 'ABAP Keyword Documentation: SAP LUW', 'https://help.sap.com/doc/abapdocu_758_index_htm/7.58/en-US/abensap_luw.htm', 'ABAP 7.58'),
  'a_rollback': ('help', 'ABAP Keyword Documentation: ROLLBACK WORK', 'https://help.sap.com/doc/abapdocu_758_index_htm/7.58/en-US/abaprollback.htm', 'ABAP 7.58'),
  # SAP Learning（SAP 公式の学習サイト）
  'l_basic': ('learn', 'Executing Basic ERP Processes with SAP S/4HANA（コース）', L + 'executing-basic-erp-processes-with-sap-s-4hana', '製品：S/4HANA Enterprise Management / Cloud Private Edition'),
  'l_basic_jp': ('learn', 'Executing Basic ERP Processes with SAP S/4HANA | JP（日本語版コース）', L + 'executing-basic-erp-processes-with-sap-s-4hana-jp', '日本語の用語の参考'),
  'l_po': ('learn', '購買発注管理の実行（Executing Purchase Order Management）', JP + '%E8%B3%BC%E8%B2%B7%E7%99%BA%E6%B3%A8%E7%AE%A1%E7%90%86%E3%81%AE%E5%AE%9F%E8%A1%8C', '日本語版。内容は英語版で確認'),
  'l_gr': ('learn', '購買発注に対する入庫の処理（Processing a Goods Receipt for a Purchase Order）', JP + '%E8%B3%BC%E8%B2%B7%E7%99%BA%E6%B3%A8%E3%81%AB%E5%AF%BE%E3%81%99%E3%82%8B%E5%85%A5%E5%BA%AB%E3%81%AE%E5%87%A6%E7%90%86', '日本語版。内容は英語版で確認'),
  'l_iv': ('learn', '仕入先請求書プロセスの実行および SAP S/4HANA Finance への統合', JP + '%E4%BB%95%E5%85%A5%E5%85%88%E8%AB%8B%E6%B1%82%E6%9B%B8%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AE%E5%AE%9F%E8%A1%8C%E3%81%8A%E3%82%88%E3%81%B3-sap-s-4hana-finance-%E3%81%B8%E3%81%AE%E7%B5%B1%E5%90%88', '日本語版。内容は英語版で確認'),
  'l_fi': ('learn', '財務会計と管理会計の概説（Outlining Financial and Management Accounting）', JP + '%E8%B2%A1%E5%8B%99%E4%BC%9A%E8%A8%88%E3%81%A8%E7%AE%A1%E7%90%86%E4%BC%9A%E8%A8%88%E3%81%AE%E6%A6%82%E8%AA%AC', '日本語版。内容は英語版で確認'),
  'l_ap': ('learn', '債務管理業務の管理（Managing Accounts Payable Operations）', JP + '%E5%82%B5%E5%8B%99%E7%AE%A1%E7%90%86%E6%A5%AD%E5%8B%99%E3%81%AE%E7%AE%A1%E7%90%86', '日本語版。内容は英語版で確認'),
  'l_so': ('learn', '受注管理の実行（Executing Sales Order Management）', JP + '%E5%8F%97%E6%B3%A8%E7%AE%A1%E7%90%86%E3%81%AE%E5%AE%9F%E8%A1%8C-1', '日本語版。内容は英語版で確認'),
  'l_sh': ('learn', '出荷プロセスの実行（Executing the Shipping Process）', JP + '%E5%87%BA%E8%8D%B7%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AE%E5%AE%9F%E8%A1%8C', '日本語版。内容は英語版で確認'),
  'l_ar': ('learn', '債権管理業務の管理（Managing Accounts Receivable Operations）', JP + '%E5%82%B5%E6%A8%A9%E7%AE%A1%E7%90%86%E6%A5%AD%E5%8B%99%E3%81%AE%E7%AE%A1%E7%90%86', '日本語版'),
  'l_pr_auto': ('learn', 'Creating Purchase Orders from Purchase Requisitions Automatically', L + 'automating-procurement-processes/creating-purchase-orders-from-purchase-requisitions-automatically_b8ef4a72-74ae-4236-8f5f-a64a2ee52658', ''),
  'l_pr_pe': ('learn', 'Carrying Out Procurement of Direct Materials（購買依頼と購買発注の説明）', L + 'implementing-sap-s-4hana-cloud-public-edition-sourcing-and-procurement/carrying-out-procurement-of-direct-materials-solution-process-steps_df81d8a6-5c63-4a5e-8074-1b50d0223d2d', 'Cloud Public Edition の講座'),
  'l_doctype': ('learn', 'Creating Document Types in Purchasing', L + 'cross-functional-customizing-in-sap-s-4hana-materials-management/creating-document-types-in-purchasing', ''),
  'l_pr_conv': ('learn', 'Creating a Purchase Order with Reference to a Purchase Requisition', L + 'business-processes-in-sap-s-4hana-sourcing-procurement/creating-a-purchase-order-with-reference-to-a-purchase-requisition', ''),
  'l_matval': ('learn', 'Analyzing Material Valuation（入出庫伝票と会計伝票）', L + 'business-processes-in-sap-s-4hana-sourcing-procurement/analyzing-material-valuation', ''),
  'l_imj': ('learn', 'Moving Goods with the Post Goods Movement App（MIGO）', L + 'inventory-management-and-physical-inventory-in-sap-s-4hana/moving-goods-with-the-post-goods-movement-app', ''),
  'l_imdoc': ('learn', 'Defining Inventory Management and Physical Inventory（在庫移動の伝票）', L + 'inventory-management-and-physical-inventory-in-sap-s-4hana/defining-inventory-management-and-physical-inventory-1', ''),
  'l_gmov': ('learn', 'Introducing Goods Movements（在庫移動の取消は元の入出庫伝票を参照）', L + 'experiencing-supply-chain-business-scenarios-in-sap-s-4hana-cloud-public-edition/introducing-goods-movements', 'Cloud Public Edition の講座'),
  'l_movana': ('learn', 'Exploring Selected Apps for Goods Movement Analysis（伝票なしに記録なし）', L + 'experiencing-supply-chain-business-scenarios-in-sap-s-4hana-cloud-public-edition/exploring-selected-apps-for-goods-movement-analysis_ae1a3b00-f88e-4339-b4d0-a5ac991ef387', 'Cloud Public Edition の講座'),
  'l_bmk': ('learn', 'Exploring the Return to Supplier (BMK) Scenario（仕入先への返品とクレジットメモ）', L + 'experiencing-supply-chain-business-scenarios-in-sap-s-4hana-cloud-public-edition/exploring-the-return-to-supplier-bmk-scenario_c73e0390-45fc-4929-95d1-8af0a467f0a9', 'Cloud Public Edition の講座'),
  'l_ivrev': ('learn', 'Handling Credit Memos and Reversals（請求書照合のクレジットメモと取消）', L + 'invoice-verification-in-sap-s-4hana/handling-credit-memos-and-reversals-1', ''),
  'l_billfi': ('learn', 'Processing a Customer Invoice（請求と会計伝票）', LJ + 'explore-integrated-business-processes-in-sap-s-4hana-/processing-a-customer-invoice_e4d0ed80-5cf2-4494-89bd-821d022b94a7', ''),
  'l_billtax': ('learn', 'Billing the Customer（請求の仕訳の例）', L + 'configuring-cross-application-processes-in-sap-s-4hana-sales-and-procurement/billing-the-customer', ''),
  'l_billrev': ('learn', 'Understanding the Interface between Sales and Distribution and Financial Accounting（取消・クレジットメモの転記）', L + 'configuring-billing-in-sap-s-4hana-sales/understanding-the-interface-between-sales-and-distribution-and-financial-accounting_a27005d1-cfe9-4d0a-a47d-6354a9d7d3e8', ''),
  'l_pgifi': ('learn', 'Executing Picking and Posting Goods Issue（出庫の会計転記）', L + 'detailing-production-accounting-by-order-in-sales-order-related-production/executing-picking-and-posting-goods-issue', ''),
  'l_sfs': ('learn', 'Understanding the Sell from Stock Process（出庫で売上原価、請求で売上）', LJ + 'implementing-sap-s-4hana-cloud-public-edition-for-sales-fundamental-business-processes/understanding-the-sell-from-stock-process_f487b5b8-429f-4f14-bacf-39d063789bad', 'Cloud Public Edition の講座'),
  'l_client': ('learn', 'クライアントの説明（Exploring Basic Data for Manufacturing and Product Management）', L + 'exploring-basic-data-for-manufacturing-and-product-management-in-sap-s-4hana/material-additonal-information', ''),
  'l_sloc': ('learn', 'Customizing Storage Location（プラントと保管場所）', L + 'exploring-basic-data-for-manufacturing-and-product-management-in-sap-s-4hana/customizing-storage-location', ''),
  'l_orgdel': ('learn', 'Maintaining the Organizational Units for Delivery Processing', L + 'configuring-delivery-processing-in-sap-s-4hana-sales/maintaining-the-organizational-units-for-delivery-processing', ''),
  'l_orgpur': ('learn', 'Identifying the Organizational Units in Procurement', L + 'business-processes-in-sap-s-4hana-sourcing-procurement/identifying-the-organizational-units-in-procurement', ''),
  'l_bp': ('learn', 'Configure Plants（ビジネスパートナの説明を含む）', LJ + 'configuring-sap-s-4hana-cloud-private-edition-asset-management/configure-plants', 'Cloud Private Edition の講座'),
  'l_docprin': ('learn', 'Configuring the Header and Line Items of Financial Accounting (FI) Documents', L + 'customizing-core-settings-in-financial-accounting-in-sap-s4hana/configuring-the-header-and-line-items-of-financial-accounting-fi-documents', ''),
  'l_defaults': ('learn', 'Maintaining Default Values（伝票原則：貸借が0で転記）', L + 'customizing-core-settings-in-financial-accounting-in-sap-s4hana/maintaining-default-values', ''),
  'l_numrange': ('learn', 'Explaining Document Types in Financial Accounting（番号範囲）', L + 'customizing-financial-document-control/explaining-document-types-in-financial-accounting', ''),
  'l_r2r': ('learn', 'Describing the Structure of a Document（会計伝票は2明細以上）', LJ + 'outlining-the-record-to-report-process-in-sap-s-4hana/describing-the-structure-of-a-document-and-identifying-some-of-the-most-relevant-control-elements-of-record-to-report-postings_b964f82c-3b41-47da-b4df-b6320c3c4a23', ''),
  'l_openitem': ('learn', 'Performing Open Item Clearing（未消込明細と消込）', L + 'customizing-core-settings-in-financial-accounting-in-sap-s4hana/performing-open-item-clearing', ''),
  'l_arclear': ('learn', 'Clearing Customer Open Items（得意先の消込）', L + 'closing-activities-in-receivables-management/clearing-customer-open-items_b35d0c32-a2ea-49af-9967-355ab0374de5', ''),
  'l_bankclr': ('learn', 'Processing Automatic Payments（銀行ファイルの入金）', L + 'customer-payments-in-receivables-management/processing-automatic-payments_c1f55720-ca93-4b92-9b71-ccf74bfb53ba', ''),
  'l_ret': ('learn', 'Managing Customer Returns（返品受注 RE）', L + 'functions-innovations-in-sap-s-4hana-sales/managing-customer-returns_f224d287-07ad-41fe-9897-2eb2ee4b33dc', ''),
  'l_retref': ('learn', 'Managing Customer Returns（参照して作る）', L + 'sap-s-4hana-cloud-private-edition-sales/managing-customer-returns', 'Cloud Private Edition の講座'),
  'l_retpe': ('learn', 'Executing Lean Customer Returns (BDD)（返品の流れの例）', L + 'implementing-sap-s-4hana-cloud-public-edition-sales-complaint-processing/executing-lean-customer-returns-bdd_ac40972d-cd34-4b9e-a32f-69225bcc252c', 'Cloud Public Edition の講座'),
  'l_complaint': ('learn', 'Introducing Complaints Management（品物が戻らない値引き）', L + 'implementing-sap-s-4hana-cloud-public-edition-sales-complaint-processing/introducing-complaints-management', 'Cloud Public Edition の講座'),
  'l_auth': ('learn', 'Maintaining User Authorizations with Roles and Profiles', L + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/maintaining-user-authorizations-with-roles-and-profiles', 'AS ABAP の権限'),
  'l_authpe': ('learn', 'Introducing the Authorization Concept（最小権限・職務分掌）', L + 'configuring-roles-and-authorizations-in-sap-ehs-management-environment-management/describing-the-authorization-concept_c2007f46-2166-4216-be72-8e5be0b8802b', 'Cloud Public Edition の説明'),
  'l_fiori': ('learn', 'Explaining SAP Fiori Authorization Model（OData の権限）', L + 'exploring-the-authorization-concept-for-sap-fiori-on-sap-s-4hana/explaining-sap-fiori-authorization-model', ''),
  'l_land': ('learn', 'System Landscape Options（3システム構成と移送）', L + 'technical-implementation-and-operation-ii-of-sap-s-4hana-and-sap-business-suite/system-landscape-options', ''),
  'l_tr': ('learn', 'Introducing Transport Requests and the Transport Process', L + 'introducing-sap-abap-platform-fundamentals/introducing-transport-requests-and-the-transport-process', ''),
  'l_landsep': ('learn', 'Introduction to SAP Software Logistics（環境を分ける）', L + 'technical-implementation-and-operation-ii-of-sap-s-4hana-and-sap-business-suite/sap-system-landscape-1', ''),
  'l_qas': ('learn', 'Describing Software Logistics for AS ABAP based SAP systems', L + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/describing-software-logistics-for-as-abap-based-sap-systems', ''),
  'l_landpe': ('learn', 'Choosing the System Landscape Type（Cloud Public Edition の構成）', LJ + 'administrating-the-sap-s-4hana-cloud-public-edition/choosing-the-system-landscape-type_b60e440b-5e23-400e-9b73-0840ae21a977', 'Cloud Public Edition の講座'),
  # SAP ナレッジベース記事（公開）
  'k_mvt': ('kba', 'KBA 3697643（移動タイプと取消の移動タイプ）', K + '3697643', ''),
  'k_f110': ('kba', 'KBA 3273670（自動支払プログラム F110）', K + '3273670', ''),
  'k_fbra': ('kba', 'KBA 3775251（消込の取消 FBRA と支払の取消）', K + '3775251', 'Cloud Public Edition'),
  'k_mr8m': ('kba', 'KBA 2445866（消込済みの請求書は MR8M で取消せない）', K + '2445866', ''),
  'k_vfgi': ('kba', 'KBA 3203110（請求を取消してから出庫を取消す）', K + '3203110', 'EWM を使う例'),
  'k_vl186': ('kba', 'KBA 3447752（VL09 のエラー VL186「請求済み」）', K + '3447752', ''),
  'k_follow': ('kba', 'KBA 3195296（後続の伝票があると在庫移動を取消せない）', K + '3195296', 'S/4HANA Cloud'),
  'k_vf11': ('kba', 'KBA 3575822（VF11 で請求伝票を取消す）', K + '3575822', ''),
  'k_651': ('kba', 'KBA 3597166（651 で返品在庫 → 453 で自社在庫）', K + '3597166', ''),
  # IPA
  'i_ip': ('ipa', 'ITパスポート試験 シラバス Ver.6.4（2025年4月改訂）', 'https://www.ipa.go.jp/shiken/syllabus/nl10bi0000007sxy-att/syllabus_ip_ver6_4.pdf', 'IPA'),
  'i_2027': ('ipa', '試験制度の変更（2027年4月から）', 'https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20261222.html', 'IPA・2026年12月22日公開'),
  # SAP の利用条件
  's_tou': ('legal', 'SAP Websites Terms of Use', 'https://www.sap.com/corporate/en/legal/terms-of-use.html', ''),
  's_copy': ('legal', 'SAP Copyright', 'https://www.sap.com/about/legal/copyright.html', ''),
  's_tm': ('legal', 'SAP Trademark', 'https://www.sap.com/about/legal/trademark.html', ''),
}
GROUPS = [('help', 'SAP ヘルプ（help.sap.com）'), ('learn', 'SAP Learning（learning.sap.com）'), ('kba', 'SAP ナレッジベース記事（公開）'), ('ipa', 'IPA（情報処理推進機構）'), ('legal', 'SAP の利用条件・商標')]
