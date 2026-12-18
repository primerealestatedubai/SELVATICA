"""Level 20 (Residence 1805): a click on Kitchen from the living room plays living_kitchen20.mp4 (the same footage, ~2.5x quicker,
built by tools/build_walk20_lk.py) over the walkthrough, then hands over to the walkthrough on the very same kitchen frame.
Usage: python3 -B tools/apply_walk20_lk.py <page.html> [more pages...]   (idempotent)"""
import sys
R = [
 ('  voutro.setAttribute("data-src", "living_plan20.mp4"); voutro.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(voutro, vintro.nextSibling);\n',
  '  voutro.setAttribute("data-src", "living_plan20.mp4"); voutro.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(voutro, vintro.nextSibling);\n'
  '  var vlk = document.createElement("video"); vlk.id = "vlk"; vlk.className = "vid"; vlk.muted = true; vlk.setAttribute("muted", ""); vlk.setAttribute("playsinline", ""); vlk.playsInline = true; vlk.preload = "none"; vlk.setAttribute("aria-hidden", "true");   // level 20: living room > kitchen, quicker than the footage can be driven\n'
  '  vlk.setAttribute("data-src", "living_kitchen20.mp4"); vlk.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vlk, voutro.nextSibling);\n'),
 ('.concat(WA).concat([wsnap, vintro, voutro]).forEach(', '.concat(WA).concat([wsnap, vintro, voutro, vlk]).forEach('),
 ('    if (lv === 20) [vintro, voutro].forEach(function (vx) {', '    if (lv === 20) [vintro, voutro, vlk].forEach(function (vx) {'),
 ('    if (wTele) return;\n    var pl = wPlan(r);\n',
  '    if (wTele) return;\n    if (wQuick(r)) return;\n    var pl = wPlan(r);\n'),
 ('  function jumpRoom(r) {',
  '  function wQuick(r) {                              // level 20: Kitchen from the living room plays its own clip (the same footage, about 2.5x quicker), then the footage takes over on the same frame\n'
  '    if (wLvl !== 20 || r !== "kitchen" || !(vlk.readyState >= 3 && vlk.duration)) return false;\n'
  '    var lp = wE("E02"), to = wE("E04"); if (Math.abs(wTau - lp) > 0.06 || Math.abs(wT * wTotal - wTau) > 0.06) return false;\n'
  '    var s = wSrc(wItemAt(to - 0.01, 1), 1, to); if (!wReady[wKey(s.el)]) return false;\n'
  '    var t0 = performance.now();\n'
  '    wGoal = r; setSub(subOf(r)); wPath = null; wFast = false; wTele = true; if (wAct) wAct.pause();\n'
  '    try { vlk.currentTime = 0; } catch (e) {}\n'
  '    vlk.playbackRate = 1; vlk.style.opacity = 1; dirty = true; var pr = vlk.play(); if (pr && pr.catch) pr.catch(function () {});\n'
  '    wTau = to; wT = to / wTotal; s.el.pause(); wSeek(s.el, s.t);     // the footage waits on the kitchen frame under the clip\n'
  '    function done() { requestAnimationFrame(function () { requestAnimationFrame(function () { vlk.pause(); vlk.style.opacity = 0; dirty = true; wTele = false; wGoal = ""; }); }); }\n'
  '    (function run() {\n'
  '      if (!tour) { vlk.pause(); vlk.style.opacity = 0; wTele = false; return; }\n'
  '      var end = vlk.ended || vlk.currentTime >= vlk.duration - 0.04;\n'
  '      if (!end && performance.now() - t0 < 8000) { dirty = true; requestAnimationFrame(run); return; }\n'
  '      vlk.pause();\n'
  '      (function land() {\n'
  '        if (!tour) { vlk.style.opacity = 0; wTele = false; return; }\n'
  '        if (wAt(s.el, s.t) || performance.now() - t0 > 12000) { wShow(s.el); dirty = true; done(); return; }\n'
  '        if (!s.el.seeking && !wAt(s.el, s.t)) wSeek(s.el, s.t); dirty = true; requestAnimationFrame(land);\n'
  '      })();\n'
  '    })();\n'
  '    return true;\n'
  '  }\n'
  '  function jumpRoom(r) {'),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if 'function wQuick(' in s:
        print(p, "already applied"); continue
    for a, b in R:
        assert s.count(a) == 1, (p, a[:70], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "updated")
