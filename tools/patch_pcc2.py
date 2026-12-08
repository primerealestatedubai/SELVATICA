import re
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)
def cut_lines(start):
    global t
    i = t.index(start); j = t.index('\n', i); t = t[:i] + t[j + 1:]

# Explore Residence: centred, bigger, but at the bottom of the picture
rep('#exBtn .lbl { position: absolute; inset: 0; z-index: 1; display: flex; align-items: center; justify-content: center;', '#exBtn .lbl { position: absolute; left: 10px; right: 10px; bottom: 13px; z-index: 1; display: flex; align-items: center; justify-content: center;')
rep('background: radial-gradient(ellipse at 50% 50%, rgba(8, 12, 18, .5), rgba(8, 12, 18, .12) 75%); pointer-events: none; }', 'background: linear-gradient(180deg, rgba(0, 0, 0, 0) 45%, rgba(8, 12, 18, .62)); pointer-events: none; }')

# Purchase Command Center: no green bar, no eyebrow; the head moves up
for s in ['.pc-nav { position: absolute;', '.pc-nav::before', '.pc-nav img { position: absolute;', '#pcReq { position: absolute;', '#pcReq:hover']:
    cut_lines(s)
rep('.pc-head { position: absolute; left: 16px; right: 15px; top: 80px; height: 90px; }', '.pc-head { position: absolute; left: 16px; right: 15px; top: 52px; height: 62px; }')
cut_lines('.pc-eye { font:')
rep('.pc-head h1 { margin: 10px 0 0;', '.pc-head h1 { margin: 0;')
rep('.pc-ttl { position: absolute; right: 0; top: 40px;', '.pc-ttl { position: absolute; right: 0; top: 21px;')
rep('.pc-card { position: absolute; top: 181px;', '.pc-card { position: absolute; top: 146px;')
rep('  .pc-nav { position: relative; width: 100%; height: 60px; } .pc-nav img { left: 14px; top: 12px; height: 36px; } #pcReq { right: 14px; top: 11px; height: 38px; padding: 0 18px; font-size: 14px; }\n', '')
rep('.pc-head { position: relative; left: auto; right: auto; top: auto; height: auto; padding: 18px 14px 4px; }', '.pc-head { position: relative; left: auto; right: auto; top: auto; height: auto; padding: max(22px, env(safe-area-inset-top, 0px)) 14px 4px; }')
rep('    <div class="pc-nav"><img src="logo_prime_white.png" alt="Prime PropTech" draggable="false"><button id="pcReq" type="button">Request Information</button></div>\n', '')
rep('<div class="pc-eye">Selv&aacute;tica Residences</div>', '')
rep('  gid("pcReq").addEventListener("click", function () { fitModal(); modal.classList.add("on"); modal.setAttribute("aria-hidden", "false"); });\n', '')

# Back to Residence: blue glass
rep('.pc-out:hover { background: #46541f; color: #f6efe0; }', '''#pcBack { color: #fff; background: linear-gradient(180deg, rgba(54, 106, 172, .86), rgba(28, 68, 124, .88)); border: 1px solid rgba(190, 215, 245, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 4px 14px rgba(8, 22, 48, .28); -webkit-backdrop-filter: blur(12px) saturate(1.2); backdrop-filter: blur(12px) saturate(1.2); }
.pc-out:hover { background: #46541f; color: #f6efe0; }
#pcBack:hover { background: linear-gradient(180deg, rgba(54, 106, 172, .86), rgba(28, 68, 124, .88)); color: #fff; }''')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
