# 第35段の出典：連携の監視とエラーの再処理・地図に足した業務
_H = 'https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/'
_Q = '.html?locale=en-US&state=PRODUCTION&version=2025.002'
_I = 'https://help.sap.com/docs/SAP_INTEGRATION_SUITE/9519789d5664487f8b9cd89eba514477/'
_IQ = '.html?locale=en-US&state=PRODUCTION&version=CLOUD'
def h(t, p): return ('help', 'SAP ヘルプ（S/4HANA 2025）' + t, _H + p + _Q, '')
S36 = {
  # AIF
  'h36_aiferr': h('「Error Handling in SAP AIF」（メッセージを担当者に配る・アラート・レポート。エラーを直してやりなおす。ログの保存と SLG2 での削除。/AIF/CONTENT_EXTRACT。/AIF/IFMON と /AIF/ERR には、SAP_AIF_USER をもとにしたロールと、/AIF/RECIPIENTS への登録が要る）', '26c2d5e366bc44c1a98f2a9212a0c49d/c15d15baa025488faef8f7d49613276c'),
  'h36_aifcc': h('「How to Monitor Messages for the Replication of Cost Centers」（メニューの Monitoring and Error Handling か /AIF/ERR。失敗したら、直して・やりなおす・取り消す）', '411cb79b20e04629918bd4009ca9a616/1007289ae8b14e9cbcb1602803aa941c'),
  'h36_aifapi': h('「Product Group Data - Read」（SOAP の API。AIF の内容を展開し、受け手を登録して、/AIF/ERR か SRT_MONI で見る）', '18fe3fab96864826bfa0be0de4f65b85/279eb92259584b1891753250bc3ae320'),
  'h36_purgrp': h('「Purchasing Groups - Replicate」（SOAP の API。AIF か SRT_MONI で監視する）', '91af7f8d3acd47da90d33aaacfcd0d59/31d7a246722f43319726d5a7c8cc7b33'),
  # SOAP
  'h36_soaphint': h('「Helpful Hints for Technical Configuration」（ロール SAP_BC_WEBSERVICE_CONFIGURATOR。SOAMANAGER の Tools → Health Check で SICF のノードの不足などを直す。SRT_MONI でメッセージを見る・SRT_UTIL でエラーを調べる・SRT_TOOLS で試す）', 'e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/1b5984c1bee54d62aaf445d433f1d2f4'),
  # RFC のキュー
  'h36_trfc': h('「Monitoring the Transactional RFC」（SM58 で宛先ごとに見る。成功したものは自動で消える。qRFC のモニタ SMQ1 にも、まだ送っていない最後の tRFC が出る）', '8999cee59b7c44fdb53fbbb4d703f8e6/df6ad0531d8b4208e10000000a174cb4'),
  'h36_bgrfc': h('「Background RFC Communication」（bgRFC のモニタ SBGRFCMON。権限オブジェクト S_BGRFC が要る。エラーのときに tRFC が使われることがあり、SM58 で見る）', 'f63dd39a28bb4b90adbf9e608aff58ea/0ef87cc84f2e4c4888cba80832884af0'),
  'h36_bgrfcmon': h('「BGRFC Monitor」（SBGRFCMON でデータの送りの状態を見て、技術の問題で止まったユニットをやりなおす）', '0f4ab800d01c4366b0c9aaff06a64320/ce1e4cbc85d5401f9dacc50c416e3a90'),
  'h36_smq2': h('「Batch Report」（キューは受けのキューにあり、SMQ2 で見る）', '95ad0cb1c441447888d695da7f3fd3d9/69093f54a27a1e6ee10000000a441470'),
  'h36_smqr': h('「Set QIN Scheduler」（受けのキューを自動で処理するため、SMQR の Registration でキューの名前を登録する）', '6ce333200159404793eb5784647ca0df/18eea9270dcb48679e253ad00e1320fc'),
  'h36_sysfail': h('「Confirmation of Putaway Warehouse Tasks for Handling Units」（JIT 呼出の例：技術の理由で更新できないと、メッセージのキューが SYSFAIL になり、エラーのログができる）', '9832125c23154a179bfa1784cdc9577a/a7b20a8d49d44228b5247f254dc75d4b'),
  'h36_ewmq': h('「Administration and Monitoring」（EWM との連携。送りと受けのキューを見る。S/4HANA から EWM への送りのキューの問題は、RFC の宛先など技術のことが多い）', '2d95c3180a974e0aad07556ee4d28e94/7d94ed52e6fda436e10000000a423f68'),
  'h36_ewmmq': h('「Message Queue Monitoring」（EWM の倉庫管理モニタで、つながった ERP の受けのキューを見て、実行・状態の戻し・やりなおしをする）', '9832125c23154a179bfa1784cdc9577a/a637135212673e3ae10000000a441470'),
  # Integration Suite
  'h36_cistat': ('help', 'SAP ヘルプ（SAP Integration Suite）「Message Status」（COMPLETED・PROCESSING・RETRY・ESCALATED・FAILED・CANCELLED・DISCARDED・ABANDONED）', 'https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/message-status?version=CLOUD', ''),
  'h36_ciretry': ('help', 'SAP ヘルプ（SAP Integration Suite）「Apply the Retry Pattern with JMS Queue」（エラーのとき JMS のキューからやりなおす。Monitor Message Processing で状態は Retry。Dead-Letter Queue）', _I + 'da17d2d9ef1e4387b31787cd2b454f63' + _IQ, ''),
  'h36_cids': ('help', 'SAP ヘルプ（SAP Integration Suite）「Decoupling via Data Store」（データストアからやりなおす。保存されていないメッセージは送った側が送りなおす。書いた変数は元にもどらない）', _I + 'd115669dcb694ae0b9dccd04bf3d889f' + _IQ, ''),
  # 地図
  'h36_pirnm': h('「Creating Info Record f. Material w/o Master Record」（購買情報は、購買組織とプラントごとにするか、プラントによらないものにする）', 'af9ef57f504840d2b81be8667206d485/5a7fb65334e6b54ce10000000a174cb4'),
  'h36_resv': h('「Reservation」（指図・ネットワーク・WBS を作ると、構成品目が自動で予約される。自動の予約は手で変えられない）', '91b21005dded4984bcccf4a69ae1300c/ade0ba538c95b54ce10000000a174cb4'),
  'h36_gires': h('「Goods Issue with Reference to an Order」（出庫のとき、指図か予約を参照する。計画外の出庫では、予約が自動でできる）', '91b21005dded4984bcccf4a69ae1300c/8064bd534f22b44ce10000000a174cb4'),
  'h36_inbewm': h('「Goods Receipt Posting from External Procurement」（入荷伝票は、購買発注などの入る予定から作るか、手で作る。仕入先の出荷の通知（ASN）から入荷伝票ができる）', '9832125c23154a179bfa1784cdc9577a/4f436d1b65581242e10000000a42189b'),
  'h36_lret': h('「Lean Customer Returns Processing」（返品の受注 → 入庫 → 返品の出荷を参照してクレジットメモ。請求のブロックを外すと請求できる）', '7b24a64d9d0941bda1afa753263d9e39/199070fbb7084b69a95e3d8b1ac16f35'),
  'h36_pi': h('「Physical Inventory Analysis」（明細ごとに数を入れる。差異を転記すると、入出庫伝票と会計伝票ができる）', '91b21005dded4984bcccf4a69ae1300c/3061bd534f22b44ce10000000a174cb4'),
  'h36_piproc': h('「Physical Inventory Process」（伝票を作る → 数を入れる → 差異を転記。段をまとめてもできる）', '91b21005dded4984bcccf4a69ae1300c/2761bd534f22b44ce10000000a174cb4'),
  'h36_batchlvl': h('「Batch Level」（バッチの番号が一意になる範囲：クライアント・品目・プラント）', '4eb099dbc8a6435c9b36a854a7e05522/b6fdb753128eb44ce10000000a174cb4'),
  'h36_sdoc': h('「Sales Documents」（見積を参照して受注を作る。引合・見積・受注・出荷・請求のつながりが伝票フローになる）', '7b24a64d9d0941bda1afa753263d9e39/aa64b65334e6b54ce10000000a174cb4'),
  'h36_subproc': h('「Item Subsequent Process Flow」（受注の API。見積の明細を参照して受注の明細を作ると、見積の明細が前の明細、受注の明細が後の明細）', '19d48293097f4a2589433856b034dfa5/1c2c795ea9b84af88f5527709a4d1792'),
  'h36_aret': h('「Customer Returns Processing」（アドバンスト返品管理。返金はクレジットメモか、無償の代わりの出荷。Manage Customer Returns のアプリで返金を決める）', '7b24a64d9d0941bda1afa753263d9e39/ef17554b70b946e588cf4fb378fa4622'),
  'h36_ses': h('「Service Procurement with SAP Business Network and SAP Fieldglass (4R2)」（サービスエントリシートが承認済みで転記されると、入庫が自動でできる）', 'b196331de5d84d36b80eee10f5da33fc/2a0d6dbbe16e4e3281c3ce1d9bd994cf'),
  'h36_ses2': h('「Guided Buying Capability with SAP Ariba Buying (2NV)」（リーンサービスの明細は、サービスが終わったらサービスエントリシートを作り、そのあと入庫ができる）', '754a46a305c642559f21625ca2744170/1365c41b1b0d42d2877fbd343ab8116a'),
}
