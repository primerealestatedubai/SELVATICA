W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)

# ---------- A. front card: details bigger, no badge, text centred against the picture, picture as tall as the text
rep('#rRows { list-style: none; margin: 10px 0 0; padding: 0; display: grid; gap: 7px; }', '#rRows { list-style: none; margin: 12px 0 0; padding: 0; display: grid; gap: 9px; }')
rep('#rRows li { display: flex; align-items: center; gap: 10px; font: 400 11.5px/1.1 var(--font-body); }', '#rRows li { display: flex; align-items: center; gap: 11px; font: 400 13.5px/1.1 var(--font-body); }')
rep('#rRows svg { width: 18px; height: 18px;', '#rRows svg { width: 20px; height: 20px;')
rep('#res { display: grid; grid-template-columns: minmax(0, 1fr) 262px; gap: 18px;', '#res { display: grid; grid-template-columns: minmax(0, 1fr) 262px; gap: 18px; align-items: stretch;')
rep('#rName { margin: 0; font: 500 20px/1.1 var(--font-display); display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }', '#rName { margin: 0; font: 500 20px/1.1 var(--font-display); }\n#res > div:first-child { display: flex; flex-direction: column; justify-content: center; }')
rep('aspect-ratio: 16 / 9; padding: 0; border-radius: 10px; overflow: hidden; cursor: pointer; border: 1px solid rgba(255, 255, 255, .34); background: #2a2f36; color: #fff; align-self: end; }', 'min-height: 120px; padding: 0; border-radius: 10px; overflow: hidden; cursor: pointer; border: 1px solid rgba(255, 255, 255, .34); background: #2a2f36; color: #fff; align-self: stretch; }')
rep('    rName.innerHTML = "Residence " + u.num + \'<span class="rsb \' + u.status + \'"><i></i>\' + u.status.charAt(0).toUpperCase() + u.status.slice(1) + "</span>";', '    rName.textContent = "Residence " + u.num;')
rep('  #exBtn { grid-column: 2; grid-row: 1; }', '  #exBtn { grid-column: 2; grid-row: 1; aspect-ratio: 16 / 9; align-self: end; min-height: 0; }')

# ---------- B. softer glow, same hues
rep('.u.available path { fill: rgba(90, 247, 166, .15); stroke: rgba(120, 255, 188, .85); filter: drop-shadow(0 0 5px rgba(90, 247, 166, .5)); }', '.u.available path { fill: rgba(90, 247, 166, .11); stroke: rgba(120, 255, 188, .62); filter: drop-shadow(0 0 3px rgba(90, 247, 166, .2)); }')
# ---------- C. no hatch, no dashes: the colour says it
rep('.u.sold path { fill: url(#hatch); stroke: rgba(255, 110, 128, .85); filter: drop-shadow(0 0 5px rgba(255, 97, 118, .45)); }', '.u.sold path { fill: rgba(255, 97, 118, .12); stroke: rgba(255, 110, 128, .62); filter: drop-shadow(0 0 3px rgba(255, 97, 118, .2)); }')
rep('.u.sold text { fill: rgba(255, 214, 220, .92); }', '.u.sold text { fill: rgba(255, 220, 226, .9); }')
rep('.u.reserved path { fill: rgba(255, 217, 90, .14); stroke-dasharray: 26 16; stroke: rgba(255, 224, 120, .88); filter: drop-shadow(0 0 5px rgba(255, 217, 90, .45)); }', '.u.reserved path { fill: rgba(255, 217, 90, .11); stroke: rgba(255, 224, 120, .62); filter: drop-shadow(0 0 3px rgba(255, 217, 90, .2)); }')
rep('.u.sel.available path { fill: rgba(90, 247, 166, .50); stroke: #d8ffea; filter: drop-shadow(0 0 8px rgba(90, 247, 166, .8)); }', '.u.sel.available path { fill: rgba(90, 247, 166, .36); stroke: #dcffec; filter: drop-shadow(0 0 5px rgba(90, 247, 166, .4)); }')
rep('.u.sel.reserved path { fill: rgba(255, 217, 90, .48); stroke: #fff3c4; filter: drop-shadow(0 0 8px rgba(255, 217, 90, .75)); }', '.u.sel.reserved path { fill: rgba(255, 217, 90, .34); stroke: #fff3c4; filter: drop-shadow(0 0 5px rgba(255, 217, 90, .4)); }')
rep('.u.sel.sold path { fill: rgba(255, 97, 118, .46); stroke: #ffe0e5; filter: drop-shadow(0 0 8px rgba(255, 97, 118, .75)); }', '.u.sel.sold path { fill: rgba(255, 97, 118, .34); stroke: #ffe0e5; filter: drop-shadow(0 0 5px rgba(255, 97, 118, .4)); }')
rep('.sw { display: inline-block; width: 10px; height: 10px; border-radius: 2px; border: 1px solid #78ffbc; background: rgba(90, 247, 166, .28); box-shadow: 0 0 6px rgba(90, 247, 166, .55); }', '.sw { display: inline-block; width: 10px; height: 10px; border-radius: 2px; border: 1px solid rgba(120, 255, 188, .75); background: rgba(90, 247, 166, .22); box-shadow: 0 0 3px rgba(90, 247, 166, .25); }')
rep('.sw.rs { border: 1px dashed #ffe078; background: rgba(255, 217, 90, .26); box-shadow: 0 0 6px rgba(255, 217, 90, .5); }', '.sw.rs { border-color: rgba(255, 224, 120, .75); background: rgba(255, 217, 90, .22); box-shadow: 0 0 3px rgba(255, 217, 90, .25); }')
rep('.sw.sd { border-color: #ff6e80; background: repeating-linear-gradient(135deg, rgba(255, 120, 138, .7) 0 1.5px, rgba(255, 97, 118, .2) 1.5px 3px); box-shadow: 0 0 6px rgba(255, 97, 118, .5); }', '.sw.sd { border-color: rgba(255, 110, 128, .75); background: rgba(255, 97, 118, .22); box-shadow: 0 0 3px rgba(255, 97, 118, .25); }')
rep('box-shadow: 0 0 0 1px rgba(255, 255, 255, .22), 0 0 9px var(--st-c); }\n[data-g="status"] [data-v="available"]', 'box-shadow: 0 0 0 1px rgba(255, 255, 255, .2), 0 0 4px var(--st-c); }\n[data-g="status"] [data-v="available"]')
rep('.st::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .22), 0 0 9px var(--st-c); }', '.st::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .2), 0 0 4px var(--st-c); }')

# ---------- D. plan screen: icon left / text right in the stats, bigger detail rows
rep('.pb-stats > div { display: flex; flex-direction: column; align-items: center; gap: 8px; font: 400 17px/1 var(--font-body); }', '.pb-stats > div { display: flex; flex-direction: row; align-items: center; justify-content: center; gap: 16px; font: 400 17px/1 var(--font-body); }\n.pb-stats span { display: flex; flex-direction: column; align-items: flex-start; gap: 6px; }')
rep('.pb-stats svg { width: 34px; height: 34px;', '.pb-stats svg { width: 38px; height: 38px; flex: none;')
rep('gid("pbBeds").innerHTML = IC.bed + "<b>" + u.beds + "</b>" + (u.beds === 1 ? "Bedroom" : "Bedrooms");', 'gid("pbBeds").innerHTML = IC.bed + "<span><b>" + u.beds + "</b>" + (u.beds === 1 ? "Bedroom" : "Bedrooms") + "</span>";')
rep('gid("pbArea").innerHTML = IC.area + "<b>" + u.total + " m²</b>Total Area";', 'gid("pbArea").innerHTML = IC.area + "<span><b>" + u.total + " m²</b>Total Area</span>";')
rep('#pbRows li { display: flex; align-items: center; gap: 14px; height: 33px; border-bottom: 1px solid rgba(43, 33, 24, .12); font: 400 15.5px/1 var(--font-body); }', '#pbRows li { display: flex; align-items: center; gap: 16px; height: 39px; border-bottom: 1px solid rgba(43, 33, 24, .12); font: 400 17.5px/1 var(--font-body); }')
rep('#pbRows li svg { width: 22px; height: 22px;', '#pbRows li svg { width: 25px; height: 25px;')

# ---------- E. Request Information: bottom left on the front screen only, top right everywhere else; tour back button on the right
rep('#req { position: absolute; z-index: 4; left: var(--m); bottom: max(26px, env(safe-area-inset-bottom, 0px));', '#req { position: absolute; z-index: 4; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px);')
i = t.index('#stage[data-scr="roof"] #req { bottom:'); j = t.index('\n', t.index('@media (max-aspect-ratio: 1/1) { #stage[data-scr="roof"] #req { bottom: auto; } }', i)) + 1
t = t[:i] + '#ui:not(.hide) ~ #req { left: var(--m); right: auto; top: auto; bottom: max(26px, env(safe-area-inset-bottom, 0px)); }   /* the front screen: bottom left; every other screen keeps it at the top right */\n@media (max-aspect-ratio: 1/1) { #ui:not(.hide) ~ #req { left: auto; right: max(18px, env(safe-area-inset-right, 0px)); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); bottom: auto; } }\n#stage[data-scr="tour"] #back { left: auto; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 62px); }\n@media (max-aspect-ratio: 1/1) { #stage[data-scr="tour"] #back { left: var(--m); right: auto; top: calc(max(24px, env(safe-area-inset-top, 0px)) + 70px); } }\n' + t[j:]
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
