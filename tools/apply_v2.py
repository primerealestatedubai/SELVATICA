import re
p='site2/artifact_tpl.html'; s=open(p,encoding='utf-8').read()
old=open('site2/artifact_tpl_pre_blue.html',encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:70],s.count(o)); s=s.replace(o,n)
# 1. Availability tab back in the menu box (4 tabs)
i=old.index('<button type="button" class="ln-tab" id="lnAvail"'); j=old.index('<button type="button" class="ln-tab" id="lnRoof"'); tab=old[i:j]
k=s.index('<button type="button" class="ln-tab" id="lnRoof"'); s=s[:k]+tab+s[k:]
rep('grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 2px; }','grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 2px; }')
i=old.index('  gid("lnAvail").addEventListener'); j=old.index('\n',i); line=old[i:j+1]
k=s.index('  gid("lnReq").addEventListener'); k=s.index('\n',k)+1; s=s[:k]+line+s[k:]
# 2. the Availability filter group (Available / Reserved / Sold) goes
i=s.index('      <div class="f-g"><h4>Availability</h4><div class="f-chips" data-g="status">'); j=s.index('      <div class="f-g"><h4>Price From (USD)</h4>')
s=s[:i]+s[j:]
rep('.f-g { margin-top: 12px; }','.f-g { margin-top: calc(12px * var(--gv, 1)); } #filters .f-g:first-of-type { margin-top: 0; }')
# 3. bigger type and room, stretched (--gv) so the pair still fills the level card\'s height
rep('.f-g h4 { margin: 0 0 7px; font: 500 15px/1.2 var(--font-body);','.f-g h4 { margin: 0 0 calc(7px * var(--gv, 1)); font: 500 16.5px/1.2 var(--font-body);')
rep('#filters { --k: 1.157; left: var(--m); width: 396px; padding: 18px 22px 20px;','#filters { --k: 1.157; left: var(--m); width: 396px; padding: calc(18px * var(--gv, 1)) 22px calc(20px * var(--gv, 1));')
rep('.f-chip { flex: 1 1 0; min-width: 0; padding: 8px 3px; border-radius: 9px; font: 500 13px/1 var(--font-body);','.f-chip { flex: 1 1 0; min-width: 0; padding: calc(8px * var(--gv, 1)) 3px; border-radius: 9px; font: 500 14.5px/1 var(--font-body);')
rep('gap: 8px; padding: 9px 3px; }','gap: 8px; padding: calc(9px * var(--gv, 1)) 3px; }')
rep('.f-chip svg { width: 18px; height: 18px;','.f-chip svg { width: 20px; height: 20px;')
rep('padding: 9px 30px 9px 12px; border-radius: 9px; font: 500 13.5px/1.2 var(--font-body);','padding: calc(9px * var(--gv, 1)) 30px calc(9px * var(--gv, 1)) 12px; border-radius: 9px; font: 500 15px/1.2 var(--font-body);')
rep('.f-arrow { flex: none; width: 34px;','.f-arrow { flex: none; width: 38px;')
rep('#matchBtn { margin-top: 16px; width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px; padding: 14px 10px; border-radius: 999px; cursor: pointer; font: 500 15.5px/1 var(--font-body);','#matchBtn { margin-top: calc(16px * var(--gv, 1)); width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px; padding: calc(14px * var(--gv, 1)) 10px; border-radius: 999px; cursor: pointer; font: 500 16.5px/1 var(--font-body);')
rep('#resetBtn { display: flex; align-items: center; gap: 8px; margin: 11px auto 0; padding: 4px 8px; background: none; border: 0; cursor: pointer; font: 500 14px/1 var(--font-body);','#resetBtn { display: flex; align-items: center; gap: 8px; margin: calc(11px * var(--gv, 1)) auto 0; padding: 4px 8px; background: none; border: 0; cursor: pointer; font: 500 15px/1 var(--font-body);')
rep('#lnav { --k: 1.157; left: var(--m); width: 396px; padding: 12px 14px 14px;','#lnav { --k: 1.157; left: var(--m); width: 396px; padding: calc(12px * var(--gv, 1)) 14px calc(14px * var(--gv, 1));')
rep('gap: 9px; padding: 13px 2px 11px; border-radius: 12px; border: 1px solid transparent; background: none; color: var(--cream); font: 500 13px/1 var(--font-body);','gap: 9px; padding: calc(13px * var(--gv, 1)) 2px calc(11px * var(--gv, 1)); border-radius: 12px; border: 1px solid transparent; background: none; color: var(--cream); font: 500 14px/1 var(--font-body);')
rep('.ln-tab svg { width: 26px; height: 26px;','.ln-tab svg { width: 28px; height: 28px;')
rep('#lnReq { margin-top: 12px; width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px; padding: 13px 10px; border-radius: 999px; cursor: pointer; font: 500 15.5px/1','#lnReq { margin-top: calc(12px * var(--gv, 1)); width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px; padding: calc(13px * var(--gv, 1)) 10px; border-radius: 999px; cursor: pointer; font: 500 16.5px/1')
# centerFilters: both boxes 426 px wide at panel scale; the room the removed row left is given back as bigger spacing
rep('f.style.width = (532 / k).toFixed(1) + "px"; n.style.width = (532 * 0.8 / k).toFixed(1) + "px";   // the menu box is 20 % narrower than the filter box (three tabs now)\n   ','f.style.width = n.style.width = (426 / k).toFixed(1) + "px";   // both boxes are 20 % narrower (426 against 532 px at the panel scale)\n   ')
rep('var ch = centerFilters.ref || 695, k = Math.min(K, (ch - G) / (f.offsetHeight + n.offsetHeight));','f.style.removeProperty("--gv"); n.style.removeProperty("--gv");\n    var ch = centerFilters.ref || 695, k = Math.min(K, (ch - G) / (f.offsetHeight + n.offsetHeight));')
rep('f.style.top = c.offsetTop.toFixed(1) + "px"; n.style.top =','''if (k >= K - 1e-6) {                              // room to spare: give it back as more space around the options (bigger chips, taller rows), so the pair still fills the card\'s height
      var lo = 1, hi = 2.4, mid, i;
      for (i = 0; i < 9; i++) { mid = (lo + hi) / 2; f.style.setProperty("--gv", mid.toFixed(3)); n.style.setProperty("--gv", mid.toFixed(3)); if ((f.offsetHeight + n.offsetHeight) * k > ch - G) hi = mid; else lo = mid; }
      f.style.setProperty("--gv", lo.toFixed(3)); n.style.setProperty("--gv", lo.toFixed(3));
    }
    f.style.top = c.offsetTop.toFixed(1) + "px"; n.style.top =''')
rep('f.style.removeProperty("--k"); n.style.removeProperty("--k"); f.style.width','f.style.removeProperty("--k"); n.style.removeProperty("--k"); f.style.removeProperty("--gv"); n.style.removeProperty("--gv"); f.style.width')
# 4. green to blue everywhere (the status greens, available = green, stay)
m={'#46541f':'#1f4a86','#55672a':'#2f609f','#5a6b2a':'#2f609f','#6a7c33':'#3a6fb0','#52622a':'#24508f','#e9e5cb':'#dde8f5',
   'rgba(90, 107, 42,':'rgba(54, 106, 172,','rgba(62, 76, 26,':'rgba(28, 68, 124,','rgba(70, 84, 31,':'rgba(31, 74, 134,','rgba(10, 30, 20,':'rgba(8, 22, 48,',
   'rgba(30, 40, 10,':'rgba(8, 22, 48,','rgba(20, 40, 20,':'rgba(10, 24, 50,','rgba(14, 18, 12,':'rgba(10, 16, 28,'}
for a,b in m.items(): s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s); print('ok')
