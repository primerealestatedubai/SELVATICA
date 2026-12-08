W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)

# button: "View Options (288)" / "Hide Options (288)"
rep('<span id="matchN">Matching Residences</span>', '<span id="matchN">View Options</span>')
rep('title="Show these residences on the building"', 'title="Show the availability of these residences on the building"')
rep('    matchN.textContent = cnt + " Matching Residence" + (cnt === 1 ? "" : "s");', '    matchCnt = cnt; matchText();')
rep('  function updateFilters() {\n    if (!UD) return;', '  var matchCnt = 0;\n  function matchText() { matchN.textContent = (availOn ? "Hide Options" : "View Options") + " (" + matchCnt + ")"; }\n  function updateFilters() {\n    if (!UD) return;')
rep('    stage.style.cursor = "default"; dirty = true;\n  }\n  matchBtn.addEventListener', '    stage.style.cursor = "default"; dirty = true; matchText();\n  }\n  matchBtn.addEventListener')

# building overlay in the status colours: green = at least one available unit in the bay, yellow = reserved only, red = sold only
rep('''        var list = [];
        if (lv) for (var id = 1; id <= UNIT_COUNT; id++) if (UD.types[id].bay === c && isMatch(lv[id])) list.push(lv[id].num);
        r.classList.toggle("off", !list.length); r.querySelector("title").textContent = list.length ? "Level " + n + " \\u00B7 " + BAY_NAMES[c] + " \\u00B7 " + list.join(", ") : "";''',
'''        var list = [], av = 0, rs = 0;
        if (lv) for (var id = 1; id <= UNIT_COUNT; id++) if (UD.types[id].bay === c && isMatch(lv[id])) { var st = lv[id].status; if (st === "available") av++; else if (st === "reserved") rs++; list.push(lv[id].num + " (" + st + ")"); }
        r.classList.toggle("off", !list.length); r.classList.toggle("av", av > 0); r.classList.toggle("rs", av === 0 && rs > 0); r.classList.toggle("sd", av === 0 && rs === 0 && list.length > 0);
        r.querySelector("title").textContent = list.length ? "Level " + n + " \\u00B7 " + BAY_NAMES[c] + " \\u00B7 " + list.join(", ") : "";''')
rep('#availSvg rect.ok { fill: rgb(236, 241, 248); fill-opacity: .34; stroke: rgba(255, 255, 255, .85); stroke-width: .7; }\n#availSvg .row:hover rect.ok { fill-opacity: .5; }',
    '#availSvg rect.ok { fill: rgb(236, 241, 248); fill-opacity: .3; stroke: rgba(255, 255, 255, .7); stroke-width: .7; }\n#availSvg rect.ok.av { fill: rgb(90, 247, 166); stroke: rgba(150, 255, 200, .8); }\n#availSvg rect.ok.rs { fill: rgb(255, 217, 90); stroke: rgba(255, 228, 130, .8); }\n#availSvg rect.ok.sd { fill: rgb(255, 97, 118); stroke: rgba(255, 140, 156, .8); }\n#availSvg .row:hover rect.ok { fill-opacity: .46; }')

# plan box: smaller price, number over its label
rep('#pbPrice { margin: 6px 0 0; font: 500 46px/1 var(--font-display);', '#pbPrice { margin: 6px 0 0; font: 500 36px/1 var(--font-display);')
rep('.pb-stats span { display: flex; flex-direction: column; align-items: flex-start; gap: 6px; }', '.pb-stats span { display: flex; flex-direction: column; align-items: center; gap: 6px; }')

# front card: wider picture
rep('#res { display: grid; grid-template-columns: minmax(0, 1fr) 262px;', '#res { display: grid; grid-template-columns: minmax(0, 1fr) 306px;')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
