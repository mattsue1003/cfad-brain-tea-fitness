# 把 media/ai/<id>.jpg 插圖放進 src.html 對應頁（只做一次；從 src-v4-backup.html 重新套用）
import re, os
SITE = 'https://mattsue1003.github.io/cfad-brain-tea-fitness/'
PDF = 'cfad-brain-tea-fitness.pdf'
s = open('src-v4-backup.html', encoding='utf-8').read()
s = s.replace('let lo=base*0.7','let lo=base*0.5')
s = s.replace('height:50%;background:#8b93a8','height:62%;background:#8b93a8')
s = s.replace('media/book.png" alt="《讓你健康不失智的體智能》書封" style="position:relative;height:700px;max-width:88%;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45));transform:rotate(-3deg)',
              'media/book-cover.jpg" alt="《讓你健康不失智的體智能》書封" class="bookimg" style="position:relative')
s = s.replace('media/book.jpg" alt="《讓你健康不失智的體智能》書封" style="position:relative;height:640px;border-radius:6px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6);transform:rotate(-3deg)',
              'media/book-cover.jpg" alt="《讓你健康不失智的體智能》書封" class="bookimg" style="position:relative')

SEC = {6: 's06_icebreak', 11: 's11_prevent', 21: 's21_cogni', 36: 's36_class', 54: 's54_together'}
SPLIT = {14: 's14_hearing', 15: 's15_hearaid', 16: 's16_vessel', 17: 's17_food', 18: 's18_vision',
         19: 's19_eyecare', 20: 's20_life', 26: 's26_brisk', 28: 's28_farmer', 29: 's29_chores',
         53: 's53_rest', 55: 's55_chat', 57: 's57_goal',
         5: 's05_safety', 22: 's22_cogni', 24: 's24_brain', 33: 's33_types', 34: 's34_load',
         35: 's35_handmouth', 40: 's40_limbs', 44: 's44_tea', 52: 's52_progress', 56: 's56_safe', 58: 's58_hobby'}
STICK = {27: 's32_dual'}
ALT = {}

def block_end(t, i):
    """t[i] 是 '<div' 開頭；回傳對應 </div> 結尾位置"""
    d = 0
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        d += 1 if m.group(0) == '<div' else -1
        if d == 0:
            return i + m.end()
    raise ValueError

_zjs = open('tools/zoom.js', encoding='utf-8').read(); _zcss = open('tools/zoom.css', encoding='utf-8').read()
_o1 = "function openZoom(c){zc=c;zin.innerHTML='';[...c.children].forEach(x=>zin.appendChild(x.cloneNode(true)));"
_o2 = "function stepZoom(d){const cs=[...S[cur].querySelectorAll('.card')];const k=cs.indexOf(zc)+d;if(cs[k])openZoom(cs[k]);}\nstage.addEventListener('click',e=>{const c=e.target.closest('.card');if(c&&!zoom.contains(c)&&!e.target.closest('a,button'))openZoom(c);});"
assert _o1 in s and _o2 in s
s = s.replace(_o1, "function openZoom(c){if(!c.matches('.card'))return openClone(c);zin.classList.remove('cl');zc=c;zin.innerHTML='';[...c.children].forEach(x=>zin.appendChild(x.cloneNode(true)));")
s = s.replace(_o2, _zjs)
s = s.replace('#zoom.on{display:flex}', '#zoom.on{display:flex}\n' + _zcss, 1)

parts = re.split(r'(?=<section class="slide)', s)
head, slides = parts[0], parts[1:]
for n, b in enumerate(slides, 1):
    if n in SEC and os.path.exists(f'media/ai/{SEC[n]}.jpg'):
        b = b.replace('class="slide blue sec"', 'class="slide blue sec haspic"', 1)
        b = b.replace('</section>', f'  <div class="secpic"><img src="media/ai/{SEC[n]}.jpg" alt=""></div>\n</section>', 1)
    if n in SPLIT and os.path.exists(f'media/ai/{SPLIT[n]}.jpg'):
        m = re.search(r'<div class="(g2|g3|g4|fill)"', b)
        i = m.start(); j = block_end(b, i)
        blk = b[i:j].replace(f'class="{m.group(1)}"', f'class="{m.group(1)} stk"', 1)
        b = b[:i] + f'<div class="split"><div class="pic ai"><img src="media/ai/{SPLIT[n]}.jpg" alt=""></div>{blk}</div>' + b[j:]
    if n in STICK and os.path.exists(f'media/ai/{STICK[n]}.jpg'):
        b = re.sub(r'class="slide([^"]*)"', r'class="slide\1 hasstk"', b, 1)
        b = b.replace('</section>', f'  <div class="sticker"><img src="media/ai/{STICK[n]}.jpg" alt=""></div>\n</section>', 1)
    if n == 1:
        b = b.replace('<div class="meta">', f'''<div class="takeaway">
      <a class="tq" href="{SITE}" target="_blank" rel="noopener"><span class="qr">{{{{QR:{SITE}}}}}</span></a>
      <div class="tx"><b>掃描帶走簡報</b><span>手機打開，回家也能跟著做</span>
        <a class="dl" href="{PDF}" download>下載講義 PDF ⬇</a></div>
    </div>
    <div class="meta">''', 1)
    slides[n - 1] = b

CSS = '''
.split{flex:1;display:flex;gap:30px;min-height:0}
.split>.pic{flex:1.08}
.pic.ai img{object-fit:cover}
.split>.stk{flex:1;display:flex!important;flex-direction:column;gap:18px;min-height:0}
.split>.g4.stk{display:grid!important;grid-template-columns:1fr 1fr;grid-auto-rows:1fr}
.split>.stk>.card{flex:1 1 0;min-height:0}
.split>.stk:not(.g4)>.card{flex-direction:row;align-items:center;gap:24px;padding-top:18px;padding-bottom:18px}
.split>.stk:not(.g4)>.card>.t{flex:0 0 30%}
.split>.stk:not(.g4)>.card>.d,.split>.stk:not(.g4)>.card>ul{flex:1}
.split>.stk:not(.g4)>.card>.ic{width:calc(var(--fs)*1.9);height:calc(var(--fs)*1.9)}
.split>.stk:not(.g4)>.card:has(>.big){flex-direction:column;justify-content:center;gap:6px}
.split>.stk:not(.g4)>.card:has(>.big)>.t{flex:none}
.split .card>.big{font-size:min(110px,calc(var(--fs)*2.2))!important}
.split .card:has(>.big)>.d{flex:none;line-height:1.3}
.slide.sec.haspic h1,.slide.sec.haspic .lead,.slide.sec.haspic .kick{max-width:740px}
.slide.sec.haspic h1{font-size:88px!important}
.slide.sec.haspic .lead{font-size:40px!important}
.secpic{position:absolute;right:80px;top:190px;width:640px;height:480px;transform:rotate(2deg);background:#fff;padding:14px;border-radius:14px;box-shadow:0 30px 60px -24px rgba(0,0,0,.55)}
.secpic img{width:100%;height:100%;object-fit:cover;border-radius:8px;display:block}
.cover .r{flex-direction:column;gap:30px}
.cover .bookimg{height:690px;width:auto;border-radius:4px 10px 10px 4px;transform:rotate(-2.5deg);box-shadow:inset 6px 0 10px -4px rgba(0,0,0,.35),10px 10px 0 -2px #f4efe4,12px 12px 0 -2px rgba(0,0,0,.12),20px 20px 0 -4px #ebe4d4,0 40px 60px -20px rgba(0,0,0,.65)}
.cover .bookcap{position:relative;color:#fff;font:700 26px/1.3 var(--sans);letter-spacing:.06em;opacity:.92}
.cover .bookcap small{display:block;font-weight:400;font-size:20px;opacity:.8;text-align:center;margin-top:4px}
.sticker{position:absolute;right:70px;top:46px;width:360px;height:240px;background:#fff;padding:8px;border-radius:8px;box-shadow:0 18px 34px -18px rgba(0,0,0,.5);transform:rotate(2.5deg);z-index:2}
.sticker img{width:100%;height:100%;object-fit:cover;border-radius:4px;display:block}
.hasstk>h2,.hasstk>.kick{max-width:calc(100% - 420px)}
.takeaway{display:flex;align-items:center;gap:24px;margin-top:20px}
.takeaway .qr{display:block;width:150px;height:150px;background:#fff;padding:8px;border-radius:10px;box-shadow:0 10px 24px -14px rgba(0,0,0,.5)}
.takeaway .qr svg{width:100%;height:100%;display:block}
.takeaway .tx{display:flex;flex-direction:column;gap:8px;align-items:flex-start}
.takeaway b{font:700 32px/1.2 var(--serif)}
.takeaway span{font-size:24px;color:var(--muted)}
.takeaway .dl{font:700 24px/1 var(--sans);padding:14px 26px;border-radius:999px;background:var(--rose);color:#fff;text-decoration:none;margin-top:6px}
@media print{.takeaway .dl{display:none}}
'''
head = head.replace('</style>', CSS + '</style>', 1)
FINGER = """<section class="slide" data-title="跟著影片做：健腦手指操">
  <div class="kick">一起動｜跟著影片做</div>
  <h2>健腦手指操：畫面比什麼，<em>兩隻手就跟著比</em></h2>
  <div class="game" style="grid-template-columns:1fr 400px">
    <div class="vid" style="background:#000 url(media/fingervideo.jpg) center/cover"><iframe src="https://www.youtube-nocookie.com/embed/1zIEGxapySE?rel=0&amp;playsinline=1" title="健腦手指操" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="width:100%;height:100%;border:0;display:block"></iframe></div>
    <div style="display:flex;flex-direction:column;gap:18px;min-height:0">
      <a class="lk big" style="flex:1" href="https://www.youtube.com/watch?v=1zIEGxapySE" target="_blank" rel="noopener"><span class="qr" style="width:190px;height:190px">{{QR:https://www.youtube.com/watch?v=1zIEGxapySE}}</span><b>健腦手指操</b><span class="go">回家跟著做 ↗</span></a>
      <div class="card top" style="--c:var(--rose);--fs:26px;flex:0 0 220px"><div class="t">帶領小提醒</div><div class="d">兩手同時比，錯了笑一笑<br>每天 2 分鐘</div></div>
    </div>
  </div>
  <p class="src">鍾孟修 職能治療師 YouTube 頻道〈健腦手指操〉，1 分 51 秒。</p>
</section>
"""
slides.insert(43, FINGER)

import sys; sys.path.insert(0, 'tools'); from new_slides import RESEARCH, MYTHS
_qi = next(i for i, x in enumerate(slides) if 'data-title="快問快答"' in x)
slides[_qi:_qi] = MYTHS
_ri = next(i for i, x in enumerate(slides) if 'data-title="第三道' in x)
slides[_ri:_ri] = RESEARCH

_out = head + ''.join(slides)
_out = _out.replace('class="bookimg" style="position:relative">', 'class="bookimg" style="position:relative">\n    <div class="bookcap">鍾孟修 著《讓你健康不失智的體智能》<small>今天講座內容的完整版，都在這本書裡</small></div>', 1)
open('src.html', 'w', encoding='utf-8').write(_out)
print('ok')
