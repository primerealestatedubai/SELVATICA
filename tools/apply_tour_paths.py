# Tour room clicks follow the footage wherever the clips connect: a click plays the shortest chain of clips to the room
# (forwards, or a clip played backwards), through the hallway / the two-door frame, instead of a fade. Only a way longer than
# W_MAXRUN seconds of footage still fades, to the start of the last clip. Usage: python3 apply_tour_paths.py FILE [FILE...]
import sys
JS_GRAPH = r'''
  // The views each clip starts and ends on (checked frame by frame: the same view in different clips is the same picture), and the view of each room.
  // A click on a room plays the shortest chain of clips there, through these views, forwards or backwards; it fades only when that chain is longer than W_MAXRUN.
  var W_MAXRUN = 22, W_SPLICE = 0.4;
  var WNODE = {
    30: { E01: "door>living", E02: "living>dining", E03: "dining>kitchen", E04: "kitchen>X", E05: "X>hall", E06: "hall>master", E07: "master>doors", E08: "doors>closet", E09: "closet>doors", E10: "doors>washroom", E11: "washroom>doors", E14: "doors>master", E15: "master>hall", E16: "hall>bed2", E17: "bed2>hall", E18: "hall>X", E19: "X>kitchen", E20: "kitchen>dining", E21: "dining>living", E22: "living>door" },
    20: { E01: "P>Q", E02: "Q>living", E03: "living>dining", E04: "dining>kitchen", K1: "kitchen>island", K2: "island>kitchen", E05: "kitchen>dining", E06: "dining>master", E07: "master>doors", E08: "doors>closet", E09: "closet>doors", E10: "doors>washroom", E11: "washroom>doors", E14: "doors>master", E15: "master>dining", E16: "dining>bed2", E17: "bed2>dining", E18: "dining>living", E19: "living>Q", E20: "Q>P" }
  };
  var wPath = null;                                  // the legs still to play: { from, to, stop } positions on the walkthrough; stop = ease out at its end (a turn-around, or a seek in the same file)
  function wPlan(r) {                                // the shortest chain of clips from where the footage is to room r: a list of moves { from, to } (positions), or null
    var NM = WNODE[wLvl]; if (!NM) return null;
    var pts = {}, nodeAt = {}, moves = [];
    wItems.forEach(function (it) {
      var ab = (NM[it.id] || "").split(">"); if (ab.length < 2) return;
      var p0 = it.t0.toFixed(3), p1 = (it.t0 + it.d).toFixed(3);
      nodeAt[p0] = ab[0]; nodeAt[p1] = ab[1]; pts[p0] = it.t0; pts[p1] = it.t0 + it.d;
      moves.push({ a: p0, b: p1, c: it.d }); moves.push({ a: p1, b: p0, c: it.d + 0.05 });   // a clip played backwards costs a hair more, so forward chains win ties
    });
    var keys = Object.keys(pts), dist = {}, prev = {}, done = {}, start = "S";
    keys.forEach(function (k) { dist[k] = Infinity; });
    var near = null; keys.forEach(function (k) { if (Math.abs(pts[k] - wTau) < 0.06) near = k; });
    if (near) dist[near] = 0;
    else {                                           // in the middle of a clip: finish it either way
      var i = wItemAt(wTau, 1), it = wItems[i], p0 = it.t0.toFixed(3), p1 = (it.t0 + it.d).toFixed(3);
      dist[p1] = it.t0 + it.d - wTau; prev[p1] = { k: start, from: wTau, to: it.t0 + it.d };
      dist[p0] = Math.min(dist[p0], wTau - it.t0 + 0.05); if (dist[p0] === wTau - it.t0 + 0.05) prev[p0] = { k: start, from: wTau, to: it.t0 };
    }
    for (;;) {
      var u = null; keys.forEach(function (k) { if (!done[k] && dist[k] < Infinity && (u === null || dist[k] < dist[u])) u = k; });
      if (u === null) break; done[u] = true;
      if (nodeAt[u] === r) {                         // arrived: the moves back to the start
        var out = [], k = u; while (prev[k]) { out.unshift(prev[k]); k = prev[k].k; } return { moves: out, cost: dist[u] };
      }
      keys.forEach(function (k) { if (k !== u && nodeAt[k] === nodeAt[u] && dist[u] + W_SPLICE < dist[k]) { dist[k] = dist[u] + W_SPLICE; prev[k] = { k: u, splice: true }; } });   // the same view elsewhere in the files
      moves.forEach(function (m) { if (m.a === u && dist[u] + m.c < dist[m.b]) { dist[m.b] = dist[u] + m.c; prev[m.b] = { k: u, from: pts[m.a], to: pts[m.b] }; } });
    }
    return null;
  }
  function wLegs(moves) {                            // moves to legs: joined where one runs straight on into the next; marks where the footage must ease out
    var L = [];
    moves.forEach(function (m) {
      if (m.splice) return;
      var last = L[L.length - 1], d = m.to > m.from ? 1 : -1;
      if (last && Math.abs(last.to - m.from) < 0.001 && (last.to > last.from ? 1 : -1) === d) last.to = m.to; else L.push({ from: m.from, to: m.to });
    });
    L.forEach(function (g, i) {
      var n = L[i + 1]; if (!n) { g.stop = true; return; }
      var d = g.to > g.from ? 1 : -1, nd = n.to > n.from ? 1 : -1;
      var a = wSrc(wItemAt(g.to - d * 0.01, d), d, g.to), b = wSrc(wItemAt(n.from, nd), nd, n.from);
      g.stop = d !== nd || (a.el === b.el && Math.abs(a.t - b.t) > 0.06);   // a turn-around, or a jump inside the same file (a seek): ease into it
    });
    return L;
  }
  function wRest() {                                 // footage still to play before the next place the footage eases out
    var s = 0; if (!wPath) return 0;
    for (var i = 0; i < wPath.length - 1 && !wPath[i].stop; i++) s += Math.abs(wPath[i + 1].to - wPath[i + 1].from);
    return s;
  }
  function wPathReady(L) { for (var i = 0; i < L.length; i++) { var lo = Math.min(L[i].from, L[i].to), hi = Math.max(L[i].from, L[i].to); for (var j = 0; j < wItems.length; j++) { var it = wItems[j]; if (it.t0 + it.d > lo + 0.01 && it.t0 < hi - 0.01) { if (!wReady["F" + it.seg] || !wReady["R" + it.seg]) return false; } } } return true; }
'''
OLD_JUMP = '''    var rt = wRoute(r); if (!rt) return;
    wGoal = r; setSub(subOf(r));
    function go() { if (Math.abs(rt.to - wTau) > 0.05) { wFast = true; wT = rt.to / wTotal; } else wGoal = ""; }
    if (rt.tp === null) { var d = rt.to - wTau; if (Math.abs(d) > W_GLIDE + 2.1) wTeleport(rt.to - (d > 0 ? 1 : -1) * W_GLIDE, d > 0 ? 1 : -1, go); else go(); return; }
    wTeleport(rt.tp, rt.to >= rt.tp ? 1 : -1, go);'''
NEW_JUMP = '''    var pl = wPlan(r);
    if (pl) {                                        // follow the footage there: the chain of clips, or (a long way) a fade to the start of its last clip
      wGoal = r; setSub(subOf(r)); wPath = null;
      if (!pl.moves.length) { wGoal = ""; return; }
      var legs = wLegs(pl.moves);
      function run(L) { wPath = L; wFast = true; wRampT = performance.now(); if (Math.abs(wTau - L[0].from) > 0.001) wTau = L[0].from; wT = L[0].to / wTotal; }   // (the route may start from the same view elsewhere in the files)
      if (pl.cost <= W_MAXRUN && wPathReady(legs)) { run(legs); return; }
      var lm = pl.moves[pl.moves.length - 1], last = [{ from: lm.from, to: lm.to, stop: true }];
      wTeleport(lm.from, lm.to >= lm.from ? 1 : -1, function () { run(last); });
      return;
    }
    var rt = wRoute(r); if (!rt) return;
    wGoal = r; setSub(subOf(r));
    function go() { if (Math.abs(rt.to - wTau) > 0.05) { wFast = true; wT = rt.to / wTotal; } else wGoal = ""; }
    if (rt.tp === null) { var d = rt.to - wTau; if (Math.abs(d) > W_GLIDE + 2.1) wTeleport(rt.to - (d > 0 ? 1 : -1) * W_GLIDE, d > 0 ? 1 : -1, go); else go(); return; }
    wTeleport(rt.tp, rt.to >= rt.tp ? 1 : -1, go);'''
def run(p):
    s = open(p, encoding='utf-8').read()
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, (p, a[:90], s.count(a)); s = s.replace(a, b)
    rep('  function jumpRoom(r) {', JS_GRAPH + '  function jumpRoom(r) {')
    rep(OLD_JUMP, NEW_JUMP)
    # wTick: at the end of a leg, go on with the next one (a jump to the same view elsewhere in the files is just a new position)
    rep('    var tgt = Math.min(wT * wTotal, wLimit()), err = tgt - wTau, ad = Math.abs(err);\n    if (ad > (wMoving ? 0.03 : 0.07)) { wMoving = true; wMove(err > 0 ? 1 : -1, ad); }',
        '    if (wPath && wPath.length > 1 && !wTele && Math.abs(wPath[0].to - wTau) < 0.035) {   // the end of a leg: on to the next, from the same view (maybe elsewhere in the files)\n'
        '      var lg = wPath.shift(); if (lg.stop) wRampT = performance.now(); wTau = wPath[0].from; wT = wPath[0].to / wTotal;\n'
        '    }\n'
        '    var tgt = Math.min(wT * wTotal, wLimit()), err = tgt - wTau, ad = Math.abs(err);\n'
        '    if (ad > (wMoving ? 0.03 : 0.07)) { wMoving = true; wMove(err > 0 ? 1 : -1, ad + (wFast ? wRest() : 0)); }')
    rep('      if (wFast && Math.abs(wT * wTotal - wTau) < 0.035) wFast = false;',
        '      if (wFast && Math.abs(wT * wTotal - wTau) < 0.035 && !(wPath && wPath.length > 1)) { wFast = false; wPath = null; }')
    # the ramp from a stop applies at the start of a route and after an eased stop, not when another file takes over mid-route
    rep('    if (el.paused) wRampT = performance.now();', '    if (el.paused && !wPath) wRampT = performance.now();')
    # look ahead along the route: park the file the next leg starts in, and hand over a hair before the leg ends
    rep('''    var bound = dir > 0 ? it.t0 + it.d : it.t0, j = i + dir;
    if (j >= 0 && j < wItems.length) {''', '''    var bound = dir > 0 ? it.t0 + it.d : it.t0, j = i + dir;
    if (wPath && wPath.length > 1 && Math.abs(wPath[0].to - bound) < 0.01) {   // this clip ends the leg: the next leg may start elsewhere
      var nl = wPath[1], nd = nl.to > nl.from ? 1 : -1, s3 = wSrc(wItemAt(nl.from, nd), nd, nl.from), lft = Math.abs(bound - wTau);
      if (s3.el !== el) { if (lft < 1.0 + 0.7 * rate) wPark(s3); if (lft <= 0.05 + 0.03 * rate) { wTau = bound; el.pause(); } }
      j = -1;
    }
    if (j >= 0 && j < wItems.length) {''')
    # scrolling, the back button and fades drop the route
    rep('function wBy(dq) { if (mode !== "floor" || !wLive || planGate || wTele) return false; wFast = false; wGoal = "";',
        'function wBy(dq) { if (mode !== "floor" || !wLive || planGate || wTele) return false; wFast = false; wGoal = ""; wPath = null;')
    rep('    tour = false; tbar.classList.remove("on"); tbHint.classList.remove("on"); wFast = false; wGoal = "";',
        '    tour = false; tbar.classList.remove("on"); tbHint.classList.remove("on"); wFast = false; wGoal = ""; wPath = null;')
    rep('    wTele = true; wFast = false; wTau = pos; wT = pos / wTotal; src.pause(); wSeek(s.el, s.t);',
        '    wTele = true; wFast = false; wPath = null; wTau = pos; wT = pos / wTotal; src.pause(); wSeek(s.el, s.t);')
    open(p, 'w', encoding='utf-8').write(s); print('ok', p)
for p in sys.argv[1:]: run(p)
