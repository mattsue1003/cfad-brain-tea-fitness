# 2020 年後實證＋迷思破解 新增頁（apply_imgs.py 匯入）
def card(c, t, d, fs=26):
    return f'<div class="card top" style="--c:{c};--fs:{fs}px"><div class="t">{t}</div><div class="d">{d}</div></div>'
R, B, Y, P = 'var(--rose)', 'var(--cobalt)', '#c98a12', '#8a7bb8'
def slide(title, kick, h2, body, src='', lead='', cls='slide'):
    lp = f'\n  <p class="lead" style="font-size:28px;color:var(--ink)">{lead}</p>' if lead else ''
    sp = f'\n  <p class="src">{src}</p>' if src else ''
    return f'<section class="{cls}" data-title="{title}">\n  <div class="kick">{kick}</div>\n  <h2>{h2}</h2>\n  {body}{lp}{sp}\n</section>\n'
RESEARCH = [
slide('新研究 1：怎麼動最顧大腦', '2020 年後的新研究｜1', '怎麼動，<em>最顧大腦？</em>',
 '<div class="g3">' + card(R, '每週 150–300 分鐘', '中等強度：微喘、還能說話<br>平衡＋肌力，每週 3 天<br><b>做一點，也比不做好</b>')
 + card(B, '每天多走一點', '約 <b>3,800 步</b>：失智風險少約 1/4<br>約 <b>9,800 步</b>：少約一半<br>走快一點，關聯更強')
 + card(Y, '邊動邊動腦，效果最好', '運動＋認知<b>同時做</b><br>比只做運動更顧腦<br>（41 個試驗）') + '</div>',
 'Bull 等，2020，Br J Sports Med（WHO 指引）；del Pozo Cruz 等，2022，JAMA Neurol（世代研究，屬關聯）；Gavelin 等，2021，Ageing Res Rev。'),
slide('新研究 2：肌力、輕度、有人帶', '2020 年後的新研究｜2', '肌力、輕鬆動、有人帶，<em>都很重要</em>',
 '<div class="g3">' + card(R, '肌力訓練最有效', '44 個試驗裡<br><b>阻力訓練</b>對認知效果最好<br>比建議量少，也有幫助')
 + card(B, '輕鬆動也有效', '匯整 133 篇回顧<br><b>低到中強度</b>效果不輸<br>不用拚到上氣不接下氣')
 + card(Y, '有人帶、有計畫更好', '2,111 位長者做兩年<br><b>有人帶</b>的組<br>認知進步比自己來的多') + '</div>',
 'Gallardo-Gómez 等，2022，Ageing Res Rev；Singh 等，2025，Br J Sports Med；Baker 等，2025，JAMA（US POINTER）。'),
slide('生活中怎麼做', '把研究帶回家', '生活裡，<em>處處是體智活動</em>',
 '<div class="g4">' + card(R, '做家事', '常做家事的人<br>失智風險少約 <b>2 成</b><br>掃地、晾衣、煮飯都算', 24)
 + card(B, '跳舞', '記舞步＋動身體<br>認知分數平均<br>多約 <b>1.6 分</b>', 24)
 + card(Y, '太極拳', '輕度認知障礙也有效<br>累積練超過<br><b>1,500 分鐘</b>更好', 24)
 + card(P, '快走＋聊天', '邊走邊數數、接龍<br>說說路上看到什麼<br>就是<b>邊動邊動腦</b>', 24) + '</div>',
 'Zhu 等，2022，Neurology（50 萬人世代研究）；Hewston 等，2021，Age Ageing；Chen 等，2024，Aging Ment Health。快走＋聊天：依「邊動邊動腦」原理的建議。'),
slide('已經失智，運動還有用嗎', '給已經失智的長輩', '已經失智，運動還有用嗎？<em>有！</em>',
 '<div class="g4">' + card(R, '認知＋自理', '多元運動<br>整體認知、<b>日常生活能力</b><br>都會進步', 24)
 + card(B, '做多少', '每週 <b>3–4 次</b><br>每次 30–45 分鐘<br>持續 12 週以上', 24)
 + card(Y, '情緒和行為', '運動＋常規照護<br>對躁動、焦慮等症狀<br><b>排名第一</b>（43 個試驗）', 24)
 + card(P, '跌倒', '平衡變好、<b>比較不怕跌</b><br>跌倒次數能不能減少<br>研究還不一致', 24) + '</div>',
 'Yan 等，2023，Arch Phys Med Rehabil；Zhou 等，2022，Int J Environ Res Public Health（阿茲海默症）；Yin 等，2024，Int J Ment Health Nurs；Racey 等，2021，BMC Geriatr。'),
slide('陪失智長輩運動：五個小撇步', '家人帶著做', '陪失智長輩運動：<em>五個小撇步</em>',
 '<div class="g5">' + card(R, '有人陪', '在旁邊<br>一起做<br>不只是看', 26)
 + card(B, '簡單重複', '同一套動作<br>每天做<br>一樣的', 26)
 + card(Y, '坐著也行', '椅子靠牆<br>有扶手<br>更安心', 26)
 + card(P, '配老歌', '熟悉的音樂<br>帶出節奏<br>和心情', 26)
 + card('var(--cobalt2)', '一次一個', '先示範<br>再說口令<br>一次一步', 26) + '</div>',
 '臨床帶領經驗整理，不是研究結論。', '做錯沒關係，笑一笑再來；累了就休息，明天再做。'),
]
def qc(q, a):
    return f'<div class="qc myth"><div class="q">{q}</div><div class="a">{a}</div><button class="btn alt" data-qa>看答案</button></div>'
MYTHS = [
slide('迷思破解 1', '迷思破解｜先舉手：○ 還是 ✗？', '這些說法，<em>對不對？</em>',
 '<div class="qz two" style="grid-template-columns:repeat(2,1fr);grid-template-rows:1fr 1fr;--qf:44px;--qa:30px">'
 + qc('年紀大了，不能做重量訓練。', '✗ 錯！重量訓練能改善長輩的認知，認知退化的長輩也有效。')
 + qc('玩大腦訓練 App，就能預防失智。', '✗ 錯！剛練完會小進步，但一年後就看不到效果。')
 + qc('一定要走到一萬步才有用。', '✗ 錯！每天約 3,800 步，失智風險就少約 1/4。')
 + qc('運動要一次做滿 30 分鐘才算。', '✗ 錯！做一點也比不做好，分段累積就算。') + '</div>',
 'Coelho-Junior 等，2022，Aging Ment Health；Gates 等，2020，Cochrane；del Pozo Cruz 等，2022，JAMA Neurol；Bull 等，2020，Br J Sports Med（WHO）。', cls='slide blue'),
slide('迷思破解 2', '迷思破解｜先舉手：○ 還是 ✗？', '再來三題，<em>對不對？</em>',
 '<div class="qz" style="--qf:52px;--qa:36px">'
 + qc('慢跑一定會傷膝蓋。', '✗ 不一定！跑完軟骨變化小而短暫；膝蓋已經痛，先問醫師。')
 + qc('失智了，最好少動，免得跌倒。', '✗ 錯！運動讓平衡變好、自理進步；有人陪著做就好。')
 + qc('做家事、跳舞，也算在顧大腦。', '○ 對！常做家事的人失智風險較低，跳舞也能提升認知。') + '</div>',
 'Coburn 等，2023，Osteoarthritis Cartilage（證據有限、非長者研究）；Yan 等，2023；Racey 等，2021；Zhu 等，2022；Hewston 等，2021。', cls='slide blue'),
]
