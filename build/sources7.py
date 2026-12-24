# 出典の追加（技術のしくみ・4つの領域）確認日 2026-12-25
LC = 'https://learning.sap.com/courses/'
LJ = 'https://learning.sap.com/learning-journeys/'
K7 = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
S7 = {
  'x7_flpjp': ('learn', 'SAP Fiori ラウンチパッドの説明（日本語版）', LC + 'exploring-organizational-flexibility-in-sap-s-4hana-defense-security-ja/sap-fiori-%E3%83%A9%E3%82%A6%E3%83%B3%E3%83%81%E3%83%91%E3%83%83%E3%83%89%E3%81%AE%E8%AA%AC%E6%98%8E', '日本語版（SAP S/4HANA Defense & Security の講座）'),
  # SAP HANA・ABAP Platform
  'x7_hana': ('learn', 'Illustrating the Need for In-Memory Technology（行ストアと列ストア・デルタストア）', LC + 'sap-hana-installation-and-administration/illustrating-the-need-for-in-memory-technology', ''),
  'x7_hana2': ('learn', 'In-Memory Computing（列ストアは必要な列だけを読む・行ストアは起動時にメモリへ）', LJ + 'installing-and-administering-sap-hana/illustrating-the-need-for-in-memory-technology', ''),
  'x7_abp': ('com', 'SAP Community「ABAP Platform in SAP S/4HANA Cloud Private Edition and SAP S/4HANA 2025」（SAP HANA だけに対応・SAP_BASIS 816）', 'https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/abap-platform-in-sap-s-4hana-cloud-private-edition-and-sap-s-4hana-2025/ba-p/14289979', 'SAP の社員の記事'),
  'x7_abp2': ('learn', 'Defining the Application Layer（ABAP Platform は NetWeaver AS ABAP の新しい版）', LC + 'introducing-sap-abap-platform-fundamentals/defining-the-application-layer', ''),
  'x7_abp3': ('kba', 'KBA 3373927（ABAP Platform は SAP S/4HANA の土台で、その一部として提供）', K7 + '3373927', ''),
  'x7_basis': ('help', 'Software Components（SAP_BASIS：以前の名前は SAP Basis）', 'https://help.sap.com/saphelp_470/helpdata/en/ef/f43220b19b11d596c100a0c94260a5/content.htm', 'SAP R/3 4.70 の古い版'),
  # 3層構造
  'x7_3tier': ('learn', 'Discussing the SAP Three-Tier Client Server Architecture（データベース・アプリケーション・プレゼンテーション）', LC + 'introducing-sap-abap-platform-fundamentals/discussing-the-sap-three-tier-client-server-architecture', ''),
  'x7_wp': ('learn', 'Explaining the Basic Architecture of AS ABAP and AS Java（ワークプロセスの種類）', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/explaining-the-basic-architecture-of-as-abap-and-as-java', ''),
  'x7_wp2': ('learn', 'Describing AS ABAP（ディスパッチャが要求を順にワークプロセスへ）', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/describing-as-abap', ''),
  # ABAP Dictionary
  'x7_ddic': ('help', 'ABAP Keyword Documentation「Database Tables」（ABAP SQL は ABAP Dictionary のテーブルだけ・いちばん多いのは透過テーブル）', 'https://help.sap.com/doc/abapdocu_751_index_htm/7.51/en-US/abenddic_database_tables.htm', 'ABAP 7.51 の版'),
  'x7_ddic2': ('learn', 'Exploring ABAP Dictionary（定義はデータベースに依存しない・データベースビューは古く CDS を使う）', LC + 'building-data-models-with-the-abap-dictionary-and-abap-core-data-services/exploring-abap-dictionary_af8fdedf-0a10-43ab-aa1b-20abbece9d8b', ''),
  'x7_pool': ('kba', 'KBA 2634739（S/4HANA への移行の前に、プール・クラスタのテーブルを一覧にする）', K7 + '2634739', ''),
  'x7_pool2': ('kba', 'KBA 1960840（SAP HANA への移行で、テーブルをデクラスタ・デプールする）', K7 + '1960840', ''),
  'x7_dtel': ('learn', 'Defining Domains and Data Elements（ドメインは技術の性質、データ要素は意味）', LC + 'building-data-models-with-the-abap-dictionary-and-abap-core-data-services/defining-domains-and-data-elements_b65b511a-4ad1-4437-80f5-5ad689cab833', ''),
  # CDS・VDM
  'x7_cds': ('learn', 'Exploring ABAP Core Data Services（処理をデータベースへ・CDS ビューエンティティと古い DDIC ベースのビュー）', LC + 'building-data-models-with-the-abap-dictionary-and-abap-core-data-services/exploring-abap-core-data-services_f6b58d1f-ca51-461b-8355-aef95aa3864e', ''),
  'x7_cds2': ('learn', 'Mapping CDS Views as Data Source（7.55 から CDS ビューエンティティをすすめる）', LC + 'building-odata-services-with-sap-gateway/mapping-cds-views-as-data-source', ''),
  'x7_vdm': ('learn', 'Introducing Reporting with Core Data Service (CDS) Views（VDM：インターフェースビューと消費ビュー）', LC + 'outlining-cost-management-and-profitability-analysis/introducing-reporting-with-core-data-service-cds-views_f15144b5-4689-4aa1-ba41-1b5aa69f41e4', ''),
  'x7_vdm2': ('learn', 'Getting an Overview of the Virtual Data Model（基本ビューはテーブルを直接読む・複合ビューは読まない）', LJ + 'evaluating-overhead-cost-accounting-in-sap-s-4hana/getting-an-overview-of-the-virtual-data-model_fbd48178-c584-4b3d-a8c9-13143c1c75dc', ''),
  'x7_vb': ('learn', 'Discussing the View Browser and Query Browser（C_ と I_ の名前・ビューのつながりの例）', LJ + 'evaluating-overhead-cost-accounting-in-sap-s-4hana/discussing-the-view-browser-and-query-browser_ecbeb881-1cb7-43bd-9aee-222602b1c175', ''),
  # 互換性ビュー
  'x7_compat': ('help', 'Compatibility Views and SAP LT Replication Server（互換性ビューは CDS ビューの一種・データは新しいテーブルに書く）', 'https://help.sap.com/http.svc/rc/9d634180094347038e7b8c96661dc36b/3.0.07/en-US/Compatibility_Views_and_SAP_LT_Replication_Server.pdf', ''),
  'x7_mseg': ('kba', 'KBA 3757564（MSEG と MKPF は使われなくなり、MATDOC に置きかえられた）', K7 + '3757564', ''),
  # SAP Gateway・Fiori・RAP
  'x7_fes': ('learn', 'Understanding SAP Fiori Launchpad Deployment Options（組込みのフロントエンドサーバをすすめる・OData は SAP Gateway が取り次ぐ）', LC + 'exploring-the-authorization-concept-for-sap-fiori-on-sap-s-4hana/understanding-sap-fiori-launchpad-deployment-options', ''),
  'x7_fes2': ('learn', 'Describing SAP S/4HANA（ラウンチパッド・Web Dispatcher・フロントエンドサーバの構成）', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/describing-sap-s-4hana-2', ''),
  'x7_gw': ('learn', 'Describing ABAP Platform（SAP Gateway の主なトランザクション）', LJ + 'learn-the-basics-of-sap-fiori/describing-abap-platform_ac4d4abd-4761-4080-b707-e23a54b709c5', ''),
  'x7_odatacds': ('learn', 'Explaining SAP Gateway Services Based on CDS Views（データモデル・サービス・UI の3段階、RAP は 7.54 から）', LC + 'building-odata-services-with-sap-gateway/explaining-sap-gateway-services-based-on-cds-views', ''),
  'x7_rap': ('learn', 'Exploring the Concept and Architecture of RAP（これからの ABAP の開発の進め方）', LC + 'building-transactional-apps-with-the-abap-restful-application-programming-model/exploring-the-concept-and-architecture-of-rap', ''),
  'x7_rap2': ('learn', 'Understanding ABAP（RAP の部品：CDS・振る舞い定義・実装・サービス定義）', LC + 'learn-the-basics-of-abap-programming-on-sap-btp/understanding-abap', 'SAP BTP の講座'),
  'x7_adt': ('com', 'SAP Community「ABAP RESTful Application Programming Model」（ADT で開発・サービス定義とサービスバインディング）', 'https://community.sap.com/topics/abap/rap', ''),
  # つなぐ技術
  'x7_rfc': ('learn', 'Describing Remote Function Calls and BAPIs（SAP 独自の上位のインターフェースは RFC を使う）', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/describing-remote-function-calls-and-bapis', ''),
  'x7_rfc2': ('learn', 'Describing Cross-System Business Processes and the SAP Remote Function Call (RFC)（RFC・BAPI・ALE・OData）', LC + 'introducing-sap-abap-platform-fundamentals/describing-cross-system-business-processes-and-the-sap-remote-function-call-rfc', ''),
  'x7_idoc': ('learn', 'Explaining the Integration Technology Based on BAPIs and IDocs, Basics（ALE・RFC/BAPI・IDoc）', LC + 'developing-integration-scenarios-using-idoc-rfc-adapter-of-sap-process-orchestration/explaining-the-integration-technology-based-on-bapis-and-idocs-basics_db458c59-a70f-480d-b139-65065be1b9e9', ''),
  'x7_sm59': ('help', 'RFC Destinations（トランザクション SM59）', 'https://help.sap.com/doc/saphelp_snc700_ehp01/7.0.1/en-US/22/042638488911d189490000e829fbbd/content.htm', '古い版のヘルプ'),
  'x7_bah': ('learn', 'Setting up Customer-Driven Integrations（SAP Business Accelerator Hub：以前の名前は SAP API Business Hub）', LC + 'implementing-sap-s-4hana-cloud-public-edition/setting-up-customer-driven-integrations', 'Cloud Public Edition の講座'),
  # 役割と運用
  'x7_cons': ('learn', 'SAP Learning「Consultant」（役割の説明）', 'https://learning.sap.com/browse/roles/consultant', ''),
  'x7_dev': ('learn', 'SAP Learning「Developer」（役割の説明）', 'https://learning.sap.com/browse/roles/developer', ''),
  'x7_admin': ('learn', 'SAP Learning「Administrator」（役割の説明）', 'https://learning.sap.com/browse/roles/administrator', ''),
  'x7_arch': ('learn', 'SAP Learning「Architect」（役割の説明）', 'https://learning.sap.com/browse/roles/architect', ''),
  'x7_adm100': ('com', 'SAP Training「ADM100」（システムの設定・データベースの管理・ユーザー・RFC・SAP Note とサポートパッケージ）', 'https://training.sap.com/course/ADM100', 'SAP のトレーニングの案内'),
  'x7_stms': ('learn', 'Importing Transport Requests（STMS の取込の一覧・移送のディレクトリ）', LC + 'technical-implementation-and-operation-ii-of-sap-s-4hana-and-sap-business-suite/imports-using-tms-1', ''),
  'x7_trace': ('learn', 'Tracing and Logging in the SAP System（SM21・ST22・ST01・ST05）', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/tracing-and-logging-in-the-sap-system', ''),
  'x7_sm50': ('help', 'Process Overview（トランザクション SM50）', 'https://help.sap.com/saphelp_snc700_ehp04/helpdata/en/22/d85d37ab534b86a5098ded38c06c0f/content.htm', '古い版のヘルプ'),
  'x7_su01': ('learn', 'Creating, Copying, and Maintaining User Master Records（SU01）', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/creating-copying-and-maintaining-user-master-records', ''),
  'x7_pfcg': ('help', 'User Maintenance (SU01) and Role Maintenance (PFCG)', 'https://help.sap.com/doc/saphelp_em900/9.0/en-US/e9/8b24b42425455b9dbe9e7573bdbc7c/content.htm', '古い版のヘルプ（SAP EM 9.0）'),
  'x7_spro': ('learn', 'Customizing and Customizing Projects（IMG と SPRO）', LC + 'technical-implementation-and-operation-ii-of-sap-s-4hana-and-sap-business-suite/customizing-and-customizing-projects', ''),
  'x7_se80': ('help', 'Converting Pooled Tables into Transparent Tables（Repository Browser：SE80）', 'https://help.sap.com/saphelp_em900/helpdata/en/cf/21eb13446011d189700000e8322d00/content.htm', '古い版のヘルプ（SAP EM 9.0）'),
  # 追加の確認（ワークプロセス・ABAP Dictionary・インフラ・講座）
  'x7_wptype': ('help', 'Work Process（ダイアログ・更新・バックグラウンド・エンキュー・スプール）', 'https://help.sap.com/saphelp_470/helpdata/en/05/0e41e6ba5911d188b20000e83539c3/content.htm', 'SAP R/3 4.70 の古い版'),
  'x7_se11': ('help', 'Creating a Database Table（ABAP Dictionary：SE11 で定義を作る）', 'https://help.sap.com/saphelp_nwmobile71/helpdata/EN/6c/f2934259a5c66ae10000000a155106/content.htm', '古い版のヘルプ'),
  'x7_tbl': ('learn', 'Investigating a Table Definition（新しい ABAP は SAP HANA だけ・ADT のテーブルの定義とデータのプレビュー）', LC + 'basic-abap-programming/investigating-a-table-definition_f5b25669-42e0-437a-9cbc-90a655e746d8', ''),
  'x7_hwdir': ('learn', 'Identifying Supported SAP HANA Hardware（SAP HANA ハードウェアディレクトリ）', LC + 'sap-hana-installation-and-administration/identifying-supported-sap-hana-hardware', ''),
  'x7_hwdir2': ('com', 'Certified and Supported SAP HANA Hardware（SAP HANA ハードウェアディレクトリ）', 'https://www.sap.com/dmc/exp/2014-09-02-hana-hardware/enEN/', 'SAP のウェブサイト'),
  'x7_sizing': ('com', 'SAP「Sizing Guidelines」（Quick Sizer は無料のウェブの道具）', 'https://www.sap.com/about/benchmark/sizing.sizing-guideelines.html', 'SAP のウェブサイト'),
  'x7_sizing2': ('com', 'SAP「Sizing Decision Tree」（最後の構成はハードウェアの会社が決める）', 'https://www.sap.com/about/benchmark/sizing/decision-tree.html', 'SAP のウェブサイト'),
  'x7_pam': ('learn', 'Explaining the SAP Product Availability（SAP Product Availability Matrix）', LC + 'introducing-sap-abap-platform-fundamentals/explaining-the-sap-product-availability', ''),
  'x7_pam2': ('kba', 'KBA 3429213（PAM で、対応する OS とデータベースの版を確かめる：SAP Solution Manager 7.2 の例）', K7 + '3429213', ''),
  'x7_pool3': ('help', 'Converting Pooled Tables to Transparent Tables（透過テーブルにすると SAP の外からも読める）', 'https://help.sap.com/saphelp_erp60_sp/helpdata/en/cf/21eb13446011d189700000e8322d00/content.htm', 'SAP ERP 6.0 の古い版'),
  'x7_c_dev': ('learn', '講座「Building Data Models with the ABAP Dictionary and ABAP Core Data Services」', LC + 'building-data-models-with-the-abap-dictionary-and-abap-core-data-services', ''),
  'x7_c_abap': ('learn', '講座「Learning Basic ABAP Programming」', LC + 'basic-abap-programming', ''),
  'x7_c_basis': ('learn', '講座「Technical Implementation and Operation I of SAP S/4HANA and SAP Business Suite」', LC + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite', ''),
  'x7_c_abp': ('learn', '講座「Introducing SAP ABAP Platform Fundamentals」', LC + 'introducing-sap-abap-platform-fundamentals', ''),
  'x7_c_hana': ('learn', '講座「Installing and Administering SAP HANA」', LC + 'sap-hana-installation-and-administration', ''),
}
