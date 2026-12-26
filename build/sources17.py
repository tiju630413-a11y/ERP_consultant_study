# 出典の追加（第16段：2027年からの知識・クラウドの道具・研修シナリオのきっかけ）
L17 = 'https://learning.sap.com/courses/'
S17 = {
  # ---- 保守の期限 ----
  'n17_maint': ('legal', 'SAP News「SAP Maintains Commitment to Help Customers...」（Business Suite 7 は2027年末まで、延長保守は2030年末まで。延長は保守の基準に2ポイント上乗せ。NetWeaver 7.5 と BW 7.5 も同じ期限）', 'https://news.sap.com/?p=177381', 'SAP のニュース（2020年）'),
  'n17_2030': ('legal', 'SAP News（2030年末で終わること：AS Java 7.5 の Java の支援の取り決め。2031年からはカスタマー固有の保守で、次の版はない）', 'https://news.sap.com/?p=247604', 'SAP のニュース'),
  'c17_nw75': ('com', 'SAP の社員のブログ「Maintenance strategy for SAP NetWeaver 7.5 fully aligned with SAP Business Suite 7」（NetWeaver 7.5 と BW 7.5 は2027年末・延長2030年末。BW/4HANA は少なくとも2040年まで）', 'https://blogs.sap.com/t5/technology-blogs-by-sap/maintenance-strategy-for-sap-netweaver-7-5-fully-aligned-with-sap-business/ba-p/13456253', ''),
  'l17_pomig': ('learn', 'Understanding the Rationale for a Migration（PO から Integration Suite へ移る主な理由は、PO の保守の期限：2027年末、延長は2030年末）', L17 + 'sap-process-orchestration-to-sap-integration-suite-migration/understanding-the-rationale-for-a-migration', ''),
  'a17_pomig': ('learn', 'SAP Architecture Center（PI/PO からの移行：Migration Assessment は Integration Suite の機能、Edge Integration Cell）', 'https://architecture.learning.sap.com/docs/ref-arch/9a5f7b59dc/1', 'SAP の参照アーキテクチャ'),
  'n17_cp': ('legal', 'SAP News「SAP Announced Final Transition Period for Compatibility Packs for SAP S/4HANA On Premise」（多くの互換性パックの使う権利は2025年12月31日まで。オンプレミスは最後の移行の期間として2026年5月末まで）', 'https://news.sap.com/2025/12/sap-announced-final-transition-period-for-compatibility-packs-for-sap-s-4hana-on-premise/', 'SAP のニュース（2025年12月）'),
  'c17_cp': ('com', 'SAP の社員のブログ「Compatibility Scope: What happens after 2025/2030」（使う権利が終わると、パッチや法改正をふくむサポートも終わる。CS・LE-TRA・PP-PI は2030年末まで）', 'https://blogs.sap.com/2022/08/09/compatibility-scope-what-happens-after-2025-2030/', ''),
  'c17_cpcio': ('com', 'CIO「Upgrade or else, SAP warns as end of S/4HANA Compatibility Pack licensing nears」（互換性パックの使う権利の終わりが近いという報道）', 'https://www.cio.com/article/4001658/upgrade-or-else-sap-warns-as-end-of-s-4hana-compatibility-pack-licensing-nears.html', '報道の時点の内容。今の期限は SAP Note 2269324 で確かめる'),
  # ---- SAP Business Suite・RISE ----
  'g17_bsuite': ('legal', 'SAP「SAP Business Suite packages and applications」（SAP Business Suite は、クラウド ERP・業務のアプリ・Business Data Cloud・Business AI を BTP の上で合わせたもの）', 'https://www.sap.com/events/sapphire/innovation-guide/erp.html', 'SAP Sapphire 2025 の資料'),
  'n17_bsuite': ('legal', 'SAP News「SAP Business Suite Unites AI, Data and Applications...」（Joule の役割ごとのアシスタント。SAP BDC Connect）', 'https://news.sap.com/2025/10/sap-connect-business-suite-unites-ai-data-applications/', 'SAP のニュース（2025年10月）'),
  'l17_rise': ('learn', 'Describing RISE with SAP（BTP は RISE の契約のサブスクリプションにふくまれる。CPEA クレジットは販売のときに決める。ハイパースケーラーの基盤）', L17 + 'discovering-sap-activate-implementation-tools-and-methodology/describing-rise-with-sap', ''),
  'c17_bpts': ('com', 'SAP の社員のブログ（RISE の Business process transformation starter pack：Signavio をまだ使っていない RISE のお客さまの契約にふくまれる）', 'https://blogs.sap.com/t5/technology-blogs-by-sap/transform-your-business-by-transforming-your-business-processes/ba-p/13526247', ''),
  'l17_tool': ('learn', 'Working with the Integrated Toolchain（SAP Cloud ALM と Tricentis Test Automation for SAP は、クラウドの版の Enterprise Support にふくまれる）', L17 + 'introducing-the-rise-with-sap-methodology-for-sap-partners-and-customers/working-with-the-integrated-toolchain', ''),
  # ---- Public の連携と認証 ----
  'l17_comm': ('learn', 'Setting up an SAP Best Practices Integration in SAP S/4HANA Cloud Public Edition（SAP Best Practices の連携は、通信の取り決めとして用意されている。通信の管理のアプリで設定する）', L17 + 'implementing-sap-s-4hana-cloud-public-edition/setting-up-an-sap-best-practices-integration-in-sap-s-4hana-cloud-public-edition_dead9d77-e318-46b6-b571-ba2e70cc3889', 'Cloud Public Edition の講座'),
  'l17_commpr': ('learn', 'Preparing Printing Scenario Pull Integration in the Cloud Tenant（通信のシナリオ SAP_COM_0466 をもとに通信の取り決めを作る。通信のユーザーは技術用のユーザー）', L17 + 'administrating-sap-s-4hana-cloud-public-edition/preparing-printing-scenario-pull-integration-in-the-cloud-tenant', 'Cloud Public Edition の講座'),
  'd17_comm': ('learn', 'SAP Developers「Integrate SAP BTP, ABAP environment and SAP S/4HANA Cloud, public edition」（通信のユーザー → 通信のシステム → 通信のシナリオ SAP_COM_0008 で通信の取り決め）', 'https://developers.sap.com/tutorials/abap-environment-business-partner-basic-auth.html', 'SAP の開発者向けの手順'),
  'l17_cis': ('learn', 'Introducing SAP Cloud Identity Services（Identity Authentication・Identity Provisioning・Identity Directory・Authorization Management。認証と SSO、ID の作成から削除まで）', L17 + 'exploring-the-fundamentals-of-sap-system-security/introducing-sap-cloud-identity-services', ''),
  'l17_pubiam': ('learn', 'Understanding Access Management（Public Edition は、どれも Identity Authentication を ID プロバイダとして使う）', L17 + 'administrating-sap-s-4hana-cloud-public-edition/understanding-access-management', 'Cloud Public Edition の講座'),
  'l17_ccon': ('learn', 'Exploring Secure Connectivity in SAP BTP（Cloud Connector は、社内のネットワークと BTP のサブアカウントのあいだに TLS のトンネルを張る）', L17 + 'architecting-security-for-sap-business-technology-platform/exploring-secure-connectivity-in-sap-btp', ''),
  'l17_ccon2': ('learn', 'Operating Cloud Connector（無料。社内に置き、サブアカウントごとに使える社内のシステムを決める。つないだだけでは社内のシステムは見えない）', L17 + 'operating-sap-business-ai-platform/operating-cloud-connector_c6a29211-29e3-4bb7-a67c-724780540d70', ''),
  'l17_ccon3': ('learn', 'Configuring Cloud Connector（社内の Java のソフトウェアで、入ってくる方向の通信のためにファイアウォールを開けなくてよい）', L17 + 'integrating-sap-sales-and-service-cloud-version-2-with-sap-s-4hana-private-cloud/configuring-cloud-connector_b20d244f-b62e-4848-9065-7c7ff44db7e4', ''),
  # ---- BTP の開発 ----
  'l17_btprt': ('learn', 'Exploring Runtime Environments and Programming Models（BTP の動かす環境：Cloud Foundry・Kyma・ABAP。プログラミングモデル：CAP と RAP）', L17 + 'becoming-an-sap-btp-solution-architect/presenting-application-frameworks', ''),
  'l17_cap': ('learn', 'Exploring Application Frameworks（CAP は、開発の環境・CDS でのモデル・Node.js と Java の SDK の3つの柱。UI は Fiori Elements）', L17 + 'security-administrator/exploring-application-frameworks', ''),
  's17_abapenv': ('legal', 'SAP「ABAP environments for SAP S/4HANA Cloud and SAP BTP」（S/4HANA Cloud の ABAP 環境、または BTP の ABAP 環境でのサイドバイサイドの拡張）', 'https://www.sap.com/hk/products/technology-platform/abap/environment.html', 'SAP の製品のページ'),
  'l17_aif': ('learn', 'Describing AI Foundation Capabilities（AI Foundation：Generative AI Hub・SAP Document AI・Joule Studio など。Joule Studio は SAP Build の中のローコードの環境）', L17 + 'positioning-sap-business-ai/describing-ai-foundation-capabilities', ''),
  'c17_build': ('com', 'SAPinsider「RISE with SAP now has multiple packaging options」（Premium には BTP の CPEA クレジットと、SAP Build Process Automation・SAP Build Apps がふくまれる）', 'https://sapinsider.org/analyst-insights/rise-with-sap-now-has-multiple-packaging-options/', ''),
  # ---- AI ----
  'l17_gah': ('learn', 'Exploring the Generative AI Hub（AI Foundation の部品：AI Portal・Joule Studio・Generative AI Hub・SAP Document AI。Generative AI Hub は大規模言語モデルとプロンプトの道具）', L17 + 'discovering-sap-s-generative-ai-hub/exploring-the-generative-ai-hub', ''),
  'a17_found': ('learn', 'SAP Architecture Center（Generative AI Hub で、SAP が管理するほかの会社のモデルを、1つずつ契約しないで使える。使った分を SAP AI Core で払う）', 'https://architecture.learning.sap.com/docs/ai-native-north-star-architecture/foundation-layer', 'SAP の参照アーキテクチャ'),
  's17_aif': ('legal', 'SAP「AI Foundation」（SAP Business AI の中心の AI のオペレーティングシステム。SAP-RPT-1 と SAP-ABAP-1 が Generative AI Hub で使える）', 'https://www.sap.com/uk/products/artificial-intelligence/ai-foundation-os.html', 'SAP の製品のページ'),
  'n17_q4': ('legal', 'SAP News「SAP Business AI release highlights Q4 2025」（表のデータの予測の SAP-RPT-1、ABAP のコードを理解する SAP-ABAP-1。SAP LeanIX の AI agent hub）', 'https://news.sap.com/2026/01/sap-business-ai-release-highlights-q4-2025/', 'SAP のニュース'),
  # ---- 変革の道具 ----
  'l17_chain': ('learn', 'Using SAP Integrated Toolchain Across SAP Activate Phases（Signavio で今の業務を見える化し、LeanIX でアーキテクチャを見て、Cloud ALM とつなぐ。WalkMe で画面の上の案内）', L17 + 'discovering-sap-activate-implementation-tools-and-methodology/using-sap-integrated-toolchain-across-sap-activate-phases-for-process-driven-erp-transformation_fd9fe0a1-a92f-48c9-bbdb-98511b384dab', ''),
  'l17_syn': ('learn', 'Unlocking Synergies by Combining SAP Applications with SAP Signavio, SAP LeanIX, and WalkMe（LeanIX は SaaS で IT の全体を見える化。WalkMe は画面の上の案内と、使い方の分析）', L17 + 'positioning-sap-supply-chain-management-solutions/unlocking-synergies-by-combining-sap-spend-management-with-sap-signavio-sap-leanix-and-walkme', ''),
  'g17_btm': ('legal', 'SAP「Business transformation management」（SAP LeanIX の AI Agent Hub で、会社の中の AI のエージェントを管理する）', 'https://www.sap.com/products/business-transformation-management.html', 'SAP の製品のページ'),
  # ---- デジタルインボイス ----
  'g17_peppol': ('gov', 'デジタル庁「JP PINT」（Peppol をもとにした日本のデジタルインボイスの標準仕様。デジタル庁が Japan Peppol Authority として管理）', 'https://digital.go.jp/policies/electronic_invoice', ''),
  'g17_peppolq': ('gov', 'デジタル庁「よくある質問：JP PINTについて（概要）」（3つの仕様と、適格請求書・仕入明細書・区分記載請求書の対応。仕様を使うことも、電子インボイスの提供も義務ではない）', 'https://www.digital.go.jp/policies/electronic_invoice_faq_01', '2023年7月21日時点の内容'),
  'g17_peppolq2': ('gov', 'デジタル庁「よくある質問：Peppolネットワークでのデジタルインボイスのやり取りについて」（Peppol の仕組みには、インボイスのデータを保存する仕組みはない。保存の決まりは消費税法による）', 'https://www.digital.go.jp/policies/posts/electronic_invoice_faq_02', ''),
}
S17.update({
  'l17_bop': ('learn', 'Acquiring a Basic Understanding of Backorder Processing (BOP)（受注を保存したあと、システムは在庫のようすが変わったかを自分では確かめない。確定の見直しに BOP を使う）', L17 + 'performing-the-availability-check/acquiring-a-basic-understanding-of-backorder-processing-bop-_c96b5fca-56b4-4c4d-8e5a-7c626c2bf034', ''),
  'l17_split': ('learn', 'Analyzing Invoice Combination and Invoice Split（システムは、まとめられる取引を1つの請求伝票にまとめようとする。請求の分割）', L17 + 'configuring-billing-in-sap-s-4hana-sales/analyzing-invoice-combination-and-invoice-split_aa034a00-bc08-44ff-a3f4-ffbe90a50687', ''),
  'k17_split': ('kba', 'KBA 3623573（受注と出荷で請求の日付がちがうと、請求が分かれる。請求の実行の前に請求の日付を決める）', 'https://userapps.support.sap.com/sap/support/knowledge/en/3623573', '公開の KBA（Public Edition）'),
  'l17_brole': ('learn', 'Understanding Identity and Access Management (Public Cloud)（Public の権限は、ビジネスロールの考え方にもとづく。ビジネスロールにビジネスカタログが入り、カタログにアプリが入る）', L17 + 'exploring-the-fundamentals-of-sap-system-security/outlining-security-concepts-for-sap-s-4hana-public-cloud-edition_fd5f8c3a-35ee-417c-b668-4c8e07ff460d', ''),
  'l17_brole2': ('learn', 'Creating and Customizing Business Roles（ユーザーに1つ以上のビジネスロールを割り当てる。ロールには、仕事に要るビジネスカタログが入る）', L17 + 'implementing-sap-s-4hana-cloud-public-edition/creating-and-customizing-business-roles', 'Cloud Public Edition の講座'),
  'l17_migc': ('learn', 'Introducing the SAP S/4HANA Migration Cockpit（「Migrate Your Data」のアプリで使う。オンプレミス・Private・Public のどれでも使えるが、使える移行オブジェクトは環境でちがう）', L17 + 'exploring-core-sap-cloud-implementation-tasks/introducing-the-sap-s-4hana-migration-cockpit_cf8a8d2a-9c1c-4053-9727-01159c09b702', ''),
})
S17.update({
  'c17_cp2': ('com', 'SAP の社員のブログ「Compatibility Scope: What happens after expiry of use rights」（使う権利が終わると、サポートも止まる。SAP ERP のお客さまには関係せず、SAP ERP の保守の終わりまで使える。RISE with SAP など Private の契約では、使う権利の期間がオンプレミスとちがう）', 'https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/compatibility-scope-what-happens-after-expiry-of-use-rights/ba-p/13536333', ''),
  'l17_brole3': ('learn', 'Maintaining Business Roles in SAP S/4HANA, Public Cloud（アプリがどのビジネスロールとカタログに入っているかは、SAP Fiori Apps Reference Library で調べられる）', L17 + 'exploring-the-fundamentals-of-sap-system-security/maintaining-business-roles-in-sap-s-4hana-public-cloud_cd2ea2d7-7891-4ab6-998a-cdc1140ba162', ''),
  'l17_cis2': ('learn', 'Exploring Hybrid Landscape Scenarios（IAS と IPS：Identity Authentication と Identity Provisioning は、SAP Cloud Identity Services にまとめられている）', L17 + 'sap-cloud-identity-access-governance-implementation-and-configuration/exploring-hybrid-landscape-scenarios', ''),
  's17_cisproxy': ('legal', 'SAP Community「SAP Cloud Identity Services」（Identity Authentication は、会社の ID プロバイダに認証を任せるプロキシとして動ける）', 'https://www.sap.com/westbalkans/community/topics/cloud-platform-identity-authentication.html', 'SAP のコミュニティのページ'),
  'l17_ccon4': ('learn', 'Understanding Basic Connectivity Concepts（Integration Suite は、Cloud Connector のトンネルを通して、社内の HTTP・IDoc・SOAP・OData・JDBC の相手とつなぐ）', L17 + 'administering-sap-integration-suite/basic-connectivity-concepts', ''),
  's17_build': ('legal', 'SAP「SAP Build」（2つのプログラミングモデル：ABAP Cloud と CAP。Joule を使った開発の手伝い）', 'https://www.sap.com/sea/products/technology-platform/build.html', 'SAP の製品のページ'),
  's17_btmsol': ('legal', 'SAP「Business transformation management solutions」（プロセスの分析とプロセスマイニング。WalkMe の画面の上の案内）', 'https://www.sap.com/products/business-transformation-management/solutions.html', 'SAP の製品のページ'),
  'l17_migpc': ('learn', 'Migrating Data to SAP S/4HANA Cloud Private Edition（ステージングテーブルを使う方法と、SAP ERP から直接移す方法）', L17 + 'implementing-sap-s-4hana-cloud-private-edition/migrating-data-to-sap-s-4hana-cloud-private-edition_a200507c-9d05-4e05-bc27-34b594a90acf', 'Cloud Private Edition の講座'),
  'l17_migpub': ('learn', 'Migrating Data to SAP S/4HANA Cloud Public Edition with Local Templates（テンプレートに入れて取りこみ、ステージングテーブルを準備する）', L17 + 'implementing-sap-s-4hana-cloud-public-edition/migrating-data-to-sap-s-4hana-cloud-public-edition-with-local-templates', 'Cloud Public Edition の講座'),
})
S17.update({
  'g17_cpext': ('legal', 'SAP User Groups の資料「Compatibility Packs Extension」（2026年2月。オンプレミスの最後の移行の期間と、CS・LE-TRA・PP-PI の2030年）', 'https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260204_compatibility_packs_extension.pdf', 'SAP とユーザー会の資料（2026年2月の時点）。今の期限は SAP Note 2269324 で確かめる'),
})
