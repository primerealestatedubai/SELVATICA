"""Level 20 (Residence 1805): the way back is as quick as the way there. Living Room clicked from the kitchen plays
kitchen_living20.mp4 (built with living_kitchen20.mp4 by tools/build_walk20_lk.py), then hands over to the walkthrough on the
same living room frame. Either clip starts from any place in the walkthrough that shows its first view.
Needs tools/apply_walk20_lk.py first.  Usage: python3 -B tools/apply_walk20_kl.py <page.html> [more pages...]   (idempotent)"""
import sys
OLD_HEAD = '''  function wQuick(r) {                              // level 20: Kitchen from the living room plays its own clip (the same footage, about 2.5x quicker), then the footage takes over on the same frame
    if (wLvl !== 20 || r !== "kitchen" || !(vlk.readyState >= 3 && vlk.duration)) return false;
    var lp = wE("E02"), to = wE("E04"); if (Math.abs(wTau - lp) > 0.06 || Math.abs(wT * wTotal - wTau) > 0.06) return false;
    var s = wSrc(wItemAt(to - 0.01, 1), 1, to); if (!wReady[wKey(s.el)]) return false;
'''
NEW_HEAD = '''  function wAtView(v) {                              // is the footage standing on view v (anywhere in the files)?
    var NM = WNODE[wLvl] || {}, hit = false;
    wItems.forEach(function (it) { var ab = (NM[it.id] || "").split(">"); if ((ab[0] === v && Math.abs(wTau - it.t0) < 0.06) || (ab[1] === v && Math.abs(wTau - it.t0 - it.d) < 0.06)) hit = true; });
    return hit;
  }
  function wQuick(r) {                              // level 20: Kitchen from the living room, and Living Room from the kitchen, play their own clips (the same footage, about 2.5x quicker), then the footage takes over on the same frame
    if (wLvl !== 20) return false;
    var Q = r === "kitchen" ? { v: document.getElementById("vlk"), from: "living", to: wE("E04") } : r === "living" ? { v: document.getElementById("vkl"), from: "kitchen", to: wE("E02") } : null;
    if (!Q || !(Q.v.readyState >= 3 && Q.v.duration) || Math.abs(wT * wTotal - wTau) > 0.06 || !wAtView(Q.from)) return false;
    var vlk = Q.v, to = Q.to;
    var s = wSrc(wItemAt(to - 0.01, 1), 1, to); if (!wReady[wKey(s.el)]) return false;
'''
R = [
 (OLD_HEAD, NEW_HEAD),
 ('    wTau = to; wT = to / wTotal; s.el.pause(); wSeek(s.el, s.t);     // the footage waits on the kitchen frame under the clip\n',
  '    wTau = to; wT = to / wTotal; s.el.pause(); wSeek(s.el, s.t);     // the footage waits on the clip\'s last frame under it\n'),
 ('  vlk.setAttribute("data-src", "living_kitchen20.mp4"); vlk.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vlk, voutro.nextSibling);\n',
  '  vlk.setAttribute("data-src", "living_kitchen20.mp4"); vlk.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vlk, voutro.nextSibling);\n'
  '  var vkl = document.createElement("video"); vkl.id = "vkl"; vkl.className = "vid"; vkl.muted = true; vkl.setAttribute("muted", ""); vkl.setAttribute("playsinline", ""); vkl.playsInline = true; vkl.preload = "none"; vkl.setAttribute("aria-hidden", "true");   // and the way back, kitchen > living room\n'
  '  vkl.setAttribute("data-src", "kitchen_living20.mp4"); vkl.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vkl, vlk.nextSibling);\n'),
 ('.concat(WA).concat([wsnap, vintro, voutro, vlk]).forEach(', '.concat(WA).concat([wsnap, vintro, voutro, vlk, vkl]).forEach('),
 ('    if (lv === 20) [vintro, voutro, vlk].forEach(function (vx) {', '    if (lv === 20) [vintro, voutro, vlk, vkl].forEach(function (vx) {'),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if 'function wAtView(' in s:
        a = '{ v: vlk, from: "living"'
        if a in s:   # first version: the local vlk shadowed the element
            s = s.replace('{ v: vlk, from: "living", to: wE("E04") } : r === "living" ? { v: vkl, from: "kitchen", to: wE("E02") }', '{ v: document.getElementById("vlk"), from: "living", to: wE("E04") } : r === "living" ? { v: document.getElementById("vkl"), from: "kitchen", to: wE("E02") }'); open(p, "w", encoding="utf-8").write(s); print(p, "fixed")
        else: print(p, "already applied")
        continue
    for a, b in R:
        assert s.count(a) == 1, (p, a[:70], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "updated")
