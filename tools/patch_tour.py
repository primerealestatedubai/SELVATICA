W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)

# --- CSS: sub bar + snapshot canvas
rep('.tb-sep { align-self: stretch;', '''#tbar:not(.sub) .tb.sm, #tbar:not(.sub) .tb-cv { display: none; } #tbar.sub .tb.mn { display: none; }
.tb-cv { flex: none; align-self: center; display: inline-flex; align-items: center; gap: 8px; padding: 13px 20px 13px 15px; border-radius: 999px; border: 1px solid rgba(255, 255, 255, .55); background: rgba(255, 255, 255, .14); color: inherit; font: 500 15px/1 var(--font-body); cursor: pointer; white-space: nowrap; transition: background .2s ease; }
.tb-cv:hover { background: rgba(255, 255, 255, .26); } .tb-cv svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; } .tb-cv:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
#wsnap { transition: opacity .45s ease; z-index: 1; }
.tb-sep { align-self: stretch;''')

# --- snapshot canvas, laid out like the videos
rep('  var WV = WSETS[30].V, WR = WSETS[30].R;\n', '''  var WV = WSETS[30].V, WR = WSETS[30].R;
  var wsnap = document.createElement("canvas"); wsnap.id = "wsnap"; wsnap.className = "vid"; wsnap.setAttribute("aria-hidden", "true");   // a still of the picture being left: it fades away over the new one when the tour jumps
  (function () { var l = WSETS[20].R.length ? WSETS[20].R : WSETS[30].R, e = l[l.length - 1]; if (e) e.parentNode.insertBefore(wsnap, e.nextSibling); })();
''')
rep('availSvg].concat(WA).forEach(function (v) { v.style.width', 'availSvg].concat(WA).concat([wsnap]).forEach(function (v) { v.style.width')

# --- engine: back-run speed, blocked scroll while teleporting, arrival clears the goal
rep('var cap = wBack ? 12 : wFast ? 9 :', 'var cap = wBack ? 4.5 : wFast ? 9 :')
rep('      if (wFast && Math.abs(wT * wTotal - wTau) < 0.15) wFast = false;', '      if (wFast && Math.abs(wT * wTotal - wTau) < 0.15) { wFast = false; wGoal = ""; }')
rep('function wBy(dq) { if (mode !== "floor" || !wLive || planGate) return false; wFast = false;', 'function wBy(dq) { if (mode !== "floor" || !wLive || planGate || wTele) return false; wFast = false; wGoal = "";')
rep('var wFast = false, planGate = false, tour = false, curScr = "";', 'var wFast = false, planGate = false, tour = false, curScr = "", wTele = false, wGoal = "";')

# --- rooms
rep('''C08: "master", C09: "master", C10: "master", C11: "master", C12: "master", C13: "master", C14: "living"''', '''C08: "master", C09: "master", C10: "closet", C11: "closet", C12: "washroom", C13: "washroom", C14: "living"''')
rep('''E07: "master", E08: "master", E09: "master", E10: "master", E11: "master", E14: "master"''', '''E07: "master", E08: "closet", E09: "closet", E10: "washroom", E11: "washroom", E14: "master"''')
rep('''["master", "Master Bedroom", "tb30_master.webp", "C08"]],''', '''["master", "Master Bedroom", "tb30_master.webp", "C08"]], sub: [["closet", "Closet", "tb30_closet.webp"], ["washroom", "Washroom", "tb30_wash.webp"]],''')
rep('''["bed2", "Bedroom 2", "tb20_bed2.webp", "E16"]],''', '''["bed2", "Bedroom 2", "tb20_bed2.webp", "E16"]], sub: [["closet", "Closet", "tb20_closet.webp"], ["washroom", "Washroom", "tb20_wash.webp"]],''')

# --- the tour functions
i0 = t.index('  function backOverview() {')
i1 = t.index('  function backClick() {')
t = t[:i0] + '''  function wE(id) { for (var i = 0; i < wItems.length; i++) if (wItems[i].id === id) return wItems[i].t0 + wItems[i].d; return 0; }
  function wTeleport(pos, dir, then) {               // a fade to another place in the walkthrough: a still of the picture stays up, the footage is moved, the still fades out
    if (Math.abs(wTau - pos) < 0.12) { then(); return; }
    var s = wSrc(wItemAt(pos, dir), dir, pos), src = wAct, c = wsnap;
    if (!src || !wReady[wKey(s.el)]) { then(); return; }
    var w = src.videoWidth || 1280, h = src.videoHeight || 720;
    if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    try { c.getContext("2d").drawImage(src, 0, 0, w, h); } catch (e) {}
    c.style.transition = "none"; c.style.opacity = 1; void c.offsetWidth; c.style.transition = "";
    wTele = true; wFast = false; wTau = pos; wT = pos / wTotal; src.pause(); wSeek(s.el, s.t);
    var t0 = performance.now();
    (function wait() {
      if (wAt(s.el, s.t) || performance.now() - t0 > 2500) {
        wShow(s.el); dirty = true; c.style.opacity = 0;
        setTimeout(function () { wTele = false; then(); }, 400);
        return;
      }
      requestAnimationFrame(wait);
    })();
  }
  function backOverview() {                          // Back to Residence overview: fade to the first picture of the apartment (the front door), then the flight back to the plan; nothing in between plays
    if (!tour || mode !== "floor" || wTele) return;
    tour = false; tbar.classList.remove("on"); wFast = false; wGoal = "";
    function done() { wBack = false; wTau = 0; wT = 0; wHome(); mode = "floor"; showPlanScreen(); }
    if (wT > 0.996 && wTau / wTotal > 0.996) { wT = wTau = 0; done(); return; }
    mode = "wback"; backBtn.classList.remove("on");
    function rewind() { wT = 0; wBack = true; (function settle() { if (wTau > 0.06) { requestAnimationFrame(settle); return; } done(); })(); }
    var E1 = wItems[0].t0 + wItems[0].d;
    if (wTau > E1 + 0.3) wTeleport(E1, -1, rewind); else rewind();
  }
''' + t[i1:]

i0 = t.index('  function tourBuild(lv) {')
i1 = t.index('  gid("pbTour").addEventListener("click", enterTour);')
t = t[:i0] + '''  function tourBuild(lv) {
    var R = ROOMS[lv], u = planUnit(lv), h = '<button type="button" class="tb-cv"><svg viewBox="0 0 24 24"><path d="M14.5 6l-6 6 6 6"/></svg>Complete View</button>';
    R.list.forEach(function (r) { h += '<button type="button" class="tb mn" data-r="' + r[0] + '"><span class="im"><img src="' + r[2] + '" alt="" draggable="false"></span><span>' + r[1] + "</span></button>"; });
    R.sub.forEach(function (r) { h += '<button type="button" class="tb sm" data-r="' + r[0] + '"><span class="im"><img src="' + r[2] + '" alt="" draggable="false"></span><span>' + r[1] + "</span></button>"; });
    h += '<i class="tb-sep"></i><div class="tb-info"><em>' + (u ? u.beds + (u.beds === 1 ? " Bedroom" : " Bedrooms") : "") + "</em><b>" + (u ? u.total + " m²" : "") + "</b></div>";
    tbar.innerHTML = h; setSub(false); wGoal = "";
  }
  function setSub(b) { tbar.classList.toggle("sub", !!b); }
  // where a click on a room takes the footage: the target, a range from which it simply runs there, and the place to fade to when the visitor is elsewhere
  var ROUTES = {
    30: { living: { to: "C01", direct: [0, "C01"] }, dining: { to: "C03", hub: "C01", direct: [0, "C05"] }, kitchen: { to: "C05", hub: "C06", direct: ["C03", "C06"] },
          master: { to: "C08", hub: "C06", hub2: "C09", direct: ["C05", "C10"] }, closet: { to: "C10", hub: "C09", direct: ["C08", "C11"] }, washroom: { to: "C12", hub: "C11", direct: ["C10", "C13"] } },
    20: { living: { to: "E02", direct: [0, "E02"] }, dining: { to: "E03", hub: "E02", direct: [0, "E04"] }, kitchen: { to: "E04", hub: "E03", direct: ["E03", "E05"] },
          master: { to: "E06", hub: "E05", hub2: "E07", direct: ["E04", "E09"] }, closet: { to: "E08", hub: "E07", direct: ["E06", "E09"] }, washroom: { to: "E10", hub: "E09", direct: ["E08", "E11"] },
          bed2: { to: "E16", hub: "E15", direct: ["E15", "E17"] } }
  };
  function wRoute(r) {
    var R = (ROUTES[wLvl] || {})[r]; if (!R) return null;
    var to = wE(R.to), lo = R.direct[0] === 0 ? 0 : wE(R.direct[0]), hi = wE(R.direct[1]);
    if (wTau >= lo - 0.05 && wTau <= hi + 0.05) return { tp: null, to: to };
    var hub = R.hub ? wE(R.hub) : to; if (R.hub2 && wTau > hi) hub = wE(R.hub2);
    return { tp: hub, to: to };
  }
  function jumpRoom(r) {                             // a click on a room: the quickest way there (never the whole walk); only the scroll plays the walk through
    if (wTele || !tour) return;
    var rt = wRoute(r); if (!rt) return;
    wGoal = r; setSub(r === "master" || r === "closet" || r === "washroom");
    function go() { if (Math.abs(rt.to - wTau) > 0.05) { wFast = true; wT = rt.to / wTotal; } else wGoal = ""; }
    if (rt.tp === null) { go(); return; }
    wTeleport(rt.tp, rt.to >= rt.tp ? 1 : -1, go);
  }
  tbar.addEventListener("click", function (e) {
    if (!tour) return; var t = e.target;
    if (t.closest && t.closest(".tb-cv")) { setSub(false); return; }
    var b = t.closest && t.closest(".tb"); if (b) jumpRoom(b.getAttribute("data-r"));
  });
  function tourSync() {                              // the thumbnail of the room the footage is in (or is on its way to); in the master bedroom the bar offers its closet and washroom
    if (!tour) return;
    var it = wItems[wItemAt(Math.max(0, wTau - 0.04), 1)], r = wGoal && (wTele || wFast) ? wGoal : (it ? ROOMS[wLvl].of[it.id] : "");
    if (r && r !== curRoom) {
      curRoom = r; setSub(r === "master" || r === "closet" || r === "washroom");
      [].forEach.call(tbar.children, function (b) { if (b.classList.contains("tb")) b.classList.toggle("on", b.getAttribute("data-r") === r); });
    }
  }
''' + t[i1:]
open(W + 'artifact_tpl.html', 'w').write(t)
print("ok")
