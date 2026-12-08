import re
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)

# ---- corner view: no hover spot, no "Click to explore"; the Terrace and Pool pills are the way in
rep('    if (mode === "roof") { spotHover(e); return; }\n', '')
rep('''    if (mode === "roof") {                          // on the corner view, the spot by the fire pit opens the terrace
      if (e.target && e.target.closest && e.target.closest("button")) return;
      var rr = stage.getBoundingClientRect(); if (inSpot(e.clientX - rr.left, e.clientY - rr.top)) goSpot();
      return;
    }
''', '''    if (mode === "roof") return;                    // the Terrace and Pool pills are the way in
    if (mode === "top") {                           // a floor option opens its picture slider
      if (hotArea && !(e.target && e.target.closest && e.target.closest("button"))) openArea(hotArea.name);
      return;
    }
''')
rep('{ id: "pool", t: "Pool", img: "area_pool.webp", dot: [0.200, 0.430], lab: [0.200, 0.275], ic: IC.waves },', '{ id: "pool", t: "Pool", go: "pool", dot: [0.200, 0.430], lab: [0.200, 0.275], ic: IC.waves },')
rep('{ id: "terrace", t: "Terrace", img: "area_terrace.webp", dot: [0.300, 0.575], lab: [0.300, 0.485],', '{ id: "terrace", t: "Terrace", go: "terrace", dot: [0.545, 0.765], lab: [0.545, 0.690],')
rep('var el = document.createElement(r.img ? "button" : "span"); el.className = "rl"; if (r.img) { el.type = "button"; el.addEventListener("click", function () { openArea(r); }); }',
    'var el = document.createElement(r.go ? "button" : "span"); el.className = "rl"; if (r.go) { el.type = "button"; el.addEventListener("click", function () { goSpot(r.go === "pool"); }); }')

# ---- terrace view: the clip lowers the camera, and that is all (no scrolling); the pool: on to the end of the pool view
rep('  function goSpot() {\n    if (mode !== "roof") return;', '  function goSpot(pool) {\n    if (mode !== "roof") return;')
rep('v6.pause(); mode = "spot"; backBtn.classList.add("on"); dirty = true; scrollT = scrollC = 0; scrollStart();',
    'v6.pause(); mode = "spot"; backBtn.classList.add("on"); dirty = true; scrollT = scrollC = 0;\n        if (pool) { scrollLive = true; requestAnimationFrame(scrollTick); scrollT = 0.5; }   // the pool: the footage runs on, fast, to its end (the pool on the left, the loungers on the right)')
rep('function scrollStart() { scrollLive = true; requestAnimationFrame(scrollTick); setTimeout(function () { if (mode === "spot" && scrollT < 0.01) scrollCue.classList.add("on"); }, 400); }\n', '')
rep('    if (mode === "spot") scrollCue.classList.toggle("on", scrollT < 0.01);\n', '')
rep('function scrollBy(dq) { if (mode !== "spot") return false; scrollT = Math.max(0, Math.min(1, scrollT + dq)); return true; }', 'function scrollBy(dq) { return false; }   // no scrolling on these views for now: the picture stays where the click took it')

# ---- green CTA and toggle on the top view
rep('background: linear-gradient(180deg, rgba(40, 48, 58, .60), rgba(24, 30, 38, .54)); border: 1px solid rgba(255, 255, 255, .30);\n  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .24), 0 10px 30px rgba(var(--shade), .32);',
    'background: linear-gradient(180deg, rgba(90, 107, 42, .97), rgba(62, 76, 26, .97)); border: 1px solid rgba(255, 255, 255, .3); color: #f6efe0;\n  box-shadow: 0 10px 28px rgba(10, 30, 20, .34);')
rep('#cta:hover { background: linear-gradient(180deg, rgba(58, 68, 80, .72), rgba(34, 42, 52, .66)); border-color: rgba(255, 255, 255, .55); }', '#cta:hover { filter: brightness(1.15); }')
rep('background: linear-gradient(180deg, rgba(40, 48, 58, .58), rgba(24, 30, 38, .52)); border: 1px solid rgba(255, 255, 255, .26);\n  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .22), 0 8px 26px rgba(var(--shade), .30);',
    'background: linear-gradient(180deg, rgba(90, 107, 42, .97), rgba(62, 76, 26, .97)); border: 1px solid rgba(255, 255, 255, .3);\n  box-shadow: 0 8px 24px rgba(10, 30, 20, .34);')
rep('background: linear-gradient(180deg, rgba(255, 255, 255, .34), rgba(255, 255, 255, .16)); box-shadow: 0 2px 10px rgba(var(--shade), .26), inset 0 1px 0 rgba(255, 255, 255, .45); transition: transform .65s',
    'background: linear-gradient(180deg, #ffffff, #f1ead9); box-shadow: 0 2px 10px rgba(10, 30, 20, .3); transition: transform .65s')
rep('letter-spacing: .18em; text-transform: uppercase; color: var(--cream-dim); transition: color .4s ease; }\n#floorsw button[aria-selected="true"] { color: var(--cream); }\n#floorsw button:hover { color: var(--cream); }',
    'letter-spacing: .18em; text-transform: uppercase; color: rgba(246, 239, 224, .82); transition: color .4s ease; }\n#floorsw button[aria-selected="true"] { color: #46541f; }\n#floorsw button:hover { color: #fff; }\n#floorsw button[aria-selected="true"]:hover { color: #46541f; }')

# ---- picture slider
i = t.index('<div id="apop" class="ov"'); j = t.index('\n', i)
t = t[:i] + '''<div id="apop" class="ov" aria-hidden="true" role="dialog" aria-label="Rooftop area"><button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button><div class="card"><div class="sl"><button class="sl-a" id="slPrev" type="button" aria-label="Previous picture"><svg viewBox="0 0 24 24"><path d="M14.5 5l-7 7 7 7"/></svg></button><div class="sl-view"><div class="sl-track" id="slTrack"></div></div><button class="sl-a" id="slNext" type="button" aria-label="Next picture"><svg viewBox="0 0 24 24"><path d="M9.5 5l7 7-7 7"/></svg></button></div><h3 id="apTitle"></h3></div></div>''' + t[j:]
rep('.ov .x:hover { background: #fff; }', '''.ov .x:hover { background: #fff; }
#apop { -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px); background: rgba(14, 18, 12, .55); }
#apop .x { top: 22px; right: 26px; background: rgba(255, 255, 255, .14); color: #fff; border: 1px solid rgba(255, 255, 255, .45); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); }
#apop .x:hover { background: rgba(255, 255, 255, .28); }''')
rep('''#apop .card { width: min(980px, 92vw); border-radius: 20px; overflow: hidden; background: #f6f0e4; box-shadow: 0 30px 80px rgba(0, 0, 0, .4); }
#apop img { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
#apop h3 { margin: 0; padding: 18px 28px 22px; font: 500 32px/1 var(--font-display); color: #2b2418; }''',
'''#apop .card { width: min(980px, calc(100vw - 190px), calc((100vh - 150px) * 16 / 9)); }
.sl { position: relative; }
.sl-view { overflow: hidden; border-radius: 16px; box-shadow: 0 30px 80px rgba(0, 0, 0, .45); }
.sl-track { display: flex; transition: transform .55s cubic-bezier(.4, 0, .2, 1); }
.sl-track img { flex: none; display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
.sl-a { position: absolute; top: 50%; width: 52px; height: 52px; margin-top: -26px; padding: 0; border-radius: 50%; cursor: pointer; display: flex; align-items: center; justify-content: center; color: #fff; background: rgba(255, 255, 255, .12); border: 1px solid rgba(255, 255, 255, .5); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); transition: background .2s ease; }
.sl-a:hover { background: rgba(255, 255, 255, .26); } #slPrev { left: -76px; } #slNext { right: -76px; }
.sl-a svg { width: 24px; height: 24px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.sl-a:focus-visible, #apop .x:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
#apop h3 { margin: 22px 0 0; text-align: center; font: 500 36px/1 var(--font-display); letter-spacing: .02em; color: #fff; text-shadow: 0 2px 16px rgba(0, 0, 0, .55); }
@media (max-width: 900px) { #apop .card { width: calc(100vw - 28px); } #slPrev { left: 10px; } #slNext { right: 10px; } #apop h3 { font-size: 28px; } }''')
rep('  function openArea(r) { gid("apImg").src = r.img; gid("apTitle").textContent = r.t; apop.classList.add("on"); apop.setAttribute("aria-hidden", "false"); }',
'''  var slI = 0, slN = 3, slTrack = gid("slTrack");
  var AREA_IMG = { "Pool": "area_pool.webp" };                       // a picture for each option; the same one for now, until the real ones arrive
  function slGo(i) { slI = (i % slN + slN) % slN; slTrack.style.transform = "translateX(" + -100 * slI + "%)"; }
  function openArea(name) {
    var src = AREA_IMG[name] || "area_terrace.webp", h = "", k;
    for (k = 0; k < slN; k++) h += '<img src="' + src + '" alt="" draggable="false">';
    slTrack.style.transition = "none"; slTrack.innerHTML = h; slGo(0); void slTrack.offsetWidth; slTrack.style.transition = "";
    gid("apTitle").textContent = name; apop.classList.add("on"); apop.setAttribute("aria-hidden", "false");
  }
  gid("slPrev").addEventListener("click", function () { slGo(slI - 1); }); gid("slNext").addEventListener("click", function () { slGo(slI + 1); });
  window.addEventListener("keydown", function (e) { if (!apop.classList.contains("on")) return; if (e.key === "ArrowRight") { slGo(slI + 1); e.preventDefault(); } else if (e.key === "ArrowLeft") { slGo(slI - 1); e.preventDefault(); } }, true);''')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
