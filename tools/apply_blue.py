import re
p='site2/artifact_tpl.html'; s=open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:70],s.count(o)); s=s.replace(o,n)
BLUE='linear-gradient(180deg, rgba(54, 106, 172, .86), rgba(28, 68, 124, .88))'
# 1. menu box: no Availability tab, 3 tabs, 20 % narrower
i=s.index('<button type="button" class="ln-tab" id="lnAvail"'); j=s.index('<button type="button" class="ln-tab" id="lnRoof"')
s=s[:i]+s[j:]
rep('grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 2px; }','grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 2px; }')
i=s.index('  gid("lnAvail").addEventListener'); j=s.index('\n',i); s=s[:i]+s[j+1:]
rep('f.style.width = n.style.width = (532 / k).toFixed(1) + "px";','f.style.width = (532 / k).toFixed(1) + "px"; n.style.width = (532 * 0.8 / k).toFixed(1) + "px";   // the menu box is 20 % narrower than the filter box (three tabs now)\n   ')
rep('f.style.width = n.style.width = ""; f.style.left = n.style.left = ""; return; }','f.style.width = n.style.width = ""; f.style.left = n.style.left = ""; return; }')
# 2. map side labels bigger
rep('.c-side span { font: 500 12px/1 var(--font-body);','.c-side span { font: 500 15.5px/1 var(--font-body);')
rep('.c-side .n { position: absolute; left: 8px; top: 2px; display: flex; flex-direction: column; align-items: center; gap: 3px; font: 500 12px/1 var(--font-body);','.c-side .n { position: absolute; left: 8px; top: 2px; display: flex; flex-direction: column; align-items: center; gap: 4px; font: 500 16px/1 var(--font-body);')
rep('.c-side.r svg { stroke-width: 1.86; }','.c-side.r svg { stroke-width: 1.86; }\n.c-side.l .in svg { width: 36px; height: 33px; } .c-side.r .in svg { width: 17px; height: 53px; } .c-side .n svg { width: 16px; height: 19px; }   /* the north arrow, the city view and the sea view icons, bigger */\n.c-side .in { gap: 10px; }')
# 3. rooftop screens: the Request Information blue
rep('background: linear-gradient(180deg, rgba(90, 107, 42, .96), rgba(62, 76, 26, .96)); box-shadow: 0 8px 24px rgba(10, 30, 20, .32); transform-origin: 50% 50%;','background: var(--blue); border-color: var(--blue-edge); box-shadow: var(--blue-shadow); transform-origin: 50% 50%;')
rep('background: linear-gradient(180deg, rgba(90, 107, 42, .97), rgba(62, 76, 26, .97)); box-shadow: 0 10px 28px rgba(10, 30, 20, .34); transition: filter .2s ease; }','background: var(--blue); border-color: var(--blue-edge); box-shadow: var(--blue-shadow); transition: filter .2s ease; }')
rep('  background: linear-gradient(180deg, rgba(90, 107, 42, .97), rgba(62, 76, 26, .97)); border: 1px solid rgba(255, 255, 255, .3); color: #f6efe0;\n  box-shadow: 0 10px 28px rgba(10, 30, 20, .34);\n','  background: var(--blue); border: 1px solid var(--blue-edge); color: #fff;\n  box-shadow: var(--blue-shadow);\n')
rep('--olive: #46541f; --olive-hi: #5a6b2a; --ink: #2b2118; }','--olive: #46541f; --olive-hi: #5a6b2a; --ink: #2b2118; --blue: '+BLUE+'; --blue-edge: rgba(190, 215, 245, .55); --blue-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 4px 14px rgba(8, 22, 48, .28); }   /* the Request Information blue */')
rep('#stage[data-scr="plan"] #back { left: auto;','''#stage[data-scr="roof"] #back, #stage[data-scr="spot"] #back { background: var(--blue); border-color: var(--blue-edge); box-shadow: var(--blue-shadow); color: #fff; }
#stage[data-scr="roof"] #back:hover, #stage[data-scr="spot"] #back:hover { background: var(--blue); border-color: rgba(220, 235, 252, .8); filter: brightness(1.15); }
#stage[data-scr="plan"] #back { left: auto;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
