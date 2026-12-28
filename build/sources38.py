# 第37段の出典：SAP Best Practices の資料のさがし方と、移行の技術名
K = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
L = 'https://learning.sap.com/courses/'
_PN = 'https://help.sap.com/docs/cloud-alm/getting-started-process-navigator/'
S38 = {
  # SAP ヘルプ：Process Navigator の使い方（公開）
  'h38_pnov': ('help', 'SAP ヘルプ「Getting Started With SAP Signavio Process Navigator」の Overview（SAP for Me の Services & Support › Application Management から開く。public/private cloud・on-premise・hybrid のすべての提供形態向け。画面の言語は English・French・German・Japanese・Portuguese・Simplified Chinese・Spanish。右上の検索で Solution Scenarios と Solution Processes を切り替え、Solution Scenario Version・Capability・Solution Component・Integration Relevant・Application・Application Role・Country/Region で絞る）', _PN + 'overview', ''),
  'h38_pnsp': ('help', 'SAP ヘルプ「Accessing Details of Solution Processes」（見出しで国・地域を切り替える。アイコンで IFRS・US GAAP の関係、既定の有効化から外れるか、追加のライセンスが要るかがわかる。Accelerators には、テストスクリプト・タスクチュートリアル・セットアップの手順など。どの資料がつくかはソリューションシナリオで決まる。翻訳があれば言語を選べる。まとめてのダウンロードは検索結果のページ）', _PN + 'exploring-solution-processes', ''),
  # SAP ヘルプ：Public のテストスクリプト（公開・サインインなしで読める）
  'h38_tsj45': ('help', 'SAP ヘルプ「直接材の調達 (J45_JP)」（SAP Best Practices for SAP S/4HANA Cloud Public Edition のテストスクリプト。目次は 目的・前提条件・概要テーブル・テスト手順・付録。バージョンと言語を選べ、PDF にできる。プロジェクト固有のステップは足す。値は米国の表記）', 'https://help.sap.com/docs/s4hana-cloud-best-practices/procurement-of-direct-materials-j45-jp/purpose?locale=ja-JP&version=2608.1', ''),
  # SAP Learning
  'l38_align': ('learn', 'SAP Learning「Aligning Business Processes with SAP Best Practices」（solution process と business process は同じ意味。Accelerators にテストスクリプトと、要るときはセットアップの手順。タスクチュートリアルがあると End-User Information のタブが出る。(SAP Cloud ALM) のテストスクリプトは、導入チームが最後の受入テストのテストケースを作るためのもの）', L + 'exploring-sap-cloud-erp/navigating-the-sap-best-practice-solution-processes-via-sap-signavio-process-navigator', ''),
  'l38_calm': ('learn', 'SAP Learning「Preparing Test Cases and Plans for User Acceptance Testing in SAP Cloud ALM」（テストスクリプトは Word の文書と、SAP Cloud ALM にアップロードする Excel の2つ。Excel にも前提・システムへのアクセス・ビジネスロール・マスタデータ・付録が入る。Test Preparation で Create → Upload、要らない節を消して Prepared。Test Plan で担当者と期間を決め、Test Execution で実行と欠陥の記録）', L + 'implementing-sap-s-4hana-cloud-public-edition/preparing-test-cases-and-plans-for-user-acceptance-testing-in-sap-cloud-alm_ddab417b-956e-4dc6-b4d7-ba025a6fa4e1', ''),
  # KBA（公開のプレビュー）
  'k38_puser': ('kba', 'KBA 3347013「Access restrictions to Accelerators in SAP Signavio Process Navigator for PSR users」（P ユーザでは Accelerators を見られず、ダウンロードもできない。自分の S ユーザを Universal ID につなぐ。PSR で会社の S ユーザをつないだ P ユーザは P ユーザ扱い）', K + '3347013', 'KBA の公開のプレビュー'),
  'k38_pir': ('kba', 'KBA 2776897「SAP S/4HANA Migration Cockpit: Collective KBA Migration object \"Purchasing info record\"/ \"Purchasing info record- extend existing record\"」（SIF_PURCH_INFREC・SIF_PURCH_INF_V2（Purchasing info record with conditions）・SIF_PURCH_INF_EXT）', K + '2776897', 'KBA の公開のプレビュー'),
  'k38_srcl': ('kba', 'KBA 3294580「SAP S/4HANA Migration Cockpit: Migration object \"MM - Source list\" doesn\'t support parallel jobs」（キーワードに SIF_SOURCE_LIST）', K + '3294580', 'KBA の公開のプレビュー'),
  'k38_lstar': ('kba', 'KBA 3016594「Migration Cockpit: \"Activity Type\" with multiple \"Cost Center Categories\"」（キーワードに SIF_LSTAR_CREATE。S/4HANA と Private）', K + '3016594', 'KBA の公開のプレビュー'),
  'k38_exch': ('kba', 'KBA 2672592「Exchange Rate Mandatory Check」（キーワードに SIF_EXCH_RATE。S/4HANA 1709 以前の KBA）', K + '2672592', 'KBA の公開のプレビュー'),
  'k38_po': ('kba', 'KBA 3532254「SAP S/4HANA Migration Cockpit: Collective KBA Migration object \"Purchase order (only open PO)\"」（MM - Purchase order (only open PO)（SIF_PUR_ORDER_2）と Purchase order (only open PO)（SIF_PURCH_ORDER））', K + '3532254', 'KBA の公開のプレビュー'),
  'k38_so': ('kba', 'KBA 2818627「Migration Cockpit: Collective KBA for migration object Sales orders (only open SO) (SIF_SALES_ORDER)」', K + '2818627', 'KBA の公開のプレビュー'),
  # 前からある KBA の題を、確かめた中身に合わせる
  'k19_migbp': ('kba', 'KBA 2848224「Migration Cockpit: Collective KBA for Business Partner (Customer, Supplier)」（Customer（SIF_CUSTOMER_2）・Supplier（SIF_VENDOR_2）と、組織のレベルを足す SIF_CUST_EXT_2・SIF_VEND_EXT_2）', K + '2848224', 'KBA の公開のプレビュー'),
  'k25_glap': ('kba', 'KBA 2853964「Migration Cockpit: Collective KBA for G/L Open Item or G/L Balance or FI AP Open Item or FI AR Open Item or FI - Historical balance」（FI - G/L account balance and open/line item（SIF_GL_BALANCES・SIF_GL_BALANCE）、FI - AP open item（SIF_AP_OPEN_ITEM・SIF_OPEN_ITEM_AP）、AR（SIF_AR_OPEN_ITEM・SIF_OPEN_ITEM_AR））', K + '2853964', 'KBA の公開のプレビュー'),
  # Process Navigator（サインインが要る。番号と名前・画面の置き場所だけを使う）
  'p38_pnpri': ('sap', 'SAP Signavio Process Navigator（SAP for Me・サインインが要る）「SAP Best Practices for SAP S/4HANA Cloud Private Edition」2025-FPS2・日本：業務の領域（Business Domain）ごとのスコープ項目の番号と英語の名前、パッケージの資料の種類（2026-12-28 に画面で確かめた）', 'https://me.sap.com/processnavigator/SolS/EARL_SolS-055/2025-FPS2?region=JP', 'サインインが要る'),
  'p38_pnsrch': ('sap', 'SAP Signavio Process Navigator（SAP for Me・サインインが要る）番号の検索：スコープ項目ごとに、Private（2022〜2025-FPS2）と Public（2602・2608）のどの版にあるか（2026-12-28 に画面で確かめた）', 'https://me.sap.com/processnavigator/globalSearch/J45', 'サインインが要る'),
}
DROP38 = ['c25_mig']
