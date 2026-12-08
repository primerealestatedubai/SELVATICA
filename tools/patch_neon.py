W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:90])
    t = t.replace(old, new)

# ---- colours: soft neon green / yellow / red, glassy and glowing
rep(':root { --st-available: #5fd07a; --st-reserved: #b4bbc6; --st-sold: #ee5b52; --st-av-lt: #3fa35c; }',
    ':root { --st-available: #5af7a6; --st-reserved: #ffd95a; --st-sold: #ff6176; --st-av-lt: #2fb871; --st-rs-lt: #e6b012; --st-sd-lt: #e0453c; }')
rep('<rect width="22" height="22" fill="rgba(229,83,75,.30)"/><rect width="5" height="22" fill="rgba(255,150,140,.42)"/>',
    '<rect width="22" height="22" fill="rgba(255,97,118,.14)"/><rect width="5" height="22" fill="rgba(255,120,138,.34)"/>')
rep('.u.available path { fill: rgba(95, 208, 122, .28); stroke: rgba(150, 232, 170, .95); }\n.u.sold path { fill: url(#hatch); stroke: rgba(255, 130, 120, .9); }\n.u.sold text { fill: rgba(255, 214, 208, .92); }\n.u.reserved path { fill: rgba(170, 177, 190, .30); stroke-dasharray: 26 16; stroke: rgba(212, 217, 226, .92); }\n.u.reserved text { fill: rgba(236, 239, 244, .9); }',
    '.u.available path { fill: rgba(90, 247, 166, .15); stroke: rgba(120, 255, 188, .85); filter: drop-shadow(0 0 5px rgba(90, 247, 166, .5)); }\n.u.sold path { fill: url(#hatch); stroke: rgba(255, 110, 128, .85); filter: drop-shadow(0 0 5px rgba(255, 97, 118, .45)); }\n.u.sold text { fill: rgba(255, 214, 220, .92); }\n.u.reserved path { fill: rgba(255, 217, 90, .14); stroke-dasharray: 26 16; stroke: rgba(255, 224, 120, .88); filter: drop-shadow(0 0 5px rgba(255, 217, 90, .45)); }\n.u.reserved text { fill: rgba(255, 244, 205, .95); }')
rep('.u.sel.available path { fill: rgba(95, 208, 122, .72); }\n.u.sel.reserved path { fill: rgba(190, 196, 208, .66); }\n.u.sel.sold path { fill: rgba(238, 91, 82, .62); }\n.u.sel text { fill: #101820; } .u.sel.sold text { fill: #fff; }',
    '.u.sel.available path { fill: rgba(90, 247, 166, .50); stroke: #d8ffea; filter: drop-shadow(0 0 8px rgba(90, 247, 166, .8)); }\n.u.sel.reserved path { fill: rgba(255, 217, 90, .48); stroke: #fff3c4; filter: drop-shadow(0 0 8px rgba(255, 217, 90, .75)); }\n.u.sel.sold path { fill: rgba(255, 97, 118, .46); stroke: #ffe0e5; filter: drop-shadow(0 0 8px rgba(255, 97, 118, .75)); }\n.u.sel text { fill: #0c1a14; } .u.sel.sold text { fill: #fff; }')
rep('.sw { display: inline-block; width: 10px; height: 10px; border-radius: 2px; border: 1px solid #96e8aa; background: rgba(95, 208, 122, .55); }\n.sw.rs { border: 1px dashed #d4d9e2; background: rgba(170, 177, 190, .5); }\n.sw.sd { border-color: #ff8278; background: repeating-linear-gradient(135deg, rgba(255, 150, 140, .75) 0 1.5px, rgba(229, 83, 75, .35) 1.5px 3px); }',
    '.sw { display: inline-block; width: 10px; height: 10px; border-radius: 2px; border: 1px solid #78ffbc; background: rgba(90, 247, 166, .28); box-shadow: 0 0 6px rgba(90, 247, 166, .55); }\n.sw.rs { border: 1px dashed #ffe078; background: rgba(255, 217, 90, .26); box-shadow: 0 0 6px rgba(255, 217, 90, .5); }\n.sw.sd { border-color: #ff6e80; background: repeating-linear-gradient(135deg, rgba(255, 120, 138, .7) 0 1.5px, rgba(255, 97, 118, .2) 1.5px 3px); box-shadow: 0 0 6px rgba(255, 97, 118, .5); }')
rep('.st::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .55); }',
    '.st::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .22), 0 0 9px var(--st-c); }')
rep('background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .55); }\n[data-g="status"] [data-v="available"]', 'background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .22), 0 0 9px var(--st-c); }\n[data-g="status"] [data-v="available"]')
rep('.rsb i { width: 8px; height: 8px; border-radius: 50%; background: var(--st-c); }', '.rsb i { width: 8px; height: 8px; border-radius: 50%; background: var(--st-c); box-shadow: 0 0 8px var(--st-c); }')
rep('letter-spacing: .02em; background: rgba(255, 255, 255, .12); border: 1px solid rgba(255, 255, 255, .34); }', 'letter-spacing: .02em; background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .30); }\n@supports (background: color-mix(in srgb, red 10%, transparent)) { .rsb { background: color-mix(in srgb, var(--st-c) 12%, transparent); border-color: color-mix(in srgb, var(--st-c) 50%, transparent); } }')
rep('.p-pill.reserved i { background: #a3a9b3; } .p-pill.sold i { background: #e0453c; }', '.p-pill.reserved i { background: var(--st-rs-lt); } .p-pill.sold i { background: var(--st-sd-lt); }')
rep('#pbRows li b i.reserved { background: #a3a9b3; } #pbRows li b i.sold { background: #e0453c; }', '#pbRows li b i.reserved { background: var(--st-rs-lt); } #pbRows li b i.sold { background: var(--st-sd-lt); }')

# ---- filter box: 1px bigger text, a little wider, and closer to the building (its right edge at about 35% of the window)
rep('.f-g h4 { margin: 0 0 7px; font: 500 14px/1.2', '.f-g h4 { margin: 0 0 7px; font: 500 15px/1.2')
rep('border-radius: 9px; font: 500 12px/1 var(--font-body); color: var(--cream); background: rgba(255, 255, 255, .07);', 'border-radius: 9px; font: 500 13px/1 var(--font-body); color: var(--cream); background: rgba(255, 255, 255, .07);')
rep('border-radius: 9px; font: 500 12.5px/1.2 var(--font-body); color: var(--cream); text-align: center;', 'border-radius: 9px; font: 500 13.5px/1.2 var(--font-body); color: var(--cream); text-align: center;')
rep('border-radius: 999px; cursor: pointer; font: 500 14.5px/1 var(--font-body); color: #fff; white-space: nowrap;', 'border-radius: 999px; cursor: pointer; font: 500 15.5px/1 var(--font-body); color: #fff; white-space: nowrap;')
rep('background: none; border: 0; cursor: pointer; font: 500 13px/1 var(--font-body); color: var(--cream-dim); }', 'background: none; border: 0; cursor: pointer; font: 500 14px/1 var(--font-body); color: var(--cream-dim); }')
rep('#filters { --k: 1.157; left: calc(var(--m) + 36px * var(--ps)); width: 365px;', '#filters { --k: 1.157; left: calc(35.2% - 435px * var(--ps)); width: 376px;')
rep('var f = gid("filters"), c = gid("card"), ps = parseFloat(stage.style.getPropertyValue("--ps")) || 1, k = 1.157;', 'var f = gid("filters"), c = gid("card"), ps = parseFloat(stage.style.getPropertyValue("--ps")) || 1, k = 1.157;')

# ---- the level marker: above the level card, outside the box (landscape); the card header is hidden there
rep('#card.hd0 .c-top { display: none; }\n', '@media (min-aspect-ratio: 1/1) { #card .c-top { display: none; } }\n#cLvl { position: absolute; z-index: 3; right: var(--m); width: calc(560px * var(--ps)); top: calc(max(84px, 50% - 345px * var(--ps)) - 50px * var(--ps)); box-sizing: border-box; padding-left: calc(6px * var(--ps)); pointer-events: none; color: var(--cream); font: 500 calc(34px * var(--ps)) / 1 var(--font-display); letter-spacing: .01em; font-variant-numeric: lining-nums tabular-nums; text-shadow: 0 2px 16px rgba(10, 22, 40, .55), 0 0 2px rgba(10, 22, 40, .35); transition: opacity .45s ease; white-space: nowrap; }\n#ui.hide #cLvl { opacity: 0; }\n@media (max-aspect-ratio: 1/1) { #cLvl { display: none; } }\n')
rep('#card { right: var(--m); top: max(56px, calc(50% - 345px * var(--ps)));', '#card { right: var(--m); top: max(84px, calc(50% - 345px * var(--ps)));')
rep('<aside id="card" class="panel" aria-live="polite">', '<div id="cLvl" aria-hidden="true"></div>\n    <aside id="card" class="panel" aria-live="polite">')
rep('cBody.hidden = !plan; cNote.hidden = plan || info.plan; gid("card").classList.toggle("hd0", plan);', 'cBody.hidden = !plan; cNote.hidden = plan || info.plan; gid("cLvl").textContent = info.plan ? "Level " + info.n : info.title;')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
