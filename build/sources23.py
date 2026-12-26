# 第22段：残りのカードの「設定と導入」の出典（2026年12月26日に確かめた）
K = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
L = 'https://learning.sap.com/courses/'
J = 'https://learning.sap.com/learning-journeys/'
H = 'https://help.sap.com/'
S23 = {
  'h23_idocpp': ('help', 'Creating Outbound Partner Profile（WE20：パートナごとに、送るメッセージ（例：購買発注は ORDERS）と IDoc タイプ・受け手のポートを決める）', H + 'saphelp_470/helpdata/en/dc/6b809b43d711d1893e0000e8323c4f/content.htm', 'SAP ヘルプ（4.70）'),
  'h23_idocport': ('help', 'IDoc Interface（送るほうのパートナプロファイルでポートを選ぶ。そのポートは先に設定しておく）', H + 'SAPhelp_nw73/helpdata/en/4b/67fb3544aa3260e10000000a42189b/content.htm', 'SAP ヘルプ（NetWeaver 7.3）'),
  'l23_revrsn': ('learn', 'Configuring Reversal Reasons（取消の理由で、マイナスの転記と、別の転記日を許すかを決める。マイナスの転記では、元と同じ側にマイナスで記録する）', L + 'detailing-configuration-of-r2r-posting-processes/configuring-reversal-reasons', ''),
  'l23_revdoc': ('learn', 'Configuring Document Reversal（ふつうの取消とマイナスの転記。マイナスの転記には、会社コードと取消の理由の両方の許可が要る。消込済みの明細のある伝票は、消込を戻してから取り消す）', L + 'customizing-core-settings-in-financial-accounting-in-sap-s4hana/configuring-document-reversal', ''),
  'l23_revaud': ('learn', 'Identifying How to Reverse Journal Entries（2つの取消のしかたは会計上は同じ。マイナスの取消を認めない国もあるので、監査人と確かめる）', J + 'outlining-the-record-to-report-process-in-sap-s-4hana/identifying-how-to-reverse-journal-entries_c7c33143-d978-4dcf-9e36-d598531a44c6', ''),
  'l23_joulepre': ('learn', 'Identifying Technical Prerequisites（Joule は、製品の Identity Authentication でログオンし、Identity Provisioning でユーザーの割当を受ける。BTP のグローバルアカウントの権利を先に確かめる）', L + 'introducing-joule/identifying-technical-prerequisites-and-architecture', ''),
  'l23_joulepub': ('learn', 'Setting Up Joule for SAP S/4HANA Cloud Public Edition（前提：SAP Cloud Identity Services・SAP Build Work Zone, standard edition・BTP のサブアカウント・BTP の管理者の権限）', L + 'setting-up-joule-across-your-organizational-system-landscapes/setting-up-joule-for-sap-s-4hana-cloud-public-edition', ''),
  'l23_jouleias': ('learn', 'Assessing the Preparation Elements for Joule Architecture Integration and Provisioning（まとめた Joule の設定には、すべてのアプリが同じ Identity Authentication の本番のテナントで認証することが要る）', L + 'guiding-ai-driven-transformation-as-an-sap-enterprise-architect/assessing-the-preparation-elements-for-joule-architecture-integration-and-provisioning-1', ''),
  'l23_cconac': ('learn', 'Configuring Access Control（社内のホストとポート、仮想のホストとポートを登録する。仮想のホストは実在しない名前でもよい。登録のときに社内のホストに届くかを確かめられる）', L + 'sap-s-4hana-system-administration/configuring-access-control_f2fc5bd2-01bd-49c9-af5a-1f77950dfa94', ''),
  'l23_isset': ('learn', 'Setting Up SAP Integration Suite（Integration_Provisioner のロールコレクションで、SAP Integration Suite を開き、機能を有効にできる）', L + 'administering-sap-integration-suite/setting-up-sap-integration-suite', ''),
  'l23_iscap': ('learn', 'Activating Capabilities in SAP Integration Suite（API Management・Cloud Integration などの機能は、テナントに足してから使う。機能ごとのロールコレクションを BTP コックピットで割り当てる）', L + 'administering-sap-integration-suite/activating-capabilities-in-sap-integration-suite_ca7189bf-d171-4273-8120-ca17f8db5993', ''),
  'l23_mlact': ('learn', 'Describing Material Ledger（S/4HANA では品目元帳は初めから有効。実際原価計算を使うときは有効にする。在庫の金額を、さらに2つの通貨で持てる）', L + 'product-cost-planning-in-sap-s-4hana/describing-material-ledger', ''),
}
