# 第26段：英語の会議・メールの表現（表現は作成者が作った一般的な例。SAP サポートのケースは出典にもとづく）
ENG = [
 dict(g='会議の進行', k='k3', src=['x6_act'], items=[
   ["Let's get started. Today's goal is to agree on the approval steps for purchase orders.", '始めましょう。今日の目的は、購買発注の承認の段階について合意することです。'],
   ['Could we go back to item 3 on the agenda?', '議題の3つ目に戻ってもいいですか。'],
   ["We're running short on time, so let's take this offline.", '時間がないので、この件は会議のあとで別に話しましょう。'],
   ['Let me summarize what we have agreed so far.', 'ここまでに合意したことをまとめます。'],
   ['Who will own this action item, and by when?', 'このアクションの担当はだれで、期限はいつですか。']]),
 dict(g='確かめる・聞く（ヒアリング）', k='k3', src=['x6_explore'], items=[
   ['Just to make sure I understand correctly, you approve every order above one million yen?', '正しく理解しているか確かめたいのですが、100万円をこえる発注はすべて承認するのですね。'],
   ['Could you walk me through the current process, step by step?', '今の業務の流れを、順に説明していただけますか。'],
   ['How often does this happen? How many documents per month?', 'どれくらいの頻度で起きますか。月に何件くらいですか。'],
   ['What happens if the goods arrive damaged?', '品物が壊れて届いたら、どうしますか。'],
   ['Is this a legal requirement or a company rule?', 'これは法令の要件ですか、それとも会社の決まりですか。']]),
 dict(g='Fit-to-Standard と要件', k='k3', src=['x6_explore', 'x6_actstr'], items=[
   ['This requirement can be covered by standard functionality.', 'この要件は、標準の機能でカバーできます。'],
   ['This is a gap. We see three options: adapt the process, change the configuration, or build an extension.', 'これはギャップです。業務を合わせる・設定を変える・拡張を作る、の3つの選択肢があります。'],
   ['Could we adapt the business process instead of building an add-on?', 'アドオンを作るかわりに、業務のほうを合わせられませんか。'],
   ['This is out of scope for this phase. Shall we log it as a change request?', 'これは今回のフェーズの範囲外です。変更要求として記録しましょうか。']]),
 dict(g='課題とリスクの報告', k='k3', src=['x6_cut', 'x6_hyper'], items=[
   ['We have identified a risk that may delay the cutover.', 'カットオーバーを遅らせるかもしれないリスクが見つかりました。'],
   ['The root cause is a missing tolerance key, and the workaround is to block the invoices manually.', '根本の原因は許容範囲のキーがないことで、回避策は請求書を手でブロックすることです。'],
   ['We need a decision by Friday to stay on schedule.', '予定どおり進めるには、金曜までに決定が必要です。'],
   ['I would like to escalate this issue to the steering committee.', 'この課題を、ステアリングコミッティに上げたいと思います。']]),
 dict(g='メール', k='k3', src=['x6_act'], items=[
   ["I'm writing to follow up on the open questions from Tuesday's workshop.", '火曜日のワークショップで残った質問の件で、ご連絡します。'],
   ['Could you please confirm the payment terms by December 10?', '12月10日までに、支払条件をご確認いただけますか。'],
   ['Please find the meeting minutes attached.', '議事録を添付します。'],
   ['Sorry for the late reply.', 'お返事が遅くなり、すみません。'],
   ['Thank you for your patience while we investigate the issue.', '調べているあいだ、お待ちいただきありがとうございます。']]),
 dict(g='SAP サポートのケース', k='k1', src=['l27_case', 'k27_steps', 's27_case'], items=[
   ['Steps to reproduce: 1. Post a goods receipt for PO 4500001234. 2. Post the invoice. 3. Check the payment block.', '再現の手順：1. 発注 4500001234 で入庫する 2. 請求書を転記する 3. 支払ブロックを確かめる'],
   ['Expected result: The invoice is blocked for payment. Actual result: The invoice is not blocked.', '期待する結果：請求書に支払ブロックがかかる。実際の結果：かからない。'],
   ['The issue occurs with PO 4500001234, but not with PO 4500001235.', '発注 4500001234 では起きるが、4500001235 では起きない。'],
   ['Business impact: About 50 invoices per day may be paid incorrectly from the next month-end closing.', '業務への影響：次の月末の締めから、1日に約50件の請求書がまちがって支払われるおそれがある。'],
   ['We have already checked KBA [number], but it did not solve the issue.', 'KBA［番号］は確かめたが、解決しなかった。']]),
]
WORDS = [
 ['sign-off', '承認（正式に「これでよい」と認めること）'], ['go-live', '本番の稼働'], ['cutover', '切り替え（前のシステムから新しいシステムへ）'],
 ['hypercare', '稼働の直後の、手厚い支援の期間'], ['UAT (User Acceptance Test)', '受入テスト（利用者が行うテスト）'], ['defect', '不具合（テストで見つかった欠陥）'],
 ['workaround', '回避策（当面のしのぎ方）'], ['root cause', '根本の原因'], ['action item', '宿題・やること（担当と期限つき）'],
 ['deliverable', '成果物'], ['scope creep', '範囲が少しずつ広がっていくこと'], ['steering committee', 'ステアリングコミッティ（プロジェクトの意思決定の会議）'],
 ['key user', 'キーユーザー（業務の代表の利用者）'], ['fit-gap', 'フィット・ギャップ（標準に合うか合わないか）'], ['change request', '変更要求'],
]
ENGNOTE = '表現は、作成者が作った一般的な例です。社内とお客さまの決まった言い方があれば、そちらを優先してください。「SAP サポートのケース」は、SAP Learning と SAP の公開の KBA の書き方の要点にもとづきます。'
