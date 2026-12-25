# 出典の追加（第12段：ヒアリングと設計・拡張と開発・保守と運用・日本の商習慣・契約）
L13 = 'https://learning.sap.com/courses/'
K13 = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
HJ = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/26b08c9979fa435faafcf6033ca0cf93/'
S13 = {
  # ---- 拡張と開発 ----
  'x13_ccl': ('learn', 'Exploring Clean Core Extensibility Best Practices（クリーンコアのレベル A〜D と ATC の判定）', L13 + 'practicing-clean-core-extensibility-for-sap-s-4hana-cloud/explaining-extensibility-model-best-practices_e290f382-800e-40ef-a203-85a13115f487', ''),
  'x13_ccatc': ('learn', 'Exploring How to Make Extensions Clean Core Compliant（ABAP Cloud：リリースされた API を構文チェックで強制・ADT で開発）', L13 + 'sap-s-4hana-cloud-private-edition-extended-warehouse-management/exploring-how-to-make-extensions-clean-core-compliant', ''),
  'x13_ccwp': ('legal', 'SAP ホワイトペーパー「Clean core extensibility」（3層のモデルから、A〜D の4つのレベルへ）', 'https://www.sap.com/documents/2024/09/20aece06-d87e-0010-bca6-c68f7e60039b.html', ''),
  'x13_ccnews': ('legal', 'SAP News「Extend SAP S/4HANA Cloud the right way: clean and clear」（オンスタックとサイドバイサイド）', 'https://news.sap.com/2025/08/extend-sap-s4hana-cloud-right-way-clean-clear/', '2025年8月'),
  'x13_abapext': ('legal', 'SAP ガイド「Extend SAP S/4HANA in the cloud and on premise with ABAP based extensions」（版 2.3：3層のモデルからクリーンコアのレベルへ）', 'https://www.sap.com/documents/2022/10/52e0cd9b-497e-0010-bca6-c68f7e60039b.html', '2025年8月の版'),
  'x13_enhfw': ('help', 'Enhancement Framework（暗黙と明示の拡張オプション・拡張スポット・拡張の実装）', 'https://help.sap.com/doc/saphelp_nw73/7.3.16/en-US/42/d356adddec036fe10000000a114cbd/content.htm', 'NetWeaver 7.3 の古い版のヘルプ'),
  'x13_badi': ('help', 'BAdIs（BAdI の定義と呼び出し：GET BADI・CALL BADI、BAdI の実装）', 'https://help.sap.com/saphelp_nwpi711/helpdata/en/72/581c42f0705033e10000000a155106/content.htm', 'NetWeaver 7.1 の古い版のヘルプ'),
  'x13_spau': ('learn', 'Performing the SPAU Modification Adjustment（SPDD は ABAP Dictionary、SPAU はそのほかのオブジェクト）', L13 + 'sap-s-4hana-conversion-and-sap-system-upgrade/performing-the-spau-modification-adjustment', ''),
  'x13_spam': ('help', 'Support Package Manager: Adjusting Modifications（サポートパッケージの取り込みで、修正した SAP のオブジェクトを調整する）', 'https://help.sap.com/saphelp_470/helpdata/en/53/5c36c25db111d2b414006094b9ea64/content.htm', 'SAP R/3 4.70 の古い版のヘルプ'),
  # ---- 保守・運用とサポート ----
  'x13_prio': ('legal', 'SAP Support の資料「Case Management」（ケースの優先度：High・Medium・Low の定義、SAP for Me でケースを作る）', 'https://assets.dm.ux.sap.com/supportwebcasts/pdfs/english_case_management.pdf', 'SAP Support の説明資料'),
  'x13_prio2': ('com', 'SAP Community「Incidents priorities at SAP」（Very High は本番が止まったときなど・リモートでつなげるようにしておく）', 'https://community.sap.com/t5/additional-blog-posts-by-sap/incidents-priorities-at-sap/ba-p/13216856', 'SAP の社員のブログ'),
  'x13_vh': ('kba', 'KBA 2682601（ケースを Very High にできるとき：本番の停止・稼働の判断など）', K13 + '2682601', ''),
  'x13_esla': ('legal', 'SAP Support「Mission Critical Support」（Very High と High のケースの応答の約束：SAP Enterprise Support）', 'https://support.sap.com/en/offerings-programs/enterprise-support/mission-critical-support.html', ''),
  'x13_ewa': ('legal', 'SAP Support「SAP EarlyWatch Alert」（システムの重要な管理の領域を自動で分析し、週ごとに報告。保守契約にふくまれる）', 'https://support.sap.com/ja/alm/sap-focused-run/expert-portal/early-watch-alert.html', '日本語のページ'),
  'x13_ewa2': ('legal', 'SAP Support「SAP EarlyWatch Alert」（SAP for Me で見る・S ユーザーが要る）', 'https://support.sap.com/en/offerings-programs/support-services/earlywatch-alert.html', ''),
  'x13_solman': ('legal', 'SAP Support「SAP Solution Manager 7.2」（メインストリーム保守は2027年末まで・SAP Cloud ALM への移行を勧める）', 'https://support.sap.com/solution-manager', ''),
  'x13_calm': ('legal', 'SAP Support「Transition to SAP Cloud ALM」（日本語：2027年末までに移行を）', 'https://support.sap.com/ja/alm/sap-cloud-alm/transition-to-sap-cloud-alm.html', '日本語のページ'),
  'x13_almfaq': ('legal', 'SAP Support「ALM Questions & Answers」（SAP Enterprise Support の契約があれば SAP Cloud ALM のテナントを無料で申し込める）', 'https://support.sap.com/en/alm/faq.html', ''),
  # ---- 日本の商習慣と SAP ----
  'x13_isj': ('help', 'Invoice Summary（日本：締め請求。月の請求書の作成と、入金の消込）', HJ + '47e334500c193c84e10000000a42189c.html', 'S/4HANA（オンプレミス）のヘルプ'),
  'x13_isjclr': ('help', 'Clearing Process（日本：締め請求の入金を、全銀の形式の取引明細で取り込んで消し込む）', HJ + '487775151db972d5e10000000a42189c.html', 'S/4HANA（オンプレミス）のヘルプ'),
  'x13_zengin': ('kba', 'KBA 3051162（日本の支払媒体の形式：JP_ZENGINKYO・JP_ZENGINKYO_XML・JP_EMC_XML・JP_ZENGINKYO_I と振込手数料の勘定）', K13 + '3051162', 'Cloud Public Edition の例'),
  'x13_zengin2': ('kba', 'KBA 2894733（全銀の国内振込 RFFOJP_T で、振込手数料を転記するときの銀行の勘定）', K13 + '2894733', 'SAP ERP の記載'),
  'x13_zengin3': ('kba', 'KBA 3478710（全銀の国内振込で、自社銀行の支店のデータがないと支払のファイルができない）', K13 + '3478710', 'Cloud Public Edition の例'),
  'x13_jploc': ('com', 'SAP Community「Country Version – Japan (Finance)」（全銀・電子記録債権・締め請求・減価償却など）', 'https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/country-version-japan-finance/ba-p/13532656', 'メンバーのブログ'),
  # ---- 契約と働き方 ----
  'ipa_model': ('ipa', 'IPA「情報システム・モデル取引・契約書（第二版）」（ユーザとベンダのどちらにも偏らない契約書の見本）', 'https://www.ipa.go.jp/digital/model/model20201222.html', '最終更新 2025年6月'),
  'ipa_model2': ('ipa', 'IPA「情報システム・モデル取引・契約書」からの見直しのポイント（民法の改正：契約不適合責任・報酬の請求）', 'https://www.ipa.go.jp/digital/model/review-point.html', '2025年6月'),
  'g_meti_model': ('gov', '経済産業省「情報システム・モデル取引・契約書（第一版）」（工程ごとの準委任型・請負型の分け方）', 'https://www.meti.go.jp/policy/it_policy/keiyaku/model_keiyakusyo.pdf', '2007年4月'),
  'g_mhlw37': ('gov', '厚生労働省「37号告示」関係疑義応答集（派遣か請負かは、契約の形ではなく実態で判断）', 'https://www.mhlw.go.jp/bunya/koyou/gigi_outou01.html', '厚生労働省'),
  'g_mhlw37c': ('gov', '厚生労働省「37号告示」に関する疑義応答集（第3集）（アジャイル型の開発と準委任・会議やチャットでの指示）', 'https://www.mhlw.go.jp/content/001704257.pdf', '厚生労働省'),
}
