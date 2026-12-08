W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:90])
    t = t.replace(old, new)

# colours
rep(':root { --st-available: #eef0f3; --st-reserved: #aab1bc; --st-sold: #4f5661; }',
    ':root { --st-available: #5fd07a; --st-reserved: #b4bbc6; --st-sold: #ee5b52; --st-av-lt: #3fa35c; }   /* status colours: green = available, grey = reserved, red = sold */')
# hatch
rep('<rect width="22" height="22" fill="rgba(110,118,130,.30)"/><rect width="5" height="22" fill="rgba(244,234,214,.34)"/>',
    '<rect width="22" height="22" fill="rgba(229,83,75,.30)"/><rect width="5" height="22" fill="rgba(255,150,140,.42)"/>')
# map units
rep('.u.sold path { fill: url(#hatch); stroke: rgba(244, 234, 214, .4); }\n.u.sold text { fill: rgba(244, 234, 214, .5); }\n.u.reserved path { fill: rgba(244, 234, 214, .10); stroke-dasharray: 26 16; stroke: rgba(244, 234, 214, .8); }\n.u.reserved text { fill: rgba(244, 234, 214, .78); }',
    '.u.available path { fill: rgba(95, 208, 122, .28); stroke: rgba(150, 232, 170, .95); }\n.u.sold path { fill: url(#hatch); stroke: rgba(255, 130, 120, .9); }\n.u.sold text { fill: rgba(255, 214, 208, .92); }\n.u.reserved path { fill: rgba(170, 177, 190, .30); stroke-dasharray: 26 16; stroke: rgba(212, 217, 226, .92); }\n.u.reserved text { fill: rgba(236, 239, 244, .9); }')
rep('.u.sel path { fill: rgba(255, 255, 255, .56); stroke: #fff; }\n.u.sel text { fill: #1d242c; }',
    '.u.sel path { fill: rgba(255, 255, 255, .56); stroke: #fff; }\n.u.sel.available path { fill: rgba(95, 208, 122, .72); }\n.u.sel.reserved path { fill: rgba(190, 196, 208, .66); }\n.u.sel.sold path { fill: rgba(238, 91, 82, .62); }\n.u.sel text { fill: #101820; } .u.sel.sold text { fill: #fff; }')
# legend swatches
rep('.sw { display: inline-block; width: 9px; height: 9px; border-radius: 2px; border: 1px solid rgba(244, 234, 214, .9); background: rgba(244, 234, 214, .30); }\n.sw.rs { border-style: dashed; background: rgba(244, 234, 214, .10); }\n.sw.sd { border-color: rgba(244, 234, 214, .4); background: repeating-linear-gradient(135deg, rgba(244, 234, 214, .45) 0 1px, transparent 1px 3px); }',
    '.sw { display: inline-block; width: 10px; height: 10px; border-radius: 2px; border: 1px solid #96e8aa; background: rgba(95, 208, 122, .55); }\n.sw.rs { border: 1px dashed #d4d9e2; background: rgba(170, 177, 190, .5); }\n.sw.sd { border-color: #ff8278; background: repeating-linear-gradient(135deg, rgba(255, 150, 140, .75) 0 1.5px, rgba(229, 83, 75, .35) 1.5px 3px); }')
# card header out (plan levels only)
rep('#cAvail { font:', '#card.hd0 .c-top { display: none; }\n#cAvail { font:')
rep('    cBody.hidden = !plan; cNote.hidden = plan || info.plan;', '    cBody.hidden = !plan; cNote.hidden = plan || info.plan; gid("card").classList.toggle("hd0", plan);')
# filter chips: dots
rep('.f-chip i { font-style: normal; opacity: .72; }', '.f-chip i { font-style: normal; opacity: .72; }\n[data-g="status"] .f-chip::before { content: ""; display: inline-block; width: 9px; height: 9px; margin-right: 7px; border-radius: 50%; vertical-align: -0.5px; background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .55); }\n[data-g="status"] [data-v="available"] { --st-c: var(--st-available); } [data-g="status"] [data-v="reserved"] { --st-c: var(--st-reserved); } [data-g="status"] [data-v="sold"] { --st-c: var(--st-sold); }')
# residence name badge
rep('    rName.textContent = "Residence " + u.num;', '    rName.innerHTML = "Residence " + u.num + \' <span class="rs ST ' + "'" + ' + u.status + \'"><i></i>\' + u.status.charAt(0).toUpperCase() + u.status.slice(1) + "</span>";') if False else None
rep('    rName.textContent = "Residence " + u.num;', '    rName.innerHTML = "Residence " + u.num + \'<span class="rs \' + u.status + \'"><i></i>\' + u.status.charAt(0).toUpperCase() + u.status.slice(1) + "</span>";')
rep('#rName { margin: 0; font: 500 20px/1.1 var(--font-display); }',
    '#rName { margin: 0; font: 500 20px/1.1 var(--font-display); display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }\n.rs { display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px 4px 8px; border-radius: 999px; font: 500 11px/1 var(--font-body); letter-spacing: .02em; background: rgba(255, 255, 255, .12); border: 1px solid rgba(255, 255, 255, .34); }\n.rs i { width: 8px; height: 8px; border-radius: 50%; background: var(--st-c); }\n.rs.available { --st-c: var(--st-available); } .rs.reserved { --st-c: var(--st-reserved); } .rs.sold { --st-c: var(--st-sold); }')
# plan screen pill + rows
rep('.p-pill i { width: 10px; height: 10px; border-radius: 50%; background: #5f7d25; }\n.p-pill.na i { background: #a3a3a3; }',
    '.p-pill i { width: 10px; height: 10px; border-radius: 50%; background: var(--st-av-lt); }\n.p-pill.reserved i { background: #a3a9b3; } .p-pill.sold i { background: #e0453c; }')
rep('#pbRows li b i { width: 10px; height: 10px; border-radius: 50%; background: #5f7d25; }\n#pbRows li b i.na { background: #a3a3a3; }',
    '#pbRows li b i { width: 10px; height: 10px; border-radius: 50%; background: var(--st-av-lt); }\n#pbRows li b i.reserved { background: #a3a9b3; } #pbRows li b i.sold { background: #e0453c; }')
rep('var avail = u.status === "available", sea = u.view === "sea", st = avail ? "Available" : "Not available";',
    'var avail = u.status === "available", sea = u.view === "sea", st = u.status.charAt(0).toUpperCase() + u.status.slice(1);')
rep('gid("pAvail").className = "p-pill" + (avail ? "" : " na");', 'gid("pAvail").className = "p-pill" + (avail ? "" : " " + u.status);')
rep("'<i class=\"' + (avail ? \"\" : \"na\") + '\"></i>' + st", "'<i class=\"' + (avail ? \"\" : u.status) + '\"></i>' + st")
# centre the (now shorter) level card on the window
rep('#card { right: var(--m); top: max(56px, calc(50% - 390px * var(--ps)));', '#card { right: var(--m); top: max(56px, calc(50% - 345px * var(--ps)));')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
