W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)

# a. level card text: left aligned again (image size untouched)
rep('justify-content: center; align-items: center; text-align: center; } #rRows li { justify-content: center; } }', 'justify-content: center; } }')

# b. blue glass CTAs (no hover inversion)
GL = 'background: linear-gradient(180deg, rgba(58, 110, 172, .66), rgba(30, 72, 128, .66)); border: 1px solid rgba(190, 215, 245, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 4px 14px rgba(8, 22, 48, .28); -webkit-backdrop-filter: blur(12px) saturate(1.2); backdrop-filter: blur(12px) saturate(1.2);'
rep('background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .8); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); transition: opacity .45s ease, background .2s ease; }\n#req:hover { background: rgba(255, 255, 255, .24); }',
    GL + ' transition: opacity .45s ease; }\n#req:hover { color: #fff; }')
rep('background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .8); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); transition: opacity .45s ease, background .2s ease; }\n.nb:hover { background: rgba(255, 255, 255, .24); }',
    GL + ' transition: opacity .45s ease; }\n.nb:hover { color: #fff; }')
rep('#stage.wbg #req { color: var(--ink); background: rgba(255, 255, 255, .6); border-color: rgba(43, 33, 24, .55); }\n#stage.wbg #req:hover { background: rgba(255, 255, 255, .9); }\n', '')
rep('color: var(--olive); background: rgba(255, 255, 255, .6); border: 1.5px solid var(--olive); white-space: nowrap; transition: background .2s ease, color .2s ease; }',
    'color: #fff; ' + GL + ' white-space: nowrap; }')
rep('#pccBtn:hover { background: var(--olive); color: #f6efe0; }', '#pccBtn:hover { color: #fff; }')
rep('background: transparent; color: #f6efe0; border: 1.5px solid rgba(246, 239, 224, .75); font: 500 16px/1 var(--font-body); letter-spacing: .02em; transition: background .2s ease, color .2s ease; }\n#pcReq:hover { background: #f6efe0; color: #46541f; }',
    'color: #fff; ' + GL + ' font: 500 16px/1 var(--font-body); letter-spacing: .02em; }\n#pcReq:hover { color: #fff; }')

# c. sold: muted reddish-pink
rep('--st-sold: #e24848;', '--st-sold: #cc6577;')
rep('--st-sd-lt: #e0453c;', '--st-sd-lt: #bf5468;')
rep('.u.sold path { fill: rgba(226, 72, 72, .24); stroke: rgba(236, 100, 100, .9); }', '.u.sold path { fill: rgba(204, 101, 119, .26); stroke: rgba(226, 132, 150, .9); }')
rep('.u.sold text { fill: rgba(255, 220, 226, .9); }', '.u.sold text { fill: rgba(255, 228, 233, .92); }')
rep('.u.sel.sold path { fill: rgba(226, 72, 72, .55); stroke: #ffe0e0; }', '.u.sel.sold path { fill: rgba(204, 101, 119, .58); stroke: #ffe4ea; }')
rep('.sw.sd { border-color: rgba(236, 100, 100, .9); background: rgba(226, 72, 72, .4); }', '.sw.sd { border-color: rgba(226, 132, 150, .9); background: rgba(204, 101, 119, .45); }')
rep('#availSvg rect.ok.sd { fill: rgb(226, 72, 72); stroke: rgba(240, 130, 130, .85); }', '#availSvg rect.ok.sd { fill: rgb(204, 101, 119); stroke: rgba(232, 150, 166, .85); }')

# d. hide Front/Left/Rear/Right for now
rep('#viewsw { position: absolute;', '#viewsw { display: none !important; position: absolute;')

# f. overlay: three boxes per floor (one per bay), green if any matching unit is available, else yellow if reserved, else pink-red
rep('AVAIL_COLS = 9', 'AVAIL_COLS = 3')
i0 = t.index('  function refreshOverlay() {')
i1 = t.index('  function availSet(on) {')
t = t[:i0] + '''  function refreshOverlay() {                      // three blocks per floor (one per bay): green if any matching unit there is available, else yellow if one is reserved, else red
    if (!UD) return;
    ovRows.forEach(function (cells, k) {
      var n = bands[k].n, lv = ULV[n];
      [].forEach.call(cells, function (r, c) {
        var list = [], av = 0, rs = 0, id, st;
        if (lv) for (id = 1; id <= UNIT_COUNT; id++) if (UD.types[id].bay === c && isMatch(lv[id])) { st = lv[id].status; if (st === "available") av++; else if (st === "reserved") rs++; list.push(lv[id].num + " (" + st + ")"); }
        r.classList.toggle("off", !list.length); r.classList.toggle("av", av > 0); r.classList.toggle("rs", !av && rs > 0); r.classList.toggle("sd", !av && !rs && list.length > 0);
        r.querySelector("title").textContent = list.length ? "Level " + n + " \\u00B7 " + BAY_NAMES[c] + " \\u00B7 " + list.join(", ") : "";
      });
    });
  }
''' + t[i1:]
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
