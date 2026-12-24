# SAP の基礎・ECC と S/4HANA・IT の基礎のクイズ（a[0] が正解）
ORDER8 = [
 dict(id='o_hist', title='SAP の製品の順番', items=['R/2', 'R/3', 'SAP HANA', 'SAP S/4HANA'], card='sapco', src=['x8_hist']),
 dict(id='o_conv', title='システムコンバージョンの順番', items=['SAP Readiness Check で調べる', 'Maintenance Planner で計画する', 'SI チェックと準備', 'SUM で変換する', 'カスタムコードを直す・テストする'], card='conv', src=['x8_convl', 'x8_rc']),
 dict(id='o_net', title='TCP/IP の段（上から下へ）', items=['アプリケーション層', 'トランスポート層', 'インターネット層', 'ネットワークインタフェース層'], card='fe_net', src=['x8_fe']),
]
MCQ8 = [
 dict(id='m_sap', q='SAP を始めたのは？', a=['IBM をやめた5人', 'アメリカの大学の研究室', '日本の商社', 'ドイツの銀行'], exp='1972年に、IBM をやめた5人が始めた。', card='sapco', src=['x8_hist']),
 dict(id='m_s4', q='「SAP S/4HANA」の名前の意味は？', a=['SAP Business Suite 4 SAP HANA', 'SAP Server for HANA', 'SAP Simple 4 Hardware', 'SAP Solution 4 Analytics'], exp='SAP Business Suite 4 SAP HANA の略で、SAP ECC を置きかえる次の世代。', card='s4', src=['x8_s4ov']),
 dict(id='m_pub', q='SAP S/4HANA Cloud Public Edition について正しいのは？', a=['複数の会社で共有し、年2回の更新を SAP が入れる', 'ライセンスを買い切って、自分で動かす', '1社専用で、7年に1回だけ更新する', 'SAP HANA 以外のデータベースを選べる'], exp='Public Edition はマルチテナントで、2月と8月の年2回、SAP が自動で更新する。', card='edition', src=['x8_s4dep']),
 dict(id='m_rel', q='SAP S/4HANA（オンプレミス）の 2023 からの版の出し方は？', a=['2年ごとに新しい版、それぞれ7年のメインストリーム保守', '毎年新しい版、それぞれ5年の保守', '版は出ず、毎月自動で更新', '10年ごとに新しい版'], exp='2023 から2年ごとのリリースになり、メインストリーム保守は5年から7年になった。', card='release', src=['x8_rel2']),
 dict(id='m_ecc27', q='SAP ERP 6.0（ECC）のメインストリーム保守が終わるのは？', a=['2027年12月31日', '2025年12月31日', '2030年12月31日', '2040年12月31日'], exp='メインストリーム保守は2027年末まで、延長保守は2030年末まで。', card='maint', src=['x8_bs7']),
 dict(id='m_db', q='SAP S/4HANA が動くデータベースは？', a=['SAP HANA だけ', 'どのデータベースでもよい', 'SAP HANA と、その年に選んだ1つ', 'データベースは使わない'], exp='S/4HANA は SAP HANA だけで動く。ほかのデータベースの ECC は、SUM が変換のときに SAP HANA へ移す。', card='s4', src=['x8_sum']),
 dict(id='m_uni', q='Unicode でない ECC を S/4HANA に変換したい。正しいのは？', a=['先に Unicode に変換し、そのあと S/4HANA に変換する', '変換のときに同時に Unicode にできる', 'Unicode にしなくてよい', 'S/4HANA は Unicode を使わない'], exp='S/4HANA は Unicode だけ。Unicode への変換と S/4HANA への変換は同時にできない。', card='fe_char', src=['x8_sum', 'x8_conv']),
 dict(id='m_xd01', q='S/4HANA で、得意先のマスタを作る入口は？', a=['BP（ビジネスパートナ）', 'XD01', 'MM01', 'ME21N'], exp='得意先・仕入先の古い画面は使えず、BP のトランザクションに切りかわる。', card='cvi', src=['x8_simpl', 'x8_bpl'], code=True),
 dict(id='m_ml', q='S/4HANA の在庫の評価で、必ず使うものは？', a=['品目元帳（Material Ledger）', '従来の MRP', 'LIS', 'FI-AR-CR'], exp='品目元帳が在庫の評価の土台で、必須になった。', card='mledger', src=['x8_ml']),
 dict(id='m_cr', q='ECC の FI-AR-CR の与信管理は、S/4HANA では何になった？', a=['SAP Credit Management（FIN-FSCM-CR）', '与信管理はなくなった', 'MRP Live', 'SAP GUI のお気に入り'], exp='FI-AR-CR は使えず、SAP Credit Management が代わりになる。', card='credit', src=['x8_sic']),
 dict(id='m_si', q='SI チェック（シンプリフィケーションアイテムのチェック）に合格しないと？', a=['SUM の停止の段階に進めない', '画面の色が変わる', 'ライセンスが増える', '何も起きない'], exp='SI チェックは、変わったデータや処理を見つける。合格しないと、SUM はダウンタイムに入れない。', card='conv', src=['x8_convl']),
 dict(id='m_mtbf', q='MTBF が 990時間、MTTR が 10時間のとき、稼働率は？', a=['0.99', '0.90', '0.999', '0.01'], exp='稼働率＝MTBF÷（MTBF＋MTTR）＝990÷1000＝0.99。', card='fe_avail', src=['x8_fe']),
 dict(id='m_lock', q='SAP のロック（SAP ロック）が記録される場所は？', a=['エンキューサーバのメモリのロックテーブル', 'データベースのテーブル', '利用者の PC', 'SAP GUI のお気に入り'], exp='SAP のロックはデータベースには置かれず、エンキューサーバのメモリのロックテーブルにある。SM12 で見られる。', card='fe_lock', src=['x8_lock']),
 dict(id='m_auth', q='「画面を開けない（権限がない）」のは、どちらの問題？', a=['認可', '認証', '暗号化', '文字コード'], exp='本人かどうか（認証）はすんでいる。何をしてよいか（認可）の問題で、ロールの権限を確かめる。', card='fe_auth', src=['x8_fe', 'x7_pfcg']),
 dict(id='m_snc', q='SAP GUI と アプリケーションサーバの通信を守るのは？', a=['SNC（Secure Network Communications）', 'DNS', 'SQL', 'MRP Live'], exp='RFC や SAP GUI の通信のような SAP のプロトコルは SNC で守り、HTTP は TLS（HTTPS）で守る。', card='fe_tls', src=['x8_tls', 'x8_snc']),
 dict(id='m_pitr', q='SAP HANA を「ある時点」にもどすのに必要なものは？', a=['その時点より前のデータのバックアップと、そのあとのログのバックアップ', '最新のデータのバックアップだけ', 'SAP GUI の画面のコピー', '移送依頼'], exp='ポイントインタイムリカバリには、前のデータのバックアップと、そのあとのログのバックアップが要る。', card='fe_backup', src=['x8_bkp']),
 dict(id='m_btp', q='SAP BTP の種類として正しいのは？', a=['PaaS（Platform as a Service）', 'IaaS だけ', 'ERP のオンプレミスの版', 'データベースのバックアップの道具'], exp='SAP BTP はオープンな PaaS で、データ・分析・AI・開発・自動化・統合の機能をまとめる。', card='btp', src=['x8_btp']),
]
PAIRS8 = [
 dict(id='p_ecc', la='SAP ECC', lb='SAP S/4HANA', card='ecc', s=[['SAP HANA 以外のデータベースでも動く', 'a'], ['ユニバーサルジャーナル（ACDOCA）', 'b'], ['得意先・仕入先を BP にまとめる', 'b'], ['メインストリーム保守は2027年末まで', 'a']]),
 dict(id='p_ed', la='Private Edition', lb='Public Edition', card='edition', s=[['1社専用（シングルテナント）', 'a'], ['複数社で共有（マルチテナント）', 'b'], ['年2回の更新を SAP が自動で入れる', 'b'], ['オンプレミスと同じソフトウェア', 'a']]),
 dict(id='p_authn', la='認証', lb='認可', card='fe_auth', s=[['本人かどうかを確かめる', 'a'], ['何をしてよいかを決める', 'b'], ['シングルサインオン', 'a'], ['ロール（PFCG）の権限', 'b']]),
 dict(id='p_avail', la='直列', lb='並列', card='fe_avail', s=[['両方が動かないと使えない', 'a'], ['どちらかが動けば使える', 'b'], ['稼働率は A×B', 'a'], ['稼働率は 1−(1−A)(1−B)', 'b']]),
 dict(id='p_dev', la='ウォーターフォール', lb='アジャイル', card='fe_dev', s=[['要件定義から順に一度ずつ進める', 'a'], ['スプリントで作って確かめるをくり返す', 'b'], ['スクラムが代表', 'b'], ['工程を後もどりしない前提で計画する', 'a']]),
]
WHY8 = [
 dict(id='y_erp', card='it_erp', q='部門ごとのシステムをやめて ERP にまとめるのは、なぜ？', a=['同じことを何度も入れずにすみ、数字がそろうため', 'システムの数を増やすため', '部門の仕事をなくすため', '紙の書類を増やすため'], exp='ERP では、部門の仕事が1つのシステムとデータでつながる。在庫が動くと会計の数字もすぐ変わる。', src=['x8_erp', 'x8_hist72']),
 dict(id='y_tot', card='dmodel', q='S/4HANA で、合計テーブルやインデックステーブルをなくしたのは、なぜ？', a=['明細から直接すばやく集計でき、同じデータを2か所に持たずにすむため', 'データを消しやすくするため', '会計の伝票をなくすため', '画面を古いままにするため'], exp='合計の表は互換性ビューに置きかえられ、明細から読む。同じデータを2か所に持つと、ずれが起きる。', src=['x8_cv1511', 'x7_hana']),
 dict(id='y_cvi', card='cvi', q='S/4HANA で、得意先と仕入先を BP にまとめるのは、なぜ？', a=['同じ相手が得意先でも仕入先でもあるとき、データを1つで持てるため', '得意先の数を減らすため', '仕入先と取引をやめるため', '請求書を送らないため'], exp='1つの BP が、得意先と仕入先の両方のロールを持てる。', src=['x8_bpl']),
 dict(id='y_ha', card='fe_avail', q='SAP HANA でシステムレプリケーションを使うのは、なぜ？', a=['障害のとき、待機の SAP HANA にすばやく切りかえるため', 'データを2倍の速さで集計するため', '権限を減らすため', '画面を見やすくするため'], exp='システムレプリケーションは、待機の2つめの SAP HANA で、とても短い RTO を実現する高可用性のしくみ。', src=['x8_sr']),
]
CASES8 = [
 dict(id='c_cvi', title='移行の会議で「得意先の画面はどうなる？」と聞かれた', card='cvi',
  story='ECC から S/4HANA へのシステムコンバージョンの会議で、販売の担当者から「いつもの XD01 で得意先を作れなくなるの？」と聞かれました。',
  steps=[
   dict(q='S/4HANA で得意先を作る入口は？', a=['BP のトランザクション（古い画面は BP に切りかわる）', 'XD01 のまま変わらない', 'MM01', 'SPRO'],
     exp='S/4HANA では BP が唯一の入口で、XD01 などは BP のトランザクションに切りかわる。', card='cvi', k='k1', src=['x8_simpl']),
   dict(q='変換の前にしておく必要があることは？', a=['すべての得意先と仕入先を BP にしておく（CVI）', '得意先を全部消す', '仕入先の住所を空にする', '何もしなくてよい'],
     exp='システムコンバージョンの前に、すべての得意先と仕入先を BP にしておく。', card='cvi', k='k1', src=['x8_bpconv']),
   dict(q='同じ会社が得意先でも仕入先でもある。S/4HANA ではどう持てる？', a=['1つの BP に、得意先と仕入先の両方のロールを持たせる', '必ず別々の会社として2つ作る', '仕入先としてだけ作る', '持てない'],
     exp='1つの BP が複数のロールを持てる。住所などを2回持たずにすむ。', card='cvi', k='k1', src=['x8_bpl'])]),
 dict(id='c_lock', title='「伝票を変更できない」と言われた', card='fe_lock',
  story='経理の担当者から「この購買発注を変更しようとしたら、ほかのユーザーが処理中だと出て開けない」と連絡がありました。',
  steps=[
   dict(q='まず考えられることは？', a=['ほかの人がその伝票を変更で開いていて、SAP のロックがかかっている', 'データベースがこわれた', 'ライセンスが切れた', '文字コードがちがう'],
     exp='SAP のロックで、同じ伝票を同時に変更できないようにしている。', card='fe_lock', k='k1', src=['x8_lock2']),
   dict(q='ロックの一覧を見るトランザクションは？', a=['SM12', 'SE11', 'SPRO', 'MD01N'],
     exp='SM12 でロックを見て、確かめられる。障害で残ったロックを消すこともできる。', card='fe_lock', k='k1', src=['x8_sm12']),
   dict(q='ロックをかけている人が分かった。まずすることは？', a=['その人に、保存して閉じてもらうよう連絡する', 'すぐに SM12 でロックを消す', 'データベースを再起動する', '伝票を削除する'],
     exp='使っている人がいるのにロックを消すと、変更がぶつかる。まず本人に連絡する。消すのは、障害で残ったときなど（作成者の説明）。', card='fe_lock', k='k3', src=['x8_sm12'])]),
]
