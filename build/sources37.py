# 第36段の出典：弱い出典の置きかえと、地図に足す業務
_H = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/'
_Q = '.html?locale=en-US&state=PRODUCTION&version=2025.002'
def h(t, p): return ('help', 'SAP ヘルプ（S/4HANA 2025）' + t, _H + p + _Q, '')
S37 = {
  # 遡及請求
  'h37_rbcm': h('「Create Credit Memos and Debit Memos - Retroactive Billing」（App ID VFRB。価格の取り決めの変更は条件レコードの変更として表れる。影響を受けた請求伝票を見つけ、差のクレジットメモ・デビットメモを作る。シミュレーション・ログ・バックグラウンドのジョブ）', '7b24a64d9d0941bda1afa753263d9e39/6a3e3b17ea6d4efd858d73912c9f9535'),
  'h37_rbproc': h('「Processing Retroactive Billing Lists」（条件レコードを変えても一覧は自動でできない。クレジットメモ・デビットメモは請求伝票だけを参照する。差は条件タイプ PDIF で転記する。金額の一部は処理できない）', '7b24a64d9d0941bda1afa753263d9e39/4d23bd534f22b44ce10000000a174cb4'),
  'h37_rblist': h('「Retroactive Billing List」（前の伝票と後の伝票。取消された請求書・取消伝票・見積請求書は一覧に出ない）', '7b24a64d9d0941bda1afa753263d9e39/4a23bd534f22b44ce10000000a174cb4'),
  # 提供形態
  'h37_guihtml': ('help', 'SAP ヘルプ（S/4HANA Cloud Public Edition 2502 の新機能）「New SAP GUI for HTML App: Maintain Quota Arrangement」（SAP GUI for HTML のアプリ（App ID MEQ1）を SAP Fiori launchpad から使える）', 'https://help.sap.com/docs/SAP_S4HANA_CLOUD/ee9ee0ca4c3942068ea584d2f929b5b1/36d8c63b3faf47ea863f6d39a272f4e0.html?locale=en-US&state=PRODUCTION&version=2502.00', ''),
  's37_rise': ('sap', 'SAP サポート「RISE with SAP の導入の案内（Onboarding Resource Center）」（SAP Signavio は Premium・Premium Plus・Private Tailored Option、SAP Build は Premium・Premium Plus、SAP Datasphere と SAP Analytics Cloud は Premium Plus。SAP BTP は CPEA クレジットがあるとき）', 'https://support.sap.com/ja/product/onboarding-resource-center/rise.html', ''),
  # 有償支給の外注（日本）
  'h37_scc': h('「Subcontracting with Chargeable Components」（ビジネス機能 FI, LO, SCC for Japan（/SAPNEA/J_SCC_BF）を有効にする。品目元帳と併用できる）', '26b08c9979fa435faafcf6033ca0cf93/4bfddd7f0b0e3de4e10000000a42189e'),
  # BAdI
  'h37_mmimpd': h('「Prerequisites for Advanced Intercompany Stock Transfer」（Custom Logic のアプリで BAdI「Change Posting Date of Material Document Before First Validation」（MMIM_CREATE_GM_POSTING_DATE）を実装する）', 'af9ef57f504840d2b81be8667206d485/b6d480858e9042d2a2493c447637b2c6'),
  'h37_mrmchk': ('help', 'SAP ヘルプ（S/4HANA Cloud Public Edition 2608）「Business Add-Ins (BAdIs) for Invoice Processing」（Check Invoice Data：MRM_CHECK_INVOICE_CLOUD。請求書のヘッダと明細を、自社のチェックで確かめる。Custom Logic のアプリで実装）', 'https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/5a27c5f57c3f4dffa6881ca587b22571.html?locale=en-US&state=PRODUCTION&version=2608.500', ''),
  # テーブル
  'h37_einae': h('「Archiving Master Recipes (PP-PI-MD)」（EINA＝購買情報（一般のデータ）、EINE＝購買情報（購買組織のデータ））', 'e82623f79ddd475aa181ef4a17f0a5f2/c36fbd534f22b44ce10000000a174cb4'),
  'h37_mchseg': h('「Master Data for Segmentation」（バッチ管理のレベルが品目なら MCH1、プラントなら MCHA の項目を参照する）', '9832125c23154a179bfa1784cdc9577a/56b8b08408dc4b438d506cfc0b58b0e3'),
  'h37_mchint': h('「Integrity Check for Batch Classification」（プラントのレベルで分けて評価する品目では、バッチのマスタのテーブル MCHA に入る）', '4eb099dbc8a6435c9b36a854a7e05522/95fdb753128eb44ce10000000a174cb4'),
  # 地図に足す業務
  'h37_faint': h('「Integration」（資産会計：購買発注で資産に勘定設定すると、最初の入庫か請求書の受取までは資産を変えられる。評価する入庫では、購買発注にもとづく金額が固定資産に資産計上される）', '67e323b7117e4c91869c258933f47182/d8b34a523a8b077de10000000a445394'),
  'h37_aa': h('「Entering Account Assignments」（評価する入庫を転記できるのは、勘定設定のカテゴリが原価センタ・資産・プロジェクト（消費の転記）などの明細）', 'af9ef57f504840d2b81be8667206d485/b47db65334e6b54ce10000000a174cb4'),
  'h37_plo': h('「Creating a Planned Order」（計画手配を作ると、部品表を展開し、部品表の明細を構成品目として計画手配にコピーする）', '9905622a5c1f49ba84e9076fc83a9c2c/87ff6354c08b063de10000000a441470'),
  'h37_bomalt': h('「Selecting a Bill of Material Alternative」（製造指図で部品表の代替を選ぶ。製造バージョンに作業手順があれば、それも指図にコピーされる）', '34de0103497c4b80a7c7fbf6952ff971/c701b753128eb44ce10000000a174cb4'),
  'h37_prodord': h('「Creating a Production Order」（製造指図は、計画手配の変換で自動でも作られる）', '9905622a5c1f49ba84e9076fc83a9c2c/9afa6b54166b033de10000000a441470'),
  'h37_qn': h('「Quality Notifications (QM-QN)」（お客さまの苦情などで品質通知を作る。カタログのコードで不良・原因・作業を記録。検査の中でも作れる。不良をバッチ・検査ロット・製造指図などにひもづける）', '2bc3ee8d1c83404e8cf62418640004f2/f673bd534f22b44ce10000000a174cb4'),
  'h37_qnret': h('「Functions for Processing Return Deliveries」（検査で記録した不良（通知タイプ F2）を、手で、または自動で品質通知（Q2）にできる。品質通知から、検査ロットの使用決定の記録へ進める）', '2bc3ee8d1c83404e8cf62418640004f2/a76eb6535fe6b74ce10000000a174cb4'),
  'h37_wbs': h('「Creating a Work Breakdown Structure (WBS)」（指図や WBS 要素の原価は、決済で原価センタ・プロジェクト・固定資産・G/L 勘定などへ最後に配分する。Project Builder）', 'f049a59301a94f1c9bb60ca8394db217/ea66d0531d8b4208e10000000a174cb4'),
  'h37_capinv': h('「Budget Monitoring Using Statistical Orders or WBS Elements」（投資には、CO の指図か WBS 要素を勘定設定に入れられる。指図やプロジェクトが主な勘定設定の対象で、定期的に資産会計へ決済する）', '67e323b7117e4c91869c258933f47182/f8212c53d212336ae10000000a441470'),
}
# 使わなくなった出典（SAP 以外の人が書いたもの）。一覧から外す
DROP37 = ['b21_vfrb', 'c16_press', 'c16_pubpriv', 'c16_pwc', 'c17_build', 'c17_cpcio', 'c21_scc', 'c25_gw', 'c32_mmimpd', 'c32_mrmchk', 'x13_jploc']
