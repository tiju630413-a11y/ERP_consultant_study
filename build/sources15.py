# 出典の追加（第14段：職種にまたがる課題・ヒアリングの拡充・非機能要件）
L15 = 'https://learning.sap.com/courses/'
TIO1 = L15 + 'technical-implementation-and-operation-i-of-sap-s-4hana-and-sap-business-suite/'
TIO2 = L15 + 'technical-implementation-and-operation-ii-of-sap-s-4hana-and-sap-business-suite/'
S15 = {
  # ---- 移送と環境 ----
  'l15_scc4': ('learn', 'Describing System Change Options and Client Change Options（SE06 と SCC4：本番のクライアントは「変更できない」。為替レートなどは「現在の設定」として本番で変えられる）', TIO2 + 'describing-system-change-options-and-client-change-options-1', ''),
  'h15_nrtr': ('help', 'Transport Number Range Intervals（取り込む先の、その番号範囲オブジェクトの範囲はいったん消える。今の番号は、出したときの値で入る）', 'https://help.sap.com/saphelp_470/helpdata/en/1f/83112d4bc511d189750000e8322d00/content.htm', 'SAP R/3 4.70 の古い版'),
  'h15_nrtr2': ('help', 'Define Number Ranges（範囲の移送：取り込む先では、出した範囲だけが残る）', 'https://help.sap.com/saphelp_46c/helpdata/EN/2a/db2c7dd435d1118b3f0060b03ca329/content.htm', 'SAP R/3 4.6C の古い版'),
  'l15_pca': ('learn', 'Performing the ABAP Post-Copy Automation（システムのコピーのあとの処理：論理システムの名前の変換 BDLS・RFC のキュー・スプール・STRUST・ジョブ）', 'https://learning.sap.com/learning-journeys/managing-the-sap-system-landscape/performing-the-abap-post-copy-automation_c289b5ae-fa9a-42f8-9907-7d2728535bef', ''),
  # ---- 権限と利用者 ----
  'l15_utype': ('learn', 'Maintaining and Evaluating User Data（ユーザーのタイプ：ダイアログ・システム・コミュニケーション・サービス・参照）', L15 + 'exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite/maintaining-and-evaluating-user-data', ''),
  'l15_auth': ('learn', 'Tracing Standard Authorizations（SU53 で足りない権限を見る。足りなければ ST01・STAUTHTRACE のトレース）', L15 + 'implementing-authorizations-in-sap-bw-4hana/tracing-standard-authorizations_f86d7339-22af-4c91-8e18-14a22237f372', 'SAP BW/4HANA の講座'),
  'h15_trace': ('help', 'Recording Authorization Checks（システムトレース ST01・STAUTHTRACE と権限のトレース。SU24 とロールの保守に使う）', 'https://help.sap.com/doc/saphelp_em92/9.2/en-US/ca/c80adc77a440e0a855364a4267079f/content.htm', '古い版のヘルプ'),
  'h15_su24': ('help', 'Editing Authorization Default Values（SU24：初期値の状態が「はい」の権限オブジェクトは、プロファイルジェネレータでロールに入る）', 'https://help.sap.com/doc/saphelp_nw73/7.3.16/en-US/1e/ce3075dd4e4116b23e006552374ffc/content.htm', 'NetWeaver 7.3 の古い版'),
  # ---- ジョブと性能・ロック・更新 ----
  'h15_lock': ('help', 'Deleting Locks（ロックは、無効で、動いている処理をこわさないと確かなときだけ消す。動いている人のロックを消すと、データが失われたり、不整合になったりする）', 'https://help.sap.com/saphelp_em92/helpdata/en/47/ea5db1e97f486ee10000000a42189d/content.htm', '古い版のヘルプ'),
  'h15_upd': ('help', 'The Update Process（更新の処理：V1 のモジュールのあと COMMIT し、ロックを外す。V2 はそのあと）', 'https://help.sap.com/saphelp_em92/helpdata/en/c8/ed15db039b4f45a8507015f531976b/content.htm', '古い版のヘルプ'),
  'h15_upd2': ('help', 'Update Errors（止まった更新は、エクスプレスメールで知らせ、更新の管理 SM13 に「エラー」で残る）', 'https://help.sap.com/saphelp_em92/helpdata/en/26/4b3feea9cf4a90b5d948e206950fb3/content.htm', '古い版のヘルプ'),
  'h15_sat': ('help', 'Analyzing Performance with the ABAP Runtime Analysis（SAT：どこで時間とメモリを使っているかを調べる。システム全体は ST04・ST05・ST06）', 'https://help.sap.com/saphelp_em92/helpdata/en/3c/74c6163ce4459888bc06dedda37685/content.htm', '古い版のヘルプ'),
  # ---- 出力 ----
  'l15_outctl': ('learn', 'Customizing Core Components of Output Control（出力タイプ・出し方 EMAIL・PRINT・EDI・決定表・様式。印刷は SAP のスプールを通る）', L15 + 'customizing-output-control-in-sap-s-4hana-sales/customizing-core-components-of-output-control', ''),
  'l15_outadm': ('learn', 'Introducing Output Management（出力パラメータの決定と、Adobe Document Services で様式から帳票を作るしくみ）', L15 + 'administrating-sap-s-4hana-cloud-public-edition/introducing-sap-s-4hana-output-control_b8f9ca75-c48b-4849-8f9c-691be93d578d', 'Cloud Public Edition の講座'),
  'l15_spool': ('learn', 'Exploring SAP Spool System（スプール依頼と出力依頼。スプールの設定はシステムの管理の仕事）', TIO2 + 'exploring-sap-spool-system-1', ''),
  'l15_sp01': ('learn', 'Monitoring and Troubleshooting Printing Issues（SP01 でスプール依頼と出力依頼の状態を見る。自分の分は SP02）', TIO2 + 'monitoring-and-troubleshooting-printing-issues-1', ''),
  'h15_spad': ('help', 'Printing（印刷する機器は、出力デバイスとして SAP に登録する。SPAD は管理者用、SP01 は利用者と管理者が使う）', 'https://help.sap.com/doc/saphelp_snc700_ehp01/7.0.1/en-US/48/bb212ccf555295e10000000a42189b/content.htm', '古い版のヘルプ'),
  'l15_scot': ('learn', 'Setting Up Communication with SMTP（メールを送る SAPconnect の設定 SCOT は、送るクライアントごとに行う）', TIO1 + 'setting-up-communication-with-simple-mail-transfer-protocol-smtp-', ''),
  'h15_sost': ('help', 'SAPconnect（送信の一覧 SOST で、SAPconnect で送ったメッセージを見て管理する）', 'https://help.sap.com/saphelp_snc70/helpdata/en/48/baabdaca960611e10000000a42189b/content.htm', '古い版のヘルプ'),
  # ---- 拡張 ----
  'l15_cfl': ('learn', 'Using Custom Fields and Logic（項目を作り、画面・レポート・メールと帳票の様式・業務のシナリオで使えるようにする）', L15 + 'expanding-sap-s-4hana-using-key-user-side-by-side-extensibility/using-custom-fields-and-logic_c3abf136-f83f-475d-95e0-2d21d699d890', ''),
  'l15_cfl2': ('learn', 'Using Key-User In-App Extensibility to Create a Custom Field（1つの項目を、関係するアプリ・レポート・様式・API で使う。様式には別の編集の道具で足す）', L15 + 'implementing-sap-s-4hana-cloud-public-edition/using-key-user-in-app-extensibility-to-create-a-custom-field', 'Cloud Public Edition の講座'),
  'h15_enhimpl': ('help', 'Building Your First BAdI Implementation（BAdI の実装は、拡張スポットに割り当てた拡張の実装という入れ物に作る）', 'https://help.sap.com/saphelp_nw73/helpdata/en/44/f518d884056c30e10000000a114a6b/content.htm', 'NetWeaver 7.3 の古い版'),
  # ---- 証明書 ----
  'h15_strust': ('help', 'Getting Started with the Trust Manager（STRUST：SSL サーバ・SSL クライアントなどの PSE と証明書を管理する）', 'https://help.sap.com/saphelp_snc700_ehp01/helpdata/en/5a/e95d3aa9be104ee10000000a11402f/content.htm', '古い版のヘルプ'),
  # ---- 非機能要件 ----
  'g_ipa_nfr': ('ipa', 'IPA「非機能要求グレード」（ユーザーと開発者の認識のずれを防ぐ。モデルシステムを選び、重要な項目からレベルを決める）', 'https://www.ipa.go.jp/sec/softwareengineering/reports/20100416.html', '事業は終了。ページは2023年8月時点の情報'),
  'g_ipa_nfr2': ('ipa', 'IPA「非機能要求グレード」実践セミナーの資料（6つの大項目：可用性・性能・拡張性・運用・保守性・移行性・セキュリティ・システム環境・エコロジー）', 'https://www.ipa.go.jp/files/000066192.pdf', '2018年版に合わせて一部を直した資料'),
  'g_meti_nfr': ('gov', '経済産業省「非機能要求グレード」の調査の報告書（6つに分けた項目の一覧と、運用時間などのレベルの例）', 'https://www.meti.go.jp/policy/it_policy/softseibi/hikinou_grade.pdf', ''),
  'g_tokyo_nfr': ('gov', '東京都「非機能要件一覧（素案）」（継続性：運用時間・計画停止・RPO・RTO・RLO・稼働率などの書き方の例）', 'https://www.toshiseibi.metro.tokyo.lg.jp/bunyabetsu/machizukuri/pdf/digital_r03_shiryou03.pdf', '自治体の資料の例'),
}
