# 第20段：会社の例（業態ごとの業務の流れ）と、足したカードの出典（2026年12月26日に確かめた）
K = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
L = 'https://learning.sap.com/courses/'
S21 = {
  # バリアント構成
  'l21_vcval': ('learn', 'Explaining the Business Value of Variant Configuration in SAP S/4HANA（すべてのバリアントを、ルールで動く1つの構成可能品目で表す。産業機械・ハイテク・自動車で特に役立つ）', L + 'applying-business-processes-in-sap-ipd-and-plm/explaining-the-business-value-of-variant-configuration-in-sap-s-4hana_d13a169e-4e01-4460-bfab-0488fe9a53b6', ''),
  'l21_vcint': ('learn', 'Introducing Variant Configuration（バリアントクラスが特性をまとめる。構成可能品目をクラスに割り当てる。特性は依存関係で影響しあう）', L + 'implementing-variant-configuration-in-sap-s4hana/introducing-variant-configuration_acfcdc19-3870-400d-8478-11e9ea705620', ''),
  'l21_vcprof': ('learn', 'Defining a Configuration Profile（処理のモード AVC と LO-VC。受注に構成可能品目を入れると構成の画面。受注 BOM）', L + 'implementing-variant-configuration-in-sap-s4hana/defining-a-configuration-profile', ''),
  'l21_vcpub': ('learn', 'Introducing Variant Configuration（Public の PLM の講座：1つの構成可能品目で多くのバリアント。機能の多くは Public でも使える）', L + 'implementing-product-lifecycle-management-in-sap-s-4hana-cloud-public-edition-br/product-variant-configuration_f4e0e4f4-603e-42e6-bdb8-57914f589623', '演習は Private の環境'),
  # 計画戦略
  'l21_s50jp': ('learn', 'Outlining Make-to-Order Production（日本語の講座のページ：最終組立に付加価値の大きい部分があるときは戦略 50。受注があるまで最終組立を始めない）', L + 'exploring-production-planning-in-sap-s-4hana-jp/outlining-make-to-order-production', ''),
  'l21_s50pub': ('learn', 'Explaining Make-to-Order (MTO) Production（Public：戦略 50 で、部品を先に生産・調達できる。受注が最終組立のきっかけ）', L + 'implementing-sap-s-4hana-cloud-public-edition-manufacturing/explaining-make-to-order-mto-production', 'Cloud Public Edition の講座'),
  # プロセス製造・連産品
  'h21_mrec': ('help', 'Master Recipes (PP-PI-MD)（特定の指図によらない、会社ごとのプロセスを表す）', 'https://help.sap.com/doc/bd8bbf53f106b44ce10000000a174cb4/2.6/en-US/5107bd53d34ab64ce10000000a174cb4.html', ''),
  'h21_pord': ('help', 'Process Orders (PP-PI-POR)（プロセス指図は、プロセス製造の細かい計画と実行の中心。PP の製造指図と同じ役目）', 'https://help.sap.com/saphelp_46C/helpdata/EN/89/a42c7a461e11d182b50000e829fbfe/content.htm', '古い版の記載（考え方は同じ）'),
  'l21_procord': ('learn', 'Using Process Orders（プロセス指図は、指図タイプのパラメータにしたがってマスタレシピと材料リストを使う。連産品の原価は配分構造で分ける）', L + 'cost-object-controlling-in-sap-s-4hana/using-process-orders', ''),
  'l21_procpub': ('learn', 'Basics of Process Execution（Public：プロセス製造のマスタ。製造バージョンが式（BOM）とレシピを結ぶ）', L + 'implementing-sap-s-4hana-cloud-public-edition-manufacturing-execution/basics-of-process-execution_cecf28f2-f629-4afa-a51d-eb3e7872a5af', 'Cloud Public Edition の講座'),
  'l21_coprod': ('learn', 'Describing the Joint Production scenario（主の連産品にだけプロセス指図・マスタレシピ・配分構造を作る。材料リストでは出てくる製品をマイナスの符号で並べる）', L + 'detailing-production-accounting-by-order/describing-the-joint-production-scenario-1', ''),
  'l21_coprod2': ('learn', 'Performing Preliminary Costing for Process Orders（ヘッダの原価を、配分構造の等価係数で連産品に分ける。配分構造から決済ルールを作る）', L + 'cost-object-controlling-in-sap-s-4hana/performing-preliminary-costing-for-process-orders', ''),
  # 繰返生産
  'l21_rem': ('learn', 'Outlining Repetitive Manufacturing（計画手配は製造バージョンを参照。製造バージョンを繰返生産に有効にし、作業区を生産ラインとして割り当てる）', L + 'configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/outlining-repetitive-manufacturing', 'Cloud Public Edition の講座'),
  'l21_pcc': ('learn', 'Getting into Product Cost Collectors...（繰返生産では製品原価コレクタ（指図カテゴリ 05）をいつも使う。バックフラッシュで実際の原価が集まり、入庫で貸方）', L + 'detailing-production-accounting-by-period/getting-into-product-cost-collectors-target-costs-work-in-process-and-variances-from-a-functional-perspective', ''),
  'l21_pcc2': ('learn', 'Using a Product Cost Collector（繰返生産の原価の対象はいつも製品原価コレクタ。かんばんの生産でも同じ）', L + 'cost-object-controlling-in-sap-s-4hana/using-a-product-cost-collector', ''),
  # かんばん・JIT
  'l21_kbn': ('learn', 'Explaining SAP Kanban（自動車の講座：補充は自分で回る。制御サイクルに、需要の元（生産供給エリア）・補充戦略・供給元・容器の数・容器の数量など）', L + 'describing-sap-for-automotive-supply-chain-and-manufacturing/explaining-sap-kanban_fe713ad8-0adf-4c39-988a-95260ecb3c3d', ''),
  'l21_kbn2': ('learn', 'Outlining Kanban（補充は、社内の生産・外部からの調達・在庫転送のどれか。制御サイクルの戦略で決まる）', L + 'configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/outlining-kanban_aa2ec2a7-2dd7-435a-b433-b65e852b76af', 'Cloud Public Edition の講座'),
  'l21_kbnpub': ('learn', 'The Control Cycle as a Digital Configuration Engine（外部調達では、購買発注か分納契約の納入指示を作る）', L + 'implementing-sap-s-4hana-cloud-public-edition-manufacturing-execution/the-control-cycle-as-a-digital-configuration-engine_ec7cd6d5-2c9a-4f95-8d42-cd1db769d8ca', 'Cloud Public Edition の講座'),
  'l21_kbnewm': ('learn', 'Using Kanban as Production Process（かんばんを「空」にすると補充が始まり、届くと「満」に戻す）', L + 'production-integration-with-sap-s-4hana-ewm/using-kanban-as-production-process', ''),
  'l21_jit': ('learn', 'Operating Supply to Production Processes（次世代の JIT：生産供給エリア・制御サイクル・コミュニケーショングループ）', L + 'describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-production-processes-in-sap-solutions-just-in-time-just-in-sequence_fb01d8b8-9b89-4e02-8e1c-cadfe2c447d2', ''),
  # 賞味期限
  'h21_sled': ('help', 'Checking and Calculating the Shelf Life Expiration Date（SLED は主に医薬品と食品の言葉。最短の残りの期間に足りなければ警告かエラー）', 'https://help.sap.com/saphelp_erp2005/helpdata/en/a7/e58464dd9511d185170000e82013e8/content.htm', 'SAP ERP の記載'),
  'h21_sledbd': ('help', 'Shelf Life Expiration Date（入庫で期限か製造日を入れる。期限の一覧。出庫・出荷のバッチ決定で期限によってえらべる）', 'https://help.sap.com/saphelp_erp60_sp/helpdata/en/c7/63bd534f22b44ce10000000a174cb4/content.htm', 'SAP ERP の記載'),
  'l21_sled': ('learn', 'Setting Up Date Checks to Goods Receipt for Purchase Order（賞味期限のチェックと最短の残りの期間。バッチ管理の品目は、出庫のバッチ決定に期限を使える）', L + 'inventory-management-and-physical-inventory-in-sap-s-4hana/setting-up-date-checks-to-goods-receipt-for-purchase-order', ''),
  'k21_rslpct': ('kba', 'KBA 3779218（出荷のバッチ決定で、残りの期間の割合 LOBM_RLZ_PROZ を使う）', K + '3779218', 'KBA の公開のプレビュー'),
  # 設計変更
  'l21_ecm': ('learn', 'Introducing Engineering Change Management（変更を記録に残す。製造物責任などで求められる。変更前は有効終了日まで、変更後は有効開始日から）', L + 'implementing-engineering-change-management-in-sap-s-4hana/introducing-engineering-change-management_bb3d6974-28bd-4e32-8375-3d6d1ef26a64', ''),
  'l21_ecmobj': ('learn', 'Performing object changes（有効開始日は変更マスタから。有効終了日は保存されず、次の変更の有効開始日になる）', L + 'implementing-engineering-change-management-in-sap-s-4hana/performing-object-changes_c9de3ddb-7f5e-44d6-83b1-7f4f2b437fae', ''),
  'l21_ecmeff': ('learn', 'Working with a Parameter Effectivity（日付のかわりに、シリアル番号の範囲などのパラメータで有効にする）', L + 'implementing-engineering-change-management-in-sap-s-4hana-cloud-private-edition/working-with-a-parameter-effectivity', ''),
  # 自動車：販売の分納契約・自己請求
  'l21_ssa': ('learn', 'Listing Key Features of Sales Scheduling Agreements in SAP（予測の納入日程 FRC は長い期間の予測、JIT の納入日程は近い日の細かい指示）', L + 'describing-sap-for-automotive-supply-chain-and-manufacturing/listing-key-features-of-sales-scheduling-agreements-in-sap', ''),
  'l21_jitcust': ('learn', 'Operating Supply to Customer Processes（お客さまの JIT の呼出し。納入日程のタイプごとに MRP の対象を決める。自己請求の伝票の処理）', L + 'describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2', ''),
  'l21_sbc': ('learn', 'Describing Features of SAP Self-Billing Cockpit（自己請求は自動車業界で多い。買い手の自己請求書を受けてから請求伝票を作る型と、自動で転記する型）', L + 'describing-sap-for-automotive-supply-chain-and-manufacturing/describing-features-of-sap-self-billing-cockpit', ''),
  # 遡及請求
  'h21_vfrb': ('help', 'Retroactive Billing（価格の変更の影響を受けた請求伝票の一覧を出し、遡及の伝票・クレジットメモ・デビットメモを作る）', 'https://help.sap.com/saphelp_erp60_sp/helpdata/en/41/23bd534f22b44ce10000000a174cb4/content.htm', 'SAP ERP の記載'),
  'h21_vfrb2': ('help', 'Retroactive Billing List（取消された請求伝票と取消の伝票は一覧に出ない）', 'https://help.sap.com/saphelp_erp60_sp/helpdata/en/4a/23bd534f22b44ce10000000a174cb4/content.htm', 'SAP ERP の記載'),
  'b21_vfrb': ('com', 'SAP PRESS のブログ「Retro-Billing with SAP S/4HANA Sales」（先に条件レコードを直す。新しい価格の有効開始日が過去なら、もう出した請求が VFRB の対象）', 'https://blog.sap-press.com/retro-billing-with-sap-s4hana-sales', '出版社の解説'),
  'k21_vfrb': ('kba', 'KBA 3767164（遡及請求で作ったクレジットメモには、もう一度 VFRB をかけられない。SAP S/4HANA・Private が対象）', K + '3767164', 'KBA の公開のプレビュー'),
  # 有償支給（SAP の機能）
  'h21_scc': ('help', 'Subcontracting Process（有償支給の外注：支給する構成品を外注先に請求し、外注先は使った構成品の分を請求し、両方を相殺する。円の例）', 'https://help.sap.com/doc/f20cc5536a51204be10000000a174cb4/3.6/de-DE/4f0cc5536a51204be10000000a174cb4.html', 'SAP ヘルプ'),
  'c21_scc': ('com', 'SAP Community の質問「Subcontracting with Chargeable Components」（ビジネス機能 /SAPNEA/J_SCC_BF を有効にし、OMESCJ で有償の購買情報を有効にする）', 'https://community.sap.com/t5/enterprise-resource-planning-q-a/subcontracting-with-chargeable-components-info-category-chargeable-missing/qaq-p/14016049', 'コミュニティの質問と回答'),
  # 受注・プロジェクトの原価
  'l21_somto': ('learn', 'Using Make-to-Order Production (MTO) for Sales Orders（受注の明細で原価を見積る。単位原価見積や製品原価見積。受注 BOM の見積）', L + 'cost-object-controlling-in-sap-s-4hana/using-make-to-order-production-mto-for-sales-orders', ''),
  'l21_moctrl': ('learn', 'Controlling Scenarios in Make-to-Order（受注ごとの原価管理をするか、受注在庫を評価するか）', L + 'cost-object-controlling-in-sap-s-4hana/controlling-scenarios-in-make-to-order', ''),
  'l21_pspr': ('learn', 'Performing Sales Pricing and Creating a Sales Order（販売の引合の明細を WBS 要素（請求の要素か勘定設定の要素）に割り当てると、プロジェクトと販売の価格をつなげられる）', L + 'project-financials-control-in-sap-s-4hana/performing-sales-pricing-and-creating-a-sales-order', ''),
  'l21_psmat': ('learn', 'Processing Material Requirements（プロジェクト在庫：WBS 要素が在庫を持ち、調達の費用は WBS 要素に）', L + 'project-financials-control-in-sap-s-4hana/processing-material-requirements', ''),
  'b21_eto': ('com', 'SAP の社員のブログ「What’s New in Finance for Engineer Products and Systems」（Public 2302 から個別受注設計の流れ。プロジェクトが収益を持ち、在庫はプロジェクト在庫）', 'https://blogs.sap.com/2023/02/17/whats-new-in-finance-for-engineer-products-and-systems-based-on-engineer-to-order/', ''),
  'k21_projq': ('kba', 'KBA 3651125（Public で、プロジェクト在庫 Q からの出荷はスコープアイテム 6GD の範囲）', K + '3651125', 'KBA（公開）'),
  # 日本の法令・商習慣
  'g21_pcrec': ('gov', '経済産業省「パソコンのリサイクル（資源有効利用促進法）」（使用済みのパソコンは、メーカーによる回収とリサイクルが義務。家庭系と事業系）', 'https://www.meti.go.jp/policy/it_policy/kaden/index02.html', ''),
  'g21_pcrec2': ('gov', '経済産業省の資料「資源有効利用促進法に基づくパソコンリサイクル制度の概要」（対象は製造事業者と輸入販売事業者。PC リサイクルマーク）', 'https://www.meti.go.jp/shingikai/sankoshin/sangyo_gijutsu/haikibutsu_recycle/denki_wg/pdf/029_s04_00.pdf', ''),
  'g21_kahyo': ('gov', '消費者庁「家庭用品品質表示法」（家庭用品の品質の表示を適正にし、一般消費者の利益を守る）', 'https://www.caa.go.jp/policies/policy/representation/household_goods/law/law_01.html', ''),
  'g21_kahyo2': ('gov', '消費者庁 雑貨工業品品質表示規程「机・テーブル」（表面加工などの表示。表示者の名前と連絡先。机ごとに見やすく）', 'https://www.caa.go.jp/policies/policy/representation/household_goods/law/law_07/item_022.html', ''),
  'g21_kahyo3': ('gov', '消費者庁 雑貨工業品品質表示規程「椅子・腰掛け」（構造部材・張り材などの表示）', 'https://www.caa.go.jp/policies/policy/representation/household_goods/law/law_07/item_023.html', ''),
  'g21_haccp': ('gov', '厚生労働省「食品衛生法が改正されました」（HACCP に沿った衛生管理を、原則としてすべての食品等事業者に求める。衛生管理計画と実施の記録。2021年6月1日に完全施行）', 'https://www.mhlw.go.jp/content/11131500/000778212.pdf', ''),
  'g21_recall': ('gov', '厚生労働省「自主回収報告制度（リコール）に関する情報」（2021年6月1日から、食品等の自主回収をしたときの届出が義務）', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/shokuhin/kigu/index_00011.html', ''),
  'g21_kigen': ('gov', '大阪府「加工食品の表示：消費期限又は賞味期限」（品質が急に悪くなる食品は消費期限、それ以外は賞味期限）', 'https://www.pref.osaka.lg.jp/shokuhin/prcessed_food/expiration_date.html', '自治体の解説'),
  'g21_hyoji': ('gov', '消費者庁「食品表示制度について」（2026年10月。食品表示法は2015年4月施行。表示すべき事項に、名称・アレルゲン・保存の方法・消費期限・原材料など）', 'https://www.caa.go.jp/policies/policy/food_labeling/meeting_materials/assets/food_labeling_cms203_261130_03.pdf', ''),
  'g21_third': ('gov', '農林水産省「商慣習見直しに取り組む食品製造・小売事業者の公表」（賞味期間の3分の1以内で小売店舗に納品する慣例「3分の1ルール」。納品期限を緩和した小売は2024年10月末で339事業者）', 'https://www.maff.go.jp/j/shokusan/recycle/syoku_loss/syokansyu/torikumi2024.html', ''),
  'g21_kata': ('gov', '公正取引委員会・中小企業庁「型の無償保管について監視を強化しています」（2025年11月。金型・木型・治具・検具など。無償で保管させることは、不当な経済上の利益の提供要請にあたるおそれ）', 'https://www.jftc.go.jp/houdou/pressrelease/2025/nov/251113_katanomusyohokan.m.pdf', ''),
  'g21_kata2': ('gov', '中小企業庁「新しい型取引のルールの概要」（量産の終わりを遅れずに連絡し、型の廃棄・保管の条件を書面などで明らかにする）', 'https://www.chusho.meti.go.jp/keiei/torihiki/download/katatorihiki_gaiyou.pdf', ''),
  'g21_kensetsu': ('gov', '国土交通省「建設業の許可とは」（建築一式工事以外は、1件の請負代金が500万円未満の工事なら許可がいらない。金額は消費税をふくむ）', 'https://www.mlit.go.jp/totikensangyo/const/1_6_bt_000080.html', ''),
  'g21_kikai': ('gov', '宮城県「建設業許可の種類」（機械器具設置工事業：機械器具の組立てなどで工作物を作り、または工作物に機械器具を取り付ける工事。プラント設備・運搬機器の設置など）', 'https://www.pref.miyagi.jp/documents/11957/1-1-1kyokatoshurui.pdf', '自治体の解説'),
}
