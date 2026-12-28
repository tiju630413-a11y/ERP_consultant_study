# 第15段：提供形態（オンプレミス・Private・Public）のちがい
# ED16：カードごとのちがい。行は [提供形態, 確度, 説明]。op=オンプレミス、pc=Private（SAP Cloud ERP Private）、pub=Public（SAP Cloud ERP）
EDN = {'op': 'オンプレミス', 'pc': 'Private', 'pub': 'Public'}
EDNOTE = 'Private は SAP S/4HANA Cloud Private Edition（売り方の名前は SAP Cloud ERP Private、RISE with SAP）、Public は SAP S/4HANA Cloud Public Edition（SAP Cloud ERP、GROW with SAP）。くわしい範囲は、契約と SAP の資料で確かめてください。'

def E(rows, src):
    return dict(rows=rows, src=src)

ED16 = {
 'it_env': E([['op', 'k3', 'お客さまが、開発・品質・本番などの構成を決めて用意する（自社か委託先）。'],
              ['pc', 'k1', 'SAP かハイパースケーラーの基盤で、1社専用のシステムとして動く。ソフトウェアはオンプレミスと同じなので、移送の考え方も同じ。'],
              ['pub', 'k1', '2022年9月からの新しいお客さまは、開発・テスト・本番の3つのシステムの構成になる。']], ['l_land', 'x8_s4dep', 'h16_cbc3sl']),
 'gui': E([['op', 'k2', 'SAP GUI for Windows も、Web の画面（Fiori）も使える。'],
           ['pc', 'k2', 'オンプレミスと同じく、SAP GUI も Fiori も使える。'],
           ['pub', 'k1', 'SAP Fiori launchpad から使う。SAP GUI の画面の一部は、SAP GUI for HTML のアプリとして launchpad に出る（例：2502 の Maintain Quota Arrangement、App ID MEQ1）。']], ['h37_guihtml', 'x8_s4dep', 'l_guihtml']),
 'it_tcode': E([['op', 'k2', 'トランザクションコードで SAP GUI の画面を開ける。Fiori のアプリもある。'],
                ['pc', 'k2', 'オンプレミスと同じ。'],
                ['pub', 'k1', 'Fiori launchpad で、アプリ（App ID）をさがして使う。SAP GUI for HTML のアプリにも App ID がある。']], ['h37_guihtml', 'x8_s4dep']),
 'ar_app': E([['op', 'k1', '設定は IMG（SPRO）で行い、移送依頼に記録する。'],
              ['pc', 'k1', 'オンプレミスと同じソフトウェアなので、設定も IMG（SPRO）で行う。'],
              ['pub', 'k1', '新しい導入の設定は SAP Central Business Configuration で行う（以前は Manage Your Solution のアプリ）。']], ['x7_spro', 'x8_s4dep', 'l16_cbc']),
 'ext': E([['op', 'k1', 'キーユーザー・開発者・クラシックの拡張が使える。標準の修正も技術的にはできるが、アップグレードのたびに SPAU の調整が要る。'],
           ['pc', 'k1', 'オンプレミスと同じソフトウェアで、自由度が高い。クリーンコアがすすめられる。'],
           ['pub', 'k1', 'SAP のオブジェクトは修正できない。拡張は SAP のコードと分け、リリースされた API と拡張ポイントだけを使う。']], ['l16_extver', 'x8_s4dep', 'l16_ccpub']),
 'keyext': E([['op', 'k1', 'キーユーザーの拡張も使える（オンプレミスをふくむすべての導入形態）。'],
              ['pc', 'k1', 'オンプレミスと同じ。'],
              ['pub', 'k1', 'キーユーザーの拡張は、開発システムのカスタマイジングのテナントで、Fiori のアプリから行う。']], ['x13_ccl', 'l16_pubext']),
 'modif': E([['op', 'k1', '修正は技術的にはできるが、版を上げるたびに SPAU（Dictionary は SPDD）で調整が要る。'],
             ['pc', 'k1', 'オンプレミスと同じ。'],
             ['pub', 'k1', 'SAP のオブジェクトの修正は許されない。']], ['l16_extver', 'x13_spau', 'l16_ccpub']),
 'ccl': E([['op', 'k2', 'レベル A〜D のどれもありうる。ATC で見分けて、A に近づける。'],
           ['pc', 'k2', 'オンプレミスと同じ。'],
           ['pub', 'k1', 'リリースされた API と拡張ポイントだけを使う。']], ['x13_ccl', 'l16_ccpub']),
 'badi': E([['op', 'k2', '標準の BAdI の実装も、暗黙の拡張もできる（暗黙の拡張はレベル D）。'],
            ['pc', 'k2', 'オンプレミスと同じ。'],
            ['pub', 'k1', '拡張ポイントは、リリースされたものだけを使う。']], ['x13_ccl', 'l16_ccpub']),
 'ar_dev': E([['op', 'k1', 'クラシックの ABAP（SE80）も、ABAP Cloud（ADT）も使える。'],
              ['pc', 'k1', 'オンプレミスと同じ。'],
              ['pub', 'k1', 'リリースされた API と拡張ポイントだけを使う、クラウドの拡張の決まりにしたがう。']], ['x13_ccatc', 'x8_s4dep', 'l16_ccpub']),
 'release': E([['op', 'k1', '2023 から2年ごとの版で、6か月ごとに FPS。新しい版を入れる決まりはない（保守の期間はある）。'],
               ['pc', 'k1', '2年ごとの版・6か月ごとの FPS・7年のメインストリーム保守。少なくとも7年に1回は新しい版に上げる。SPS と FPS の適用は SAP の標準のサービスで、次の大きな版へのアップグレードはふくまれない。'],
               ['pub', 'k1', '年2回（2月と8月）の大きな更新を、SAP がすべてのテナントに自動で入れる。']], ['x8_s4dep', 'l16_pceupd', 'l16_ccpub']),
 'ar_basis': E([['op', 'k3', 'システムと基盤の運用は、お客さま（または、お客さまが頼む会社）が受け持つ。'],
                ['pc', 'k1', 'SAP が、役割と責任分担の資料にある技術の運用の仕事を受け持つ。買っていない仕事や、標準のサービスにふくまれない仕事は、お客さまの受け持ち。'],
                ['pub', 'k1', 'システムの更新は SAP が行う。']], ['g16_rr', 'x8_s4dep']),
 'ar_infra': E([['op', 'k1', 'お客さまが、自社か委託先で動かす（ライセンスは買い切り）。'],
                ['pc', 'k1', 'SAP かハイパースケーラーの基盤で、1社専用（シングルテナント）。サブスクリプション。'],
                ['pub', 'k1', '複数の会社で共有する（マルチテナント）。']], ['x8_s4dep']),
 'fe_cloud': E([['op', 'k1', 'ライセンスを買い切る（パーペチュアル）。'],
                ['pc', 'k1', 'サブスクリプション（RISE with SAP）。'],
                ['pub', 'k1', 'SaaS（GROW with SAP）。']], ['x8_s4dep']),
 's4': E([['op', 'k1', 'Private と同じ機能の範囲（業務の流れ全体と、25をこえる業種）。'],
          ['pc', 'k1', 'オンプレミスと同じ機能の範囲。'],
          ['pub', 'k2', '機能の範囲や、対応する国の版がちがう。']], ['x8_s4dep']),
 'trreq': E([['op', 'k1', '設定とプログラムの変更を移送依頼に記録し、STMS で取り込む。'],
             ['pc', 'k2', 'オンプレミスと同じソフトウェアなので、移送のしくみも同じ。'],
             ['pub', 'k3', '設定は SAP Central Business Configuration、キーユーザーの拡張は決まったアプリで扱う。くわしいやり方は Public の資料で確かめる（作成者の説明）。']], ['l_tr', 'x8_s4dep', 'l16_cbc']),
}

# 比べる表（はじめの一歩）
EDT16 = [
 ['動かす場所と運用', 'お客さま（自社か委託先）', 'SAP かハイパースケーラーの基盤。SAP が運用のサービスと SLA', 'SAP', 'k1', ['x8_s4dep']],
 ['使う会社', '1社', '1社専用（シングルテナント）', '複数の会社で共有（マルチテナント）', 'k1', ['x8_s4dep']],
 ['契約', 'ライセンスを買い切る', 'サブスクリプション（RISE with SAP）', 'SaaS（GROW with SAP）', 'k1', ['x8_s4dep']],
 ['版の更新', '2年ごとの版・6か月ごとの FPS。上げる決まりはない', '2年ごとの版・6か月ごとの FPS。7年に1回は上げる', '年2回（2月と8月）、SAP が自動で入れる', 'k1', ['x8_s4dep', 'l16_ccpub']],
 ['設定', 'IMG（SPRO）', 'IMG（SPRO）', 'SAP Central Business Configuration', 'k1', ['x7_spro', 'l16_cbc']],
 ['拡張', 'キーユーザー・開発者・クラシック。修正も技術的にはできる', 'オンプレミスと同じ（クリーンコアがすすめられる）', '修正はできない。リリースされた API と拡張ポイントだけ', 'k1', ['l16_extver', 'x8_s4dep', 'l16_ccpub']],
 ['画面', 'SAP GUI と Fiori', 'SAP GUI と Fiori', 'Fiori launchpad（一部は SAP GUI for HTML のアプリ）', 'k1', ['h37_guihtml', 'x8_s4dep']],
 ['機能の範囲', 'Private と同じ（25をこえる業種）', 'オンプレミスと同じ', '範囲や国の版がちがう', 'k2', ['x8_s4dep']],
 ['システムの構成', 'お客さまが決める', '1社専用で用意される', '開発・テスト・本番の3つ（2022年9月からの新しいお客さま）', 'k1', ['h16_cbc3sl', 'x8_s4dep']],
 ['売り方の名前', '—', 'SAP Cloud ERP Private（RISE with SAP）', 'SAP Cloud ERP（GROW with SAP）', 'k1', ['x8_s4dep', 'x8_cep']],
]
