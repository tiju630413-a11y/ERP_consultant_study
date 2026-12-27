# 第32段：開発の「決め方」「IDoc」「ATC」と、開発のお困りごと・4択
DEVNOTE33 = {
  'how': '要望をどの方法で作るかを、クリーンコアのレベルの高い順に考えます。SAP は「できるだけ高いレベルで」拡張することを勧めています。下の「要望ごとの方法」は、SAP Learning の表をもとにしています。',
  'idoc': 'S/4HANA の EDI（取引先との電子のやりとり）と ALE（システムの間のマスタの配布）で使う、おもな IDoc のメッセージタイプです。何が起きるか、設定、よくある落とし穴を、SAP ヘルプと公開の KBA にもとづいて書きます。',
  'atc': 'ATC（ABAP テストコックピット）で、クリーンコアの開発を見張る設定です。チェックの設定（チェックバリアント）の状態は、索引と同じ SAP の Cloudification Repository のデータです。',
}

DEVHOW = dict(
  steps=[
    dict(lv='', t='1. 標準と設定で足りるか', d='まず、標準の機能と設定でできないかを確かめる（Fit-to-Standard）。作らずにすめば、保守もいらない。', k='k3', cards=['fts'], src=[]),
    dict(lv='A', t='2. キーユーザーの拡張で足りるか', d='Custom Fields and Logic・Custom CDS Views・Custom Business Objects などのアプリで足す。道具はどれも Fiori アプリで、オンプレミスをふくむすべての導入形態で使える。', k='k1', cards=['keyext'], src=['l33_ku', 'l33_ext']),
    dict(lv='A', t='3. 開発者の拡張（ABAP Cloud）で作れるか', d='リリースされた API と拡張ポイントだけを使う。使えるものは、この「開発」の索引でレベル A のものをさがす。', k='k1', cards=['keyext', 'ccl'], src=['x13_ccl', 'x13_ccatc']),
    dict(lv='A', t='4. サイドバイサイド（SAP BTP）が合うか', d='SAP BTP の上に作り、リリースされた API で S/4HANA とつなぐ。S/4HANA の中の拡張より、Public（SAP Cloud ERP）に移しやすい。', k='k1', cards=['btp', 'btpdev'], src=['x13_ccl']),
    dict(lv='B', t='5. リリースされた API がなければ Classic API', d='BAPI・CL_SALV_TABLE・CL_GUI_ALV_GRID など、SAP が Classic API として示したものを、従来の ABAP（言語のバージョン Standard）で使う。Classic API を包むラッパーも、レベル B。', k='k1', cards=['rfc', 'ccl'], src=['x13_ccl', 'c31_classic']),
    dict(lv='C', t='6. それもなければ内部のオブジェクト', d='お客さま向けでない汎用モジュールやクラス、テーブルの読みとりは、予告なく変わる危険がある。ATC の免除（exemption）で管理し、理由を残す。', k='k1', cards=['ccl'], src=['x13_ccl', 'c31_atc']),
    dict(lv='D', t='7. 修正・テーブルへの書きこみ・暗黙の拡張は使わない', d='修正（モディフィケーション）、SAP のテーブルへの書きこみ、暗黙の拡張はレベル D。すぐに直すことが勧められる。', k='k1', cards=['modif', 'ccl'], src=['x13_ccl']),
  ],
  rows=[
    dict(n='画面を変える', ku='実行時の画面の調整（Fiori アプリ）と、個人の設定', dev='Web の開発ツールで、画面の部品を隠す・拡張ポイント・ビューの置きかえ（Private とオンプレミス）', cl='Web Dynpro や Web UI のアプリは、SAP Screen Personas やカスタマイジング', sb='', nolv=['dev'], src=['l33_ext']),
    dict(n='項目を足す', ku='Custom Fields and Logic。テーブルだけでなく、関わる CDS ビューと OData サービスまで広げる', dev='', cl='カスタマイジングのインクルード（CI_）・アペンド構造・拡張のインクルード', sb='', src=['l33_ext']),
    dict(n='データを読む（CDS ビュー）', ku='Custom CDS Views。リリースされたビューの上に作る', dev='ABAP Cloud の CDS ビュー（リリースされたビューの上に作る）', cl='ADT で書く従来の CDS ビュー（複雑な選び方もできる）', sb='データを SAP BTP に写してそこで CDS ビューを作る、または SAP BW などに取り出す', src=['l33_ext', 'x13_ccatc']),
    dict(n='業務のロジックを足す', ku='Custom Logic。BAdI を、制限のある ABAP で実装する', dev='ABAP Cloud で、リリースされた BAdI を実装する', cl='BAdI（SE18・SE19）・AMDP BAdI・SMOD/CMOD・BTE・VOFM のユーザーエグジット（修正のキーが要る）。暗黙の拡張と修正はレベル D', sb='外のサービスを使うロジックは、Custom Logic と組みあわせる', src=['l33_ext', 'x13_ccl']),
    dict(n='アプリとデータを作る', ku='Custom Business Objects。保守のアプリもできる', dev='RAP（ABAP Cloud）', cl='BOPF・Web Dynpro・SAP GUI の画面。SAP GUI の画面は、新しいアプリにはふつう勧められない', sb='SAP BTP の上に Java・JavaScript・ABAP で作り、OData や BAPI を呼ぶ', src=['l33_ext']),
    dict(n='帳票とメール', ku='Maintain Form Templates（Adobe LiveCycle Designer、データは OData から）と Maintain Email Templates', dev='', cl='従来の帳票の技術（従来の Adobe Forms など）。メールの文は設定かコードの拡張で', sb='', src=['l33_ext']),
  ],
  care=[
    ['拡張は、使っている技術のうち、いちばん低いレベルで評価される。', 'k1'],
    ['Private とオンプレミスでは、レベル A だけでは足りない範囲もある。S/4HANA の中の拡張を Public に移すには、ふつう手直しが要る。', 'k1'],
    ['3層のモデルのころに作った、Classic API を包むラッパー（tier 2）は、かならずしも作りなおさなくてよい。', 'k1'],
  ],
  src=['x13_ccl', 'l33_ku', 'l33_ext', 'x13_abapext', 'x13_ccwp'],
)

def I(n, t, what, care=(), cards=(), src=(), tags=()):
    return dict(n=n, t=t, what=what, care=[list(c) for c in care], cards=list(cards), src=list(src), tags=list(tags))

DEVI = [
 dict(g='販売：受注から請求まで', items=[
  I('ORDERS', 'メッセージタイプ', '買い手の発注を受けとり、受注を作る。エラーのときは、直してから処理しなおせる。返品の発注を受けとると、返品受注ができる。', care=[
    ['返品の IDoc に参照があれば、請求伝票（請求が終わっていないときは受注）を参照して返品受注を作る。参照が見つからなければ、参照なしで作る。', 'k1'],
    ['SAP は、EDIFACT などの標準と IDoc の間の変換を用意していない。変換は外の EDI のしくみでする。', 'k1']],
    cards=['so', 'ret', 'idoc'], src=['h33_sdidoc', 'h33_sdedi', 'h33_aleedi'], tags=['受けとる']),
  I('ORDRSP', 'メッセージタイプ', '受注の確認を、買い手に送る。買い手の期待した価格が合えば自動で送れる。合わなければ、価格を変えた確認や、明細を断る確認を送る。', care=[
    ['返品では、ふつう2回送る。1回めは受けとったことの確認、2回めは承認か却下（承認すると RMA の番号がつく）。', 'k1']],
    cards=['so', 'ret', 'idoc'], src=['h33_sdidoc'], tags=['送る']),
  I('DESADV', 'メッセージタイプ', '出荷通知（ASN）。出荷伝票を作り、ピッキングして出庫を転記すると、自動で買い手に送られる。', care=[
    ['SAP ヘルプの販売の表では、IDoc タイプの名前の DELVRY で書かれている。IDoc タイプの例は DELVRY03。', 'k1']],
    cards=['dlv', 'pgi', 'idoc'], src=['h33_sdidoc', 'h33_snc'], tags=['送る', 'IDoc タイプ DELVRY 系']),
  I('INVOIC', 'メッセージタイプ', '請求書を、買い手に送る。請求伝票ができると送られ、買い手では仕入先の請求書になる。返品のクレジットメモも、同じメッセージタイプで送る。', cards=['bill', 'idoc'], src=['h33_sdidoc'], tags=['送る']),
  I('DELINS', 'メッセージタイプ', '得意先の納入日程（内示など）を受けとり、販売の日程契約の日程を作る・変える。EDI のしくみが、品目ごとに1つの IDoc に分ける。', care=[
    ['日程契約は、得意先と品目の番号・得意先の番号・得意先のプラント・（設定すれば）発注番号や荷下ろし場所などでさがす。', 'k1'],
    ['日程契約が見つからないときやエラーのときは、担当者にメールが届く。VA32 でさがして直すか、IDoc を手で処理するか、正しければ日程契約を新しく作る。', 'k1']],
    cards=['naiji', 'idoc'], src=['h33_delins'], tags=['受けとる', 'IDOC_INPUT_DELINS']),
 ]),
 dict(g='購買：発注から請求書まで', items=[
  I('ORDERS', 'メッセージタイプ', '発注を、仕入先に送る。販売と購買では、IDoc は出力の管理（出力の決定）から作られる。', care=[
    ['送った IDoc に、条件のセグメント（E1EDP05・E1EDK05）が入らないことがある（KBA 2476238 の題名）。', 'k1']],
    cards=['po', 'outmgmt', 'idoc'], src=['h33_aleedi', 'k33_pocond'], tags=['送る', 'IDoc タイプの例 ORDERS05']),
  I('ORDRSP', 'メッセージタイプ', '仕入先からの発注確認を受けとる。確認管理キーがなければ、確認の番号だけを記録する。キーがあれば、数量と日付を記録し、数量・日付（・設定すれば価格）をチェックする。', care=[
    ['分けて届いた確認をあとから受けとると、それまでの確認（手で入れたものも EDI のものも）は消え、新しい確認だけになる。仕入先には、確認ずみの分もふくめて毎回送ってもらう。', 'k1'],
    ['仕入先の価格を取りこむには、確認管理の設定で価格の印と許容範囲が要る。範囲の外なら、エラーのメッセージになる。', 'k1'],
    ['許容範囲や、仕入先の品目番号の取りこみを変えたいときは、拡張 MM06E001 がある。', 'k1']],
    cards=['po', 'inbdlv', 'idoc'], src=['h33_mmconf', 'h33_snc'], tags=['受けとる', 'IDoc タイプの例 ORDERS05']),
  I('DESADV', 'メッセージタイプ', '仕入先の出荷通知を受けとり、入荷伝票（インバウンドデリバリ）を作る。確認管理キーに「出荷通知・入荷」があれば、数量と日付が発注の明細に記録される。', care=[
    ['こうしてできた入荷伝票は、発注からは変えられない。入荷伝票の変更で直す。', 'k1']],
    cards=['inbdlv', 'gr', 'idoc'], src=['h33_mmconf'], tags=['受けとる']),
  I('INVOIC', 'メッセージタイプ', '仕入先の請求書を受けとり、請求書照合の伝票を転記する。正しければ IDoc ごとに1つの請求書ができる。差異があれば、バックグラウンドの照合のために保存される。転記できなければ IDoc がエラーのステータスになる。', care=[
    ['EDI の請求書では、追加の請求（あとからの請求）、計画した付随費用の決済、発注とちがう単位での転記、ブロックされた発注明細の請求書はできない。', 'k1'],
    ['設定：どの会社コードに転記するか、仕入先の税の情報をどの税コードにするか、伝票タイプと差異の扱い（プログラムのパラメータ）。', 'k1'],
    ['処理コードは INVL（請求書照合）。計画していない付随費用や、勘定への直接の転記は、拡張 MRMH0002 で扱う。', 'k1']],
    cards=['iv', 'idoc'], src=['h33_mmiv'], tags=['受けとる', 'IDoc タイプ INVOIC01']),
 ]),
 dict(g='マスタの配布（ALE）', items=[
  I('MATMAS', 'メッセージタイプ', '品目マスタを、ほかのシステムに配る。BD10 で送り、変更分は変更ポインタから BD21 で IDoc を作る。受けとる側は BD87 で確かめる。', care=[
    ['変更分を送るには、メッセージタイプごとに変更ポインタを有効にし（BD50）、変更を見る項目を決め（BD52）、全体でも有効にする（BD61）。', 'k1'],
    ['配布モデル（BD64）に受け手がないと、通信の IDoc ができない（KBA 3602419 の題名）。', 'k1'],
    ['MRP エリアのデータは、MATMAS では送れない・変えられない（KBA 2268203 の題名）。', 'k1']],
    cards=['mat', 'idoc'], src=['h33_matale', 'h33_chgptr', 'k33_matcp', 'k33_matmodel', 'k33_mrparea', 'k33_matbd21'], tags=['送る・受けとる']),
  I('CLFMAS', 'メッセージタイプ', '分類（品目のクラスと特性の値）を配る。品目マスタと組みで、配布モデルに足す。', cards=['clf', 'mat', 'idoc'], src=['h33_matale'], tags=['送る・受けとる']),
  I('DEBMAS', 'メッセージタイプ', '得意先のマスタを配る。S/4HANA では、受けとった IDoc からビジネスパートナ（BP）が作られ、CVI で得意先になる。', care=[
    ['BP のロールが作られない、得意先の番号と BP の番号が合わない（CVI_MAPPING011）といった KBA がある。BP のグループ・番号範囲・CVI の設定を確かめる。', 'k1'],
    ['送り手で銀行の情報を消しても、受け手では消えない（KBA 3344959 の題名）。', 'k1']],
    cards=['bp', 'cvi', 'idoc'], src=['k33_bprole', 'k33_bpnum', 'k33_bpbank', 'k33_bpchg'], tags=['送る・受けとる']),
  I('CREMAS', 'メッセージタイプ', '仕入先のマスタを配る。注意は DEBMAS と同じ（BP・CVI・番号範囲・銀行の情報）。', cards=['bp', 'cvi', 'idoc'], src=['k33_bprole', 'k33_bpnum', 'k33_bpbank'], tags=['送る・受けとる']),
 ]),
 dict(g='しくみと道具', items=[
  I('WE19', 'トランザクション', 'IDoc のテストツール。送る IDoc の送り手と受け手を入れかえて、受けとる IDoc にすれば、1つのシステムで流れを試せる。', cards=['idoc'], src=['h33_aleedi']),
  I('WE02', 'トランザクション', 'IDoc の表示。できた IDoc とステータスを見て確かめる（エラーなら BD87 で処理しなおす）。', cards=['idoc'], src=['h33_aleedi', 'x10_idocst']),
  I('WE20', 'トランザクション', 'パートナプロファイル。相手ごとに、送る・受けとるメッセージタイプ、IDoc タイプ、ポート、処理コードを決める。', cards=['idoc'], src=['h23_idocport']),
  I('BD64', 'トランザクション', '配布モデル。どのメッセージタイプを、どのシステムからどのシステムへ配るか（フィルタもふくめて）を決める。', cards=['idoc'], src=['h33_matale', 'k33_matmodel']),
 ]),
]

def A_(n, t, what, care=(), src=(), tags=(), lv=''):
    return dict(n=n, t=t, what=what, care=[list(c) for c in care], cards=['ccl'], src=list(src), tags=list(tags), lv=lv)

DEVA = [
 dict(g='チェックの設定（チェックバリアント）', items=[
  A_('ABAP_CLEAN_CORE_DEVELOPMENT', 'チェックバリアント', 'クリーンコアの開発のための設定。レベル A は指摘なし、B は優先度3（情報）、C は優先度2（警告）、D は優先度1（エラー）で出す。SAP BTP の ATC と、S/4HANA 2025 FPS01 から使える。', care=[
    ['S/4HANA 2023 と 2025 FPS00 では使えない。ABAP_CLOUD_DEVELOPMENT_DEFAULT をコピーして、下の「クリーンコアのチェック」を足す。', 'k1']],
    src=['x13_ccl', 'c31_atc', 'h31_cr'], tags=['リリース済み（データ）']),
  A_('ABAP_CLOUD_DEVELOPMENT_DEFAULT', 'チェックバリアント', 'ABAP Cloud の開発のための、標準の設定。はじめて ATC を設定するときは、これをコピーして自分の標準の設定を作る。', src=['c31_atc', 'h31_cr'], tags=['リリース済み（データ）']),
  A_('ABAP_CLEAN_CORE_READINESS', 'チェックバリアント', 'ECC や 2023 より前の S/4HANA のコードを、SAP BTP の ATC から調べて、クリーンコアにどれだけ近いかを見る設定。', care=[
    ['S/4HANA 2023・2025 を中央の ATC にするときは、自分のチェックの設定を作り、「Clean Core」のカテゴリのチェックをすべて入れて、遠隔で実行する。', 'k1']],
    src=['c31_atc'], tags=['SAP BTP の ATC']),
  A_('ABAP_CLOUD_DEVELOPMENT_3TIER', 'チェックバリアント', '3層のモデルのころの設定。2025 のデータでは非推奨。', src=['h31_cr', 'x13_ccwp'], tags=['非推奨（データ）']),
 ]),
 dict(g='クリーンコアのチェック（2023・2025 FPS00 で足すもの）', items=[
  A_('Usage of APIs', 'チェック', 'SAP の API の使い方を見る。リリース済み → 指摘なし、Classic API → 情報、分類がない（内部）→ 警告、API ではない（noAPI）→ エラー（後継があれば出す）。テーブル・ビュー・プログラムは API ではないので、読むと警告、書くとエラー。', care=[
    ['Classic API の一覧（objectClassifications_SAP.json）を使う。インターネットにつながらないシステムでは、プログラム SYCM_API_CLASSIFICATION_MANAGR でファイルを取りこむ。調べるのはお客さまのシステムの中だけで、データは外に出ない。', 'k1'],
    ['「Usage of Released APIs」のチェックの代わりになる。従来の ABAP では、ABAP Cloud かどうかのチェックははずすので、指摘が大きく減る。', 'k1']],
    src=['c31_atc', 'x13_ccl']),
  A_('Allowed SAP enhancement technologies', 'チェック', '拡張（ENHO）で、許されない拡張の技術を使っていないかを見る。', care=[
    ['S/4HANA 2023 では、SAP Note 3565942 を入れると使える。チェックの修正は SAP Note 3627152 で受けとる。', 'k1']],
    src=['c31_atc']),
  A_('Search for customer modifications', 'チェック', 'お客さまの修正をさがす。クリーンコアでは、パラメータ「Only Business Modifications」で、技術的な修正（SD のユーザーエグジットなど）をのぞく。', care=[
    ['このパラメータには SAP Note 3679781 が要る。', 'k1']],
    src=['c31_atc']),
  A_('Critical statements', 'チェック', '危ない命令をさがす。チェックの詳細で、パラメータを決めておく。', src=['c31_atc']),
  A_('Code Vulnerability Analyzer（CVA）', 'チェック', 'セキュリティのチェック。ライセンスがあれば足す。', src=['c31_atc', 'x13_ccl']),
 ]),
 dict(g='運用', items=[
  A_('中央の ATC', '運用', '開発とテストのシステムにつないだ、中央の ATC で見る。SAP BTP の ATC が勧められている（S/4HANA 2023・2025 を中央にすることもできる）。', src=['c31_atc']),
  A_('移送のブロック', '運用', '開発システムで、優先度1と2の指摘があると、移送のタスクと移送依頼をリリースできないようにする。', src=['c31_atc']),
  A_('免除とベースライン', '運用', 'Classic API が使えない古いコードで内部のオブジェクトを使うときは、ATC の免除（exemption）で管理する。古いコードが多く直す価値が小さいときは、新しい開発を始める前に、今の指摘でベースラインを作る。', src=['c31_atc']),
  A_('クイックフィックス', '運用', 'SAP の標準のテーブルへの SELECT を、後継の CDS ビューに自動で置きかえる（SAP Note 3752345・3762392）。後継の CDS ビューがあり、使う項目がすべて対応するときだけ出る。', src=['c31_atc']),
 ]),
]
for _g in DEVA:
    for _x in _g['items']:
        if _x['n'] in ('中央の ATC', '移送のブロック', '免除とベースライン'): _x['cards'] = ['ccl', 'it_env']

TG33 = ['開発・拡張']
TROUBLES33 = [
 dict(id='t_badinocall', g='開発・拡張', title='BAdI を実装したのに呼ばれない', msg='', en='', type='動き', who=['dev', 'app'],
   cause=['BAdI は、決まった画面・アプリ・API からしか呼ばれないことがある（例：MMIM_GR4XY_CHECK_DATA は入庫の Fiori アプリだけ、LOG_EDI_MM_INVOICE_CE_MAP は SOAP の API だけ）。', '出力のメールの受取人の BAdI は、出力パラメータの決定の表で「カスタムロジックから足す」を選んだ行でだけ呼ばれる。', '実装が有効になっていない、フィルタの値が合わない。'],
   check=['BAdI の説明と KBA で、どの画面・アプリ・API から呼ばれるか', '実装が有効か、フィルタの値', '同じ操作を、BAdI が呼ばれるはずの画面でやってみる'],
   fix=['呼ばれる画面や API に合わせて、使う BAdI を選びなおす（どこから呼ばれるかは、BAdI の説明と KBA で確かめる）。', '設定の行が要るものは、設定を足す。'],
   k='k2', cards=['badi', 'keyext'], why=[], src=['k32_gr4xy', 'k32_ivmap2', 'k32_apocbil']),
 dict(id='t_badiwarn', g='開発・拡張', title='保存の前のチェックの BAdI で、警告が出ない', msg='', en='', type='動き', who=['dev', 'app'],
   cause=['SD_SLS_CHECK_BEFORE_SAVE では、メッセージのタイプ W（警告）と I（情報）が出ないことがある。完了している受注では、警告が出ない。'],
   check=['BAdI で出しているメッセージのタイプ', '受注が未完了か完了か'],
   fix=['保存を止めたいときは、E（エラー）を出す。', '保存を止めずに知らせたいときは、別の方法を業務の担当者と相談する。'],
   k='k1', cards=['so', 'badi'], why=[], src=['k32_sdsave', 'k33_sdwarn']),
 dict(id='t_bapinocommit', g='開発・拡張', title='BAPI がエラーを返さないのに、伝票ができていない', msg='', en='', type='動き', who=['dev'],
   cause=['BAPI は、自分ではコミットしないものが多い。BAPI_TRANSACTION_COMMIT を呼んでいない。'],
   check=['RETURN のパラメータに、エラー（E・A）がないか', 'BAPI のあとに BAPI_TRANSACTION_COMMIT を呼んでいるか'],
   fix=['RETURN にエラーがなければ BAPI_TRANSACTION_COMMIT（すぐに続けて使うなら WAIT をつける）、エラーなら BAPI_TRANSACTION_ROLLBACK を呼ぶ。'],
   k='k1', cards=['rfc'], why=[], src=['h32_bapinocommit', 'c32_commitwait']),
 dict(id='t_atcapi', g='開発・拡張', title='ATC で「Usage of APIs」の警告やエラーがたくさん出た', msg='', en='', type='ATC', who=['dev'],
   cause=['SAP のテーブルやビューを直接読んでいる（警告）・書いている（エラー）。', '分類のない内部のオブジェクトを使っている（警告）、API ではないもの（noAPI）を使っている（エラー）。'],
   check=['指摘ごとのメッセージと、出ている後継', 'この「開発」の索引で、使っているオブジェクトの状態と後継'],
   fix=['まず書きこみのエラーから、後継の CDS ビューや BAPI に置きかえる。SELECT はクイックフィックスで置きかえられることがある。', '古いコードが多いときは、ベースラインを作り、新しい開発から守る。'],
   k='k1', cards=['ccl', 'cds'], why=[], src=['c31_atc']),
 dict(id='t_atcblock', g='開発・拡張', title='移送をリリースしようとしたら、ATC の指摘で止まった', msg='', en='', type='ATC', who=['dev', 'basis'],
   cause=['開発システムで、優先度1・2の指摘があると移送をリリースできないように設定されている。'],
   check=['ATC の結果で、優先度1・2の指摘', 'その指摘が、今回の変更で入ったものか'],
   fix=['直せるものは直す。', 'どうしても内部のオブジェクトが要るときは、理由をそえて免除（exemption）を申請し、承認を受ける。'],
   k='k2', cards=['ccl', 'trreq'], why=[], src=['c31_atc']),
 dict(id='t_cloudsyntax', g='開発・拡張', title='ABAP Cloud で、SAP のテーブルや CDS ビューを使うと構文エラーになる', msg='', en='', type='構文チェック', who=['dev'],
   cause=['ABAP Cloud では、リリースされた API しか使えない。構文チェックで止まる。'],
   check=['この「開発」の索引で、使いたいオブジェクトの状態と後継', 'リリースされた後継がないか'],
   fix=['リリースされた後継（CDS ビュー・RAP BO・クラス）を使う。', '後継がないときは、transactional-consistent の Classic API を包むラッパーを作り、ABAP Cloud 向けにリリースして使う（レベル B）。'],
   k='k1', cards=['keyext', 'ccl'], why=[], src=['x13_ccatc', 'c31_classic', 'x13_ccl']),
 dict(id='t_ediconf', g='開発・拡張', title='EDI で受けた発注確認の数量が、仕入先の確認より少ない', msg='', en='', type='IDoc', who=['app'],
   cause=['分けて届いた確認をあとから受けとると、それまでの確認はすべて消え、新しい確認だけが残る。'],
   check=['発注の明細の確認の一覧（EDI で受けたものは作成の印が 3）', '仕入先が、確認ずみの分もふくめて送っているか'],
   fix=['仕入先に、毎回すべての確認（前の分もふくめて）を送ってもらう。'],
   k='k1', cards=['po', 'inbdlv', 'idoc'], why=[], src=['h33_mmconf']),
 dict(id='t_ediinv', g='開発・拡張', title='EDI の請求書の IDoc が、転記されない', msg='IDoc のエラーのステータス', en='', type='IDoc', who=['app'],
   cause=['EDI の請求書でできないこと（追加の請求、計画した付随費用、発注とちがう単位、ブロックされた発注明細）をふくんでいる。', '会社コード・税コード・プログラムのパラメータの設定が足りない。'],
   check=['WE02 で IDoc のステータスのメッセージ', '請求書照合の EDI の設定（会社コード・税コード・プログラムのパラメータ）'],
   fix=['設定を直してから IDoc を処理しなおすか、正しい内容で送りなおしてもらう。', 'EDI でできない種類の請求書は、手で入れる。'],
   k='k1', cards=['iv', 'idoc'], why=[], src=['h33_mmiv']),
 dict(id='t_bpidoc', g='開発・拡張', title='DEBMAS・CREMAS の IDoc で、ビジネスパートナがうまくできない', msg='CVI_MAPPING011 など', en='Customer number is not the same as the business partner number', type='IDoc', who=['app'],
   cause=['S/4HANA では、受けとった IDoc から BP ができ、CVI で得意先・仕入先ができる。BP のグループと番号範囲、CVI の設定が合っていない。'],
   check=['IDoc のステータスのメッセージ（CVI_MAPPING011 など）', 'BP のグループの番号範囲（内部・外部）と、得意先・仕入先の番号範囲', 'BP のロールができているか'],
   fix=['番号範囲と BP のグループ、CVI の設定を合わせてから、IDoc を処理しなおす。'],
   k='k2', cards=['bp', 'cvi', 'idoc'], why=[], src=['k33_bpnum', 'k33_bprole']),
 dict(id='t_matmasnochg', g='開発・拡張', title='品目を変えたのに、MATMAS の IDoc が送られない', msg='', en='', type='IDoc', who=['app', 'basis'],
   cause=['変更ポインタが、メッセージタイプごと（BD50）か全体（BD61）で有効になっていない。', '変えた項目が、変更を見る項目（BD52）に入っていない。', '配布モデル（BD64）に受け手がない。BD21 のジョブが動いていない。'],
   check=['BD50・BD61・BD52 の設定', 'BD64 の配布モデル', 'BD21（RBDMIDOC）のジョブ'],
   fix=['設定を足してから、BD21 で IDoc を作る。すぐに送るなら BD10 で送る。'],
   k='k2', cards=['mat', 'idoc'], why=[], src=['h33_chgptr', 'k33_matcp', 'k33_matbd21', 'k33_matmodel']),
]

MCQ33 = [
 dict(id='m33_apiclassic', q='ATC の「Usage of APIs」のチェックで、Classic API を使うと？', a=['情報として出る', '警告として出る', 'エラーとして出る', '何も出ない'], exp='リリース済みは指摘なし、Classic API は情報、分類のない内部のものは警告、noAPI はエラー。', card='ccl', src=['c31_atc']),
 dict(id='m33_apiwrite', q='「Usage of APIs」のチェックで、SAP のテーブルに書きこむと？', a=['エラーとして出る', '警告として出る', '情報として出る', '何も出ない'], exp='テーブル・ビュー・プログラムは API ではない。読むと警告、書くとエラー。', card='ccl', src=['c31_atc']),
 dict(id='m33_ccdev', q='チェックの設定 ABAP_CLEAN_CORE_DEVELOPMENT を使えるのは？', a=['SAP BTP の ATC と、S/4HANA 2025 FPS01 から', 'S/4HANA 2020 から', 'ECC から', 'Public（SAP Cloud ERP）だけ'], exp='2023 と 2025 FPS00 では、ABAP_CLOUD_DEVELOPMENT_DEFAULT をコピーしてクリーンコアのチェックを足す。', card='ccl', src=['c31_atc', 'x13_ccl']),
 dict(id='m33_cc2023', q='S/4HANA 2023 で、クリーンコアの新しい ATC のチェックを使うには？', a=['SAP Note 3565942 を入れる', '何もしなくても使える', '2025 に上げるしかない', 'SAP BTP では使えない'], exp='2023 では SAP Note 3565942 を入れる。チェックの修正は SAP Note 3627152 で受けとる。', card='ccl', src=['c31_atc']),
 dict(id='m33_block', q='開発システムの ATC で、移送をブロックすることが勧められている指摘は？', a=['優先度1と2', '優先度1だけ', '優先度3もふくめてすべて', 'ブロックはしない'], exp='優先度1と2の指摘で、移送のタスクと移送依頼をブロックする。', card='ccl', src=['c31_atc']),
 dict(id='m33_levelb', q='クリーンコアのレベル B になるのは？', a=['Classic API を包むラッパー', 'リリースされた API だけを使う ABAP Cloud', '暗黙の拡張', 'SAP のテーブルへの書きこみ'], exp='Classic API とそのラッパーは B。リリースされたものだけなら A、暗黙の拡張や書きこみは D。', card='ccl', src=['x13_ccl']),
 dict(id='m33_exempt', q='Classic API が使えない古いコードで、内部のオブジェクトを使うときは？', a=['ATC の免除で管理し、理由を残す', '指摘を気にせず、そのまま使う', 'SAP の標準を修正する', 'ATC を止める'], exp='内部のオブジェクトはレベル C。ATC の免除（exemption）で管理する。', card='ccl', src=['c31_atc']),
 dict(id='m33_qfix', q='「Usage of APIs」のクイックフィックスが出るのは？', a=['後継の CDS ビューがあり、使う項目がすべて対応するとき', 'どんな SELECT でも', 'テーブルへの書きこみだけ', 'Public だけ'], exp='SAP の標準のテーブルへの SELECT を、後継の CDS ビューに置きかえる。後継があり、項目がすべて対応するときだけ。', card='cds', src=['c31_atc']),
 dict(id='m33_kufield', q='キーユーザーの拡張で、標準の伝票に項目を足すアプリは？', a=['Custom Fields and Logic', 'Custom Business Objects', 'Maintain Form Templates', 'Custom Analytical Queries'], exp='Custom Fields and Logic は、テーブルだけでなく、関わる CDS ビューと OData サービスまで広げる。', card='keyext', src=['l33_ext']),
 dict(id='m33_kuall', q='キーユーザーの拡張の道具を使える導入形態は？', a=['オンプレミスをふくむすべて', 'Public だけ', 'Private だけ', 'オンプレミスだけ'], exp='道具はどれも Fiori アプリで、すべての導入形態で使える。', card='keyext', src=['l33_ku']),
 dict(id='m33_ediconv', q='EDIFACT などの EDI の標準と IDoc の間の変換は、だれがする？', a=['外の EDI のしくみ（サブシステム）', 'SAP の標準の機能', 'ABAP の BAdI がかならずする', 'IDoc の表示（WE02）'], exp='SAP は EDI の変換のしくみを用意していない。外の EDI のしくみが変換する。', card='idoc', src=['h33_sdedi', 'h33_aleedi']),
 dict(id='m33_sdorders', q='買い手の発注を IDoc で受けて、受注を作るメッセージタイプは？', a=['ORDERS', 'ORDRSP', 'INVOIC', 'DESADV'], exp='ORDERS で受注ができ、ORDRSP で確認を返す。出荷通知を送り、INVOIC で請求書を送る。', card='so', src=['h33_sdidoc']),
 dict(id='m33_asn', q='販売で、出庫を転記すると自動で買い手に送られる IDoc は？', a=['出荷通知', '受注の確認', '請求書', '発注'], exp='出荷伝票・ピッキング・出庫の転記のあと、出荷通知（ASN）が送られる。', card='pgi', src=['h33_sdidoc']),
 dict(id='m33_partconf', q='EDI で、分けて届いた発注確認をあとから受けとると？', a=['それまでの確認は消え、新しい確認だけになる', '前の確認に足される', '2つめの確認は捨てられる', 'かならずエラーになる'], exp='新しい確認で、手で入れたものも EDI のものも置きかわる。仕入先には、確認ずみの分もふくめて毎回送ってもらう。', card='inbdlv', src=['h33_mmconf']),
 dict(id='m33_ediinv', q='EDI の請求書（INVOIC）では、できないものは？', a=['計画した付随費用の決済', '発注を参照した請求書の転記', '差異のある請求書の保存', '税コードの割り当て'], exp='EDI では、追加の請求・計画した付随費用・発注とちがう単位・ブロックされた発注明細はできない。', card='iv', src=['h33_mmiv']),
 dict(id='m33_bd21', q='変えた品目だけを MATMAS で送るとき、変更ポインタから IDoc を作るのは？', a=['BD21', 'BD87', 'WE20', 'SM59'], exp='変更ポインタを有効にし（BD50・BD61）、項目を決め（BD52）、BD21 で IDoc を作る。', card='mat', src=['k33_matcp', 'h33_chgptr']),
 dict(id='m33_delins', q='EDI の納入日程（DELINS）で、販売の日程契約が見つからないときは？', a=['担当者にメールが届く', 'IDoc が消える', '新しい日程契約が自動でできる', '受注に変わる'], exp='担当者が VA32 でさがして直すか、IDoc を手で処理するか、日程契約を作る。', card='naiji', src=['h33_delins']),
 dict(id='m33_bpidoc', q='S/4HANA で DEBMAS の IDoc を受けとると、先にできるのは？', a=['ビジネスパートナ（BP）', '得意先のテーブル KNA1 だけ', '受注', '請求伝票'], exp='受けとった IDoc から BP ができ、CVI で得意先ができる。', card='cvi', src=['k33_bprole', 'k33_bpnum']),
]

# SAP for Me で確かめる（公開の KBA。題名は作成者が短くしたもの）
NT33 = {
  '3769935': ['kba', '入庫のチェックの BAdI：MMIM_GR4XY_CHECK_DATA は入庫の Fiori アプリからだけ呼ばれ、MIGO からは呼ばれない', 'Cloud Public Edition の例'],
  '3731107': ['kba', 'BAdI LOG_EDI_MM_INVOICE_CE_MAP は SOAP の InvoiceRequest_In にだけ結びつき、ほかの API では呼ばれない', 'Cloud Public Edition の例'],
  '3482444': ['kba', '請求伝票の出力で、メールの受取人をカスタムロジック（APOC_ADD_EMAIL_RECIPIENTS）で足す設定', 'Cloud Public Edition の例'],
  '3509178': ['kba', 'SD_SLS_CHECK_BEFORE_SAVE の警告は、未完了の受注でしか出ない。保存を止めるならエラー（E）', 'Cloud Public Edition の例'],
  '2820950': ['kba', 'SD_SLS_CHECK_BEFORE_SAVE で、メッセージのタイプ W と I が出ない', ''],
  '3645652': ['kba', 'DEBMAS・CREMAS で BP を作るときの CVI_MAPPING011（得意先の番号と BP の番号がちがう）', ''],
  '2969278': ['kba', 'CREMAS・DEBMAS の IDoc から、BP のロールが作られない', ''],
  '3355391': ['kba', '品目マスタの変更ポインタの FAQ（BD50・BD52・BD61・BD21）', ''],
  '3727479': ['kba', 'BD21 で、MATMAS の IDoc ができない（変更ポインタ）', ''],
  '3602419': ['kba', '配布モデルがなく、MATMAS の通信の IDoc ができない', ''],
}
NTSRC33 = {'3769935': 'k32_gr4xy', '3731107': 'k32_ivmap2', '3482444': 'k32_apocbil', '3509178': 'k32_sdsave', '2820950': 'k33_sdwarn', '3645652': 'k33_bpnum', '2969278': 'k33_bprole', '3355391': 'k33_matcp', '3727479': 'k33_matbd21', '3602419': 'k33_matmodel'}
NREF33 = {'t_badinocall': ['3769935', '3731107', '3482444'], 't_badiwarn': ['3509178', '2820950'], 't_bpidoc': ['3645652', '2969278'], 't_matmasnochg': ['3355391', '3727479', '3602419']}
TGROUPS33 = [['開発・拡張', list(NT33)]]
