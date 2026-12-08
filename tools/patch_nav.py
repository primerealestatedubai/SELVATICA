import re
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:90])
    t = t.replace(old, new)

# --- 1. Purchase Command Center button moves into the white box (top right of the box), title smaller
i = t.index('#pccBtn { position: absolute;'); j = t.index('#stage[data-scr="plan"] #back { font-size: 15px; padding: 13px 20px; }\n}\n', i) + len('#stage[data-scr="plan"] #back { font-size: 15px; padding: 13px 20px; }\n}\n')
t = t[:i] + '''.pb-head { display: flex; align-items: center; justify-content: space-between; gap: 14px; }
#pccBtn { flex: none; display: inline-flex; align-items: center; gap: 8px; pointer-events: auto; cursor: pointer; font: 500 14px/1 var(--font-body); padding: 10px 16px 10px 14px; border-radius: 999px; color: var(--olive); background: rgba(255, 255, 255, .6); border: 1.5px solid var(--olive); white-space: nowrap; transition: background .2s ease, color .2s ease; }
#pccBtn svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
#pccBtn:hover { background: var(--olive); color: #f6efe0; }
#pccBtn i { font-style: normal; }
@media (max-aspect-ratio: 1/1) { #pccBtn i.pw { display: none; } #pccBtn { padding: 9px 13px; font-size: 13px; } }
''' + t[j:]
rep('#pbName { margin: 0; font: 500 26px/1.1 var(--font-display); }', '#pbName { margin: 0; font: 500 21px/1.1 var(--font-display); }')
btn_start = t.index('    <button id="pccBtn" type="button">'); btn_end = t.index('</button>\n', btn_start) + len('</button>\n')
btn = t[btn_start:btn_end]; t = t[:btn_start] + t[btn_end:]
rep('      <h3 id="pbName">Residence</h3><p id="pbPrice"></p>', '      <div class="pb-head"><h3 id="pbName">Residence</h3>\n' + btn.replace('    <button', '        <button', 1).rstrip('\n') + '</div>\n      <p id="pbPrice"></p>')

# --- 2. Rooftop and Amenities buttons right of Request Information (front screen only)
rep('    <div id="viewsw" role="group"', '''    <button id="rtBtn" class="nb" type="button">Rooftop</button><button id="amBtn" class="nb" type="button">Amenities</button>
    <div id="viewsw" role="group"''')
rep('#req:hover { background: rgba(255, 255, 255, .24); }', '''#req:hover { background: rgba(255, 255, 255, .24); }
.nb { position: absolute; z-index: 4; bottom: max(26px, env(safe-area-inset-bottom, 0px)); padding: 12px 22px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 13.5px/1 var(--font-body); letter-spacing: .01em; color: #fff; white-space: nowrap;
  background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .8); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); transition: opacity .45s ease, background .2s ease; }
.nb:hover { background: rgba(255, 255, 255, .24); }
#rtBtn { left: calc(var(--m) + var(--reqw, 168px) + 10px); }
#amBtn { left: calc(var(--m) + var(--reqw, 168px) + 10px + var(--rtw, 92px) + 10px); }
#ui.hide .nb { opacity: 0; pointer-events: none; }
.nb:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
@media (max-aspect-ratio: 1/1) { .nb { display: none; } }''')
rep('''  window.addEventListener("resize", fitModal);''', '''  function placeNav() { var r = gid("req"); stage.style.setProperty("--reqw", r.offsetWidth + "px"); stage.style.setProperty("--rtw", gid("rtBtn").offsetWidth + "px"); }
  window.addEventListener("resize", placeNav); placeNav(); setTimeout(placeNav, 600);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(placeNav);
  gid("rtBtn").addEventListener("click", function () { if (mode !== "hub") return; if (availOn) availSet(false); go(); });   // the rooftop, same as clicking the top of the tower
  window.addEventListener("resize", fitModal);''')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
