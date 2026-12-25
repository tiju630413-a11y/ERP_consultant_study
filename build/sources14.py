# 出典の追加（第13段：モジュール・部署にまたがる課題と、責任分担表）
L14 = 'https://learning.sap.com/courses/'
K14 = 'https://userapps.support.sap.com/sap/support/knowledge/en/'
S14 = {
  # ---- 会社間 ----
  'x14_icbill': ('learn', 'Creating an Intercompany Billing Document（会社間の請求伝票：IV の販売エリア。在庫転送オーダーにも同じ販売エリアを使う）', L14 + 'configuring-cross-application-processes-in-sap-s-4hana-sales-and-procurement/creating-an-intercompany-billing-document', ''),
  'x14_icinv': ('help', 'Intercompany Billing（会社間の在庫転送では、会社間の請求伝票を、発注する会社の請求書として発注に対して転記できる）', 'https://help.sap.com/saphelp_470/helpdata/en/dd/56155c545a11d1a7020000e829fd11/content.htm', '古い版のヘルプ'),
  'x14_icadv': ('learn', 'Executing the Advanced Intercompany Sales and Stock Transfer Process（2022 から、新しい会社間の販売と在庫転送がある）', L14 + 'functions-innovations-in-sap-s-4hana-sales/executing-the-advanced-intercompany-sales-and-stock-transfer-process_c5f8e409-c8e3-4e0a-b736-6d1d93d0f2bc', ''),
  'x14_ic1p9': ('kba', 'KBA 3774534（会社間の在庫転送 1P9 では、受け取る会社の仕入先の請求書は自動でできない。5HP なら自動でできる）', K14 + '3774534', 'Cloud Public Edition の例'),
  # ---- 固定資産の購入 ----
  'x14_assetpo': ('learn', 'Outlining the Procurement of Fixed Asset Process（勘定設定カテゴリ A の発注には資産マスタが要る）', L14 + 'asset-accounting-integration-aspects/outlining-the-procurement-of-fixed-asset-process_c77b4006-112e-4ada-b980-bffef3b28802', ''),
  'x14_assetval': ('learn', 'Executing the Procurement of Fixed Asset Process for Valuated Goods（評価する入庫では、入庫の日に発注の金額で資産に取得を転記し、相手は GR/IR 勘定）', L14 + 'asset-accounting-integration-aspects/executing-the-procurement-of-fixed-asset-process-for-valuated-goods-valuated-goods_fb1f621d-4b67-4de2-9ff3-1e0e64c3b703', ''),
  'x14_assetnv': ('learn', 'Executing the Procurement of Fixed Asset Process for Non-Valuated Goods（評価しない入庫では、請求書の正味の金額で資産に取得を転記する）', L14 + 'asset-accounting-integration-aspects/executing-the-procurement-of-fixed-asset-process-for-non-valuated-goods_e2eee1ef-63be-42e7-9ff2-5717603d9236', ''),
  # ---- 機微な項目の二重の確認 ----
  'x14_dual': ('kba', 'KBA 3557252（機微な項目の二重の確認：確認していない変更があると、その仕入先は自動支払で止まる。請求書の転記と手動の支払は止まらない）', K14 + '3557252', 'Cloud Public Edition の例'),
  'x14_dual2': ('kba', 'KBA 3454890（BP で銀行の IBAN を変えたとき、FK08・FD08・FK09・FD09 の「機微な項目の変更」の表示）', K14 + '3454890', ''),
  # ---- 請求と会計 ----
  'x14_vfx3': ('kba', 'KBA 3748034（請求伝票を VF02 や VFX3 で会計へリリースすると F5 670）', K14 + '3748034', ''),
  # ---- 責任分担表 ----
  'g_amed_raci': ('gov', '日本医療研究開発機構（AMED）の資料「RACI チャートの例」（説明責任者を先に決める。メンバーが変わったら表を更新して共有する）', 'https://www.amed.go.jp/content/000158666.pdf', '臨床研究の品質管理の例'),
}
