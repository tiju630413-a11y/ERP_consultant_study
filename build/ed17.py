# 第16段：提供形態のちがいの追加と、「2027年から」のページ
from ed16 import E

ED17 = {
 'mig': E([['op', 'k1', 'Migrate Your Data のアプリで使う。ステージングテーブルを使う方法と、SAP のシステムから直接移す方法がある。'],
           ['pc', 'k1', 'オンプレミスと同じ Migration Cockpit。Private の講座でも、ステージングテーブルを使う方法と、SAP ERP から直接移す方法が説明されている。'],
           ['pub', 'k1', 'Public でも使えるが、使える移行オブジェクトは環境でちがう。テンプレートにデータを入れて取りこみ、ステージングテーブルを準備して移す。']], ['x6_mig2', 'l17_migc', 'l17_migpc', 'l17_migpub']),
 'it_acl': E([['op', 'k1', 'ロール保守（PFCG）でロールを作り、権限オブジェクトの値で、何をしてよいかを決める。'],
              ['pc', 'k2', 'オンプレミスと同じ PFCG のロール。権限の中身を作って管理するのは、ふつうお客さまの受け持ち（R&R の資料で確かめる）。'],
              ['pub', 'k1', 'ビジネスロールとビジネスカタログで、使えるアプリを決め、制限で見られるデータを絞る。']], ['l_auth', 'g16_rr', 'l17_brole', 'l17_brole2']),
 'fe_auth': E([['op', 'k1', 'SU01 でユーザーを作り、ログオンのときに認証する。SSO は Secure Login などで、Kerberos・X.509 証明書・SAML 2.0 に対応する。'],
               ['pc', 'k3', 'オンプレミスと同じ AS ABAP の認証。会社の認証の基盤とどうつなぐかを、SAP との分担もふくめて決める（作成者の説明）。'],
               ['pub', 'k1', 'どれも SAP Cloud Identity Services の Identity Authentication を ID プロバイダとして使う。会社の ID プロバイダに認証を任せることもできる。']], ['x7_su01', 'x8_sso', 'l17_pubiam', 's17_cisproxy']),
 'calm': E([['op', 'k1', 'SAP Solution Manager 7.2（通常の保守は2027年末まで）か SAP Cloud ALM。SAP は、2027年末までに Cloud ALM へ移ることを勧めている。'],
            ['pc', 'k1', 'SAP Cloud ALM は、クラウドの版の Enterprise Support にふくまれる。'],
            ['pub', 'k1', 'SAP Cloud ALM。Public の更新の前と後の作業をまとめたロードマップがある。']], ['x13_solman', 'x13_calm', 'x13_almfaq', 'l17_tool', 'l16_pubalm']),
}

# 「2027年から」のページ
Y27 = dict(
  lead='2027年末に、ECC（SAP Business Suite 7）と、その土台の SAP NetWeaver 7.5 の通常の保守が終わります。これから数年の SAP の仕事は、移行と、クラウド・データ・AI の活用が中心になります。日付と、職種ごとに身につけたいことをまとめました。',
  # [年, 説明, カード, 確度, 出典]
  ev=[['2025', '多くの互換性パック（S/4HANA の中の古い機能）の使う権利が、12月31日で終わった。', 'cpack', 'k1', ['n17_cp', 'c17_cp']],
      ['2026', 'オンプレミスの互換性パックの、最後の移行の期間が5月末で終わった。', 'cpack', 'k1', ['n17_cp']],
      ['2027', 'SAP Business Suite 7（ECC など）と SAP NetWeaver 7.5 の通常の保守が、12月31日で終わる。PI/PO 7.5・BW 7.5・SAP Solution Manager 7.2 もふくむ。', 'maint', 'k1', ['n17_maint', 'c17_nw75', 'x13_solman']],
      ['2030', '延長の保守が12月31日で終わる。AS Java 7.5 の Java の支援の取り決めや、他社のデータベースの支援の取り決めも終わる。オンプレミスの CS・LE-TRA・PP-PI の互換性パックの使う権利も、このときまで（Private の契約の期間は SAP Note 2269324 で確かめる）。', 'maint', 'k1', ['n17_2030', 'x8_2030', 'c17_cp', 'c17_cp2']],
      ['2031', 'ECC はカスタマー固有の保守になる。2031〜2033年は、条件つきの Transition Option for SAP ERP がある。', 'maint', 'k1', ['x8_trop', 'x8_2030']],
      ['2040', 'SAP は、S/4HANA の版を少なくとも2040年まで保守すると約束している。BW/4HANA も少なくとも2040年まで。', 'release', 'k1', ['x8_bs7', 'c17_nw75']]],
  evnote='日付は SAP の発表です。延長の保守やクラウドの契約の扱いは、契約ごとに確かめてください。',
  # これからふえる仕事 [説明, カード]
  jobs=[['ECC から S/4HANA への移行（2027年末と2030年末をにらんだ計画）', 'maint'], ['PI/PO から Integration Suite への連携の移行', 'pipo'],
        ['互換性パックの機能から、新しい機能への切りかえ', 'cpack'], ['Public Edition の導入（標準に合わせる進め方）', 'fts'],
        ['クリーンコアに合わせた拡張の作り直し', 'ccl'], ['データと AI の活用（データの準備と、使ってよい範囲の決まり）', 'aif'],
        ['ID と認証のクラウド化（入社・退社の処理をふくむ）', 'cis'], ['デジタルインボイス（Peppol）への対応', 'peppol']],
  # 職種ごとに身につけたいこと（作成者の整理）
  roles=[dict(r='業務のコンサル（各モジュール）', items=[['Public の導入：スコープ項目・CBC・Fit-to-Standard', ['cbc', 'fts', 'bestp']], ['ECC からの移行：変わったことの一覧と互換性パック', ['simpl', 'cpack', 'conv']],
                                                     ['業務の事実を集める道具（Signavio など）', ['btmtool']], ['データと AI を業務に使う', ['bdc', 'joule', 'jagent']], ['日本の制度：インボイスとデジタルインボイス', ['law_inv', 'peppol']]]),
         dict(r='開発（プログラマ）', items=[['クリーンコアと ABAP Cloud', ['ccl', 'keyext', 'rap']], ['BTP での開発（CAP・SAP Build）', ['btpdev', 'btp']],
                                              ['連携の作り直し（API・Integration Suite）', ['isuite', 'pipo', 'odata']], ['AI を使った開発と、答えの確かめ方', ['aif', 'joulecons']]]),
         dict(r='ベイシス', items=[['RISE の分担と、クラウドの版の更新', ['riserr', 'rise', 'release']], ['通信の取り決めと技術用のユーザー', ['commarr', 'usertype']],
                                    ['ID と権限のクラウド化', ['cis', 'pubiam']], ['Solution Manager から Cloud ALM へ', ['calm']]]),
         dict(r='インフラ', items=[['Cloud Connector と社内のネットワーク', ['ccon', 'btp']], ['会社の ID の基盤とのつなぎ込み', ['cis', 'fe_auth']], ['基盤の分担（ハイパースケーラー・RISE）', ['riserr', 'fe_cloud']]]),
         dict(r='営業・PM', items=[['提供形態のちがいと、RISE の中身', ['edition', 'rise']], ['保守の期限から逆算した移行の計画', ['maint', 'cpack', 'pipo']], ['SAP Business Suite の2つの意味', ['bsuite']]])],
  rolenote='職種ごとの項目は、作成者の整理です。会社や案件で、受け持ちは変わります。',
)
