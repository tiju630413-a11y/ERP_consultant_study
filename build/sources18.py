# 出典の追加（第17段：スキル診断・公式の学び・変化の記録・総点検）
L = 'https://learning.sap.com/'
S18 = {
  # ---- SAP Sapphire 2026・製品の名前 ----
  'n18_sap26': ('legal', 'SAP News「SAP Unveils the Autonomous Enterprise」（2026年5月12日。SAP Business AI Platform は SAP BTP・SAP Business Data Cloud・SAP Business AI を1つの環境にまとめる。中心は SAP Knowledge Graph。SAP Autonomous Suite、50をこえる Joule Assistants と200をこえる専門のエージェント、Joule Work、エージェントを使う ERP の移行の道具）', 'https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/', 'SAP のニュース（2026年5月）'),
  'n18_sap26jp': ('legal', 'SAP News（日本語）「統合されたSAP Business AI Platformを発表」（SAP Sapphire 2026。自律型エンタープライズ（Autonomous Enterprise））', 'https://news.sap.com/japan/?p=28334', 'SAP ジャパンのニュース'),
  's18_baip': ('legal', 'SAP「SAP Business AI Platform for cloud ERP」（SAP Business Technology Platform は、今は SAP Business AI Platform の一部）', 'https://www.sap.com/mena/products/erp/ai-platform.html', 'SAP の製品のページ'),
  'l18_baipcert': ('learn', 'SAP Certified - Solution Architect - SAP Business AI Platform（資格のページ）', L + 'certifications/sap-certified-solution-architect-sap-business-ai-platform', ''),
  'l18_names': ('learn', 'Describing the Technical Layers and Deployment Variants of SAP S/4HANA（呼び方の表：GROW with SAP・SAP Cloud ERP・SAP S/4HANA Cloud Public Edition、RISE with SAP・SAP Cloud ERP Private・SAP S/4HANA Cloud Private Edition）', L + 'courses/exploring-sap-cloud-erp/describing-the-technical-layers-and-deployment-variants-of-sap-s-4hana', ''),
  'l18_names2': ('learn', 'Differentiating GROW and RISE with SAP（SAP S/4HANA は正式な製品の名前のまま。お客さまは、SAP S/4HANA をふくむ SAP Business Suite のパッケージを買う）', L + 'de/courses/exploring-sap-cloud-erp/differentiating-grow-and-rise-with-sap', ''),
  'c18_s4_2025': ('com', 'SAP の社員のブログ「ABAP Platform in SAP S/4HANA Cloud Private Edition and SAP S/4HANA 2025」（2025年10月8日に提供。ABAP Platform 2025 は SAP_BASIS 816）', 'https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/abap-platform-in-sap-s-4hana-cloud-private-edition-and-sap-s-4hana-2025/ba-p/14289979', ''),
  'n18_fps02': ('legal', 'SAP News「SAP Strengthens the Foundation for the Autonomous Enterprise with SAP Cloud ERP Private 2025 FPS02」', 'https://news.sap.com/2026/10/sap-cloud-erp-private-2025-fps02-foundation-autonomous-enterprise/', 'SAP のニュース（2026年10月）'),
  'h18_upg': ('help', 'Upgrade Guide for SAP S/4HANA 2025（文書の履歴：2026年10月7日の版 3.0 が SAP S/4HANA 2025 FPS02 向け）', 'https://help.sap.com/doc/760ce610a2af4174a329d2d8315378e2/2025/en-US/UPGR_OP2025.pdf', 'SAP ヘルプの PDF'),
  's18_2608': ('legal', 'SAP「Innovations for SAP Cloud ERP」（SAP Cloud ERP 2608 の版）', 'https://www.sap.com/mena/products/erp/s4hana/innovations.html', 'SAP の製品のページ'),
  'n18_cpjp': ('legal', 'SAP News（日本語）（オンプレミス向けの互換パックの利用権を、最終的な移行の猶予として2026年5月末まで延ばした）', 'https://news.sap.com/japan/?p=26631', 'SAP ジャパンのニュース'),
  'n18_bdc': ('legal', 'SAP News「Landmark Collaboration Redefines Enterprise Data Management...」（2025年2月。SAP Business Data Cloud を Databricks と発表）', 'https://news.sap.com/sea/2025/02/sap-debuts-business-data-cloud-with-databricks-to-turbocharge-business-ai/', 'SAP のニュース（2025年2月）'),
  # ---- SAP Learning・資格・試用環境 ----
  's18_lh': ('legal', 'SAP「SAP Learning Hub」（有料のサブスクリプション。練習のシステム、年4回の認定試験の受験、資格を保つための評価。無料の SAP Learning のサイトとのちがい）', 'https://www.sap.com/training-certification/learning-hub.html', 'SAP のページ'),
  's18_lhstu': ('legal', 'SAP「SAP Learning Hub」（学生向けの無料の学習の資料：SAP Learning Hub, student edition）', 'https://www.sap.com/slovenia/training-certification/learning-hub.html', 'SAP のページ'),
  'l18_rn1': ('learn', 'SAP Learning のリリースノート 2026年第1四半期（Enterprise Support Academy の内容を learning.sap.com に移した。システムを使う試験の予約）', L + 'release-notes/q1-2026', ''),
  'l18_rn2': ('learn', 'SAP Learning のリリースノート 2026年第2四半期（AI の学習の手伝い、検索の改善、認定試験での Joule）', L + 'release-notes/q2-2026', ''),
  's18_certs': ('legal', 'SAP「SAP Certified People to Work Offering」（資格のコードと名前の一覧。コードは learning.sap.com で確かめる）', 'https://www.sap.com/documents/2026/04/b017ed4c-477f-0010-bca6-c68f7e60039b.html', 'SAP の資料（2026年）'),
  't18_cpi': ('legal', 'SAP Training「C_CPI_2404」（Integration Developer の試験の範囲：SAP Integration Suite・API・SAP Business Accelerator Hub）', 'https://training.sap.com/certification/C_CPI_2404', 'SAP Training のページ'),
  'c18_pubcert': ('com', 'SAP Community の Cloud ERP Learning Group（Public Edition のシステムを使う試験を2602の版に更新。2026年から新しいシステムを使う試験）', 'https://community.sap.com/t5/cloud-erp-learning-group-blog-posts/bg-p/cerplearninggroupblog-board', 'SAP Community'),
  's18_btptrial': ('legal', 'SAP「Start your free trial of SAP Business Technology Platform」（90日の試用。30日に1回はログインが要る）', 'https://www.sap.com/uk/products/technology-platform/trial.html', 'SAP のページ'),
  's18_pubtrial': ('legal', 'SAP「Start your free trial of SAP S/4HANA Cloud Public Edition」（30日の基本の試用。共有のテナントと見本のデータ。設定やマスタの管理などはできない。延長すると新しい試用のアカウントになる）', 'https://www.sap.com/latvia/products/erp/s4hana/trial.html', 'SAP のページ'),
  'd18_trial': ('learn', 'SAP Developers「Get to know your SAP BTP trial account」（試用のアカウントで使える環境：Cloud Foundry・ABAP・Kyma。90日まで）', 'https://developers.sap.com/tutorials/cp-trial-quick-onboarding.html', 'SAP の開発者向けの手順'),
  # 学びの道・講座（Free の表示を確かめたもの）
  'l18_disc': ('learn', 'Discovering SAP（学びの道・Free）', L + 'learning-journeys/discovering-sap', ''),
  'l18_cerp': ('learn', 'Exploring SAP Cloud ERP（講座・Free・4時間以上）', L + 'courses/exploring-sap-cloud-erp', ''),
  'l18_implpub': ('learn', 'Implementing SAP S/4HANA Cloud Public Edition（学びの道。資格の準備）', L + 'learning-journey/implementing-sap-s-4hana-cloud-public-edition', ''),
  'l18_clean': ('learn', 'Practicing Clean Core Extensibility for SAP S/4HANA Cloud（講座・Free）', L + 'learning-journey/practicing-clean-core-extensibility-for-sap-s-4hana-cloud', ''),
  'l18_cleanext': ('learn', 'Developing Clean Extensions for SAP S/4HANA Cloud（学びの道。クリーンコア・キーユーザーの拡張・SAP Business AI Platform の上のサイドバイサイド・ABAP の拡張）', L + 'learning-journeys/developing-abap-extensibility-for-sap-s-4hana', ''),
  'l18_abap': ('learn', 'Acquiring Core ABAP Skills（学びの道・Free。RAP とクリーンコアの考え方）', L + 'learning-journeys/acquiring-core-abap-skills', ''),
  'l18_is': ('learn', 'Developing with SAP Integration Suite（学びの道。資格の準備）', L + 'learning-journey/developing-with-sap-integration-suite', ''),
  'l18_btp': ('learn', 'Exploring SAP Business Technology Platform（講座・Free）', L + 'learning-journey/exploring-sap-business-technology-platform', ''),
  'l18_baippos': ('learn', 'Positioning SAP Business AI Platform（学びの道。3つの柱と Autonomous Enterprise）', L + 'learning-journeys/positioning-sap-business-ai-platform', ''),
  'l18_aidisc': ('learn', 'Discovering SAP Business AI（講座・Free・40分）', L + 'courses/discovering-sap-business-ai', ''),
  'l18_aiexp': ('learn', 'Experiencing SAP Business AI（学びの道・Free）', L + 'learning-journeys/experiencing-sap-business-ai', ''),
  'l18_gah': ('learn', "Discovering SAP's Generative AI Hub（講座）", L + 'courses/discovering-sap-s-generative-ai-hub', ''),
  'l18_bdc': ('learn', 'Introducing SAP Business Data Cloud（講座・Free）', L + 'courses/introducing-sap-business-data-cloud', ''),
  'l18_iampub': ('learn', 'Managing User Identity and Access in SAP S/4HANA Cloud Public Edition（学びの道）', L + 'learning-journeys/managing-user-identity-and-access-in-sap-s-4hana-cloud-public-edition', ''),
  'l18_sec': ('learn', 'Managing User Access and Security of SAP S/4HANA and SAP S/4HANA Cloud, Public Edition（学びの道）', L + 'learning-journeys/managing-user-access-and-security-of-sap-s-4-hana-and-sap-s-4hana-cloud-public-edition', ''),
  'l18_calm': ('learn', 'Transition from SAP Solution Manager to SAP Cloud ALM（講座・Free・2時間以上）', L + 'courses/transition-from-sap-solution-manager-to-sap-cloud-alm', ''),
  'l18_calm2': ('learn', 'Transforming for Success: Solution Transformation with SAP Cloud ALM（学びの道・Free）', L + 'learning-journeys/transforming-for-success-solution-transformation-with-sap-cloud-alm', ''),
  'l18_migc': ('learn', 'Migrating Data to SAP S/4HANA Using the Migration Cockpit（講座。2つの移し方）', L + 'courses/migrating-data-to-sap-s-4hana-using-the-migration-cockpit', ''),
  'l18_conv': ('learn', 'Gain Experience with a System Conversion to SAP S/4HANA（講座・SAP Expert Lectures）', L + 'courses/gain-experience-with-a-system-conversion-to-sap-s-4hana', ''),
  'l18_bsuitepos': ('learn', 'Positioning SAP Business Suite（学びの道・Free。営業・プリセールス向け）', L + 'learning-journeys/positioning-sap-business-suite', ''),
  # ---- 日本の制度 ----
  'g18_ntar8': ('gov', '国税庁「インボイス制度に関するお知らせ 令和8年度税制改正特集」（免税事業者等からの課税仕入れの経過措置：2026年10月1日から70%・2028年10月1日から50%・2030年10月1日から30%。1つの相手から年1億円をこえる分は対象外。3割特例）', 'https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice-review/pdf/0026004-099-01-2.pdf', ''),
  'c18_lease': ('pro', 'EY 新日本「新リース会計基準の概要の解説」（企業会計基準第34号。借手は原則すべてのリースで使用権資産とリース負債を計上する）', 'https://www.ey.com/ja_jp/technical/library/info-sensor/2024/info-sensor-2024-12-01', '監査法人の解説'),
  'c18_lease2': ('pro', 'EY 新日本「新リース会計基準の影響」（2024年9月13日に公表。2027年4月1日以後に始まる年度の期首から原則適用。2025年4月1日以後に始まる年度から早期適用できる）', 'https://www.ey.com/ja_jp/insights/consumer-products/info-sensor-2024-10-05-industries', '監査法人の解説'),
  'c18_lease3': ('pro', 'PwC Japan「新リース会計基準の適用に向けた準備およびスケジュール」（リースの識別・リース期間・業務プロセスとシステムの準備）', 'https://www.pwc.com/jp/ja/knowledge/prmagazine/pwcs-view/202502/54-03.html', '監査法人の解説'),
  'n18_clm': ('legal', 'SAP News（日本語）（新リース会計基準と SAP Contract and Lease Management for SAP S/4HANA。クラウドとオンプレミスのどちらにも対応）', 'https://news.sap.com/japan/?p=16944', 'SAP ジャパンのブログ'),
  's18_clm': ('legal', 'SAP「SAP S/4HANA for contract, lease, and real estate management」（IFRS 16・ASC 842 などのリースの会計に対応）', 'https://www.sap.com/canada/products/financial-management/real-estate-management.html', 'SAP の製品のページ'),
}
S18.update({
  'h18_start': ('help', 'Getting Started With SAP S/4HANA 2025（文書の履歴：2025年10月8日に 2025 向け、2026年2月25日に FPS01 向け）', 'https://help.sap.com/doc/819cdef021e44d7aad27b31c8bb1ebfc/2025/en-US/START_OP2025.pdf', 'SAP ヘルプの PDF'),
})
S18.update({
  'c18_lease4': ('pro', 'KPMG あずさ「ASBJ、企業会計基準第34号『リースに関する会計基準』等を公表」（2024年9月13日の公表。IFRS 第16号などの使用権モデルとの違いが、国際的な比較で議論になるおそれがあった）', 'https://kpmg.com/jp/ja/home/insights/2023/05/jgaap-news-flash-2023-05-12.html', '監査法人の解説'),
})
