import re,sys
p='site2/artifact_tpl.html'; s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
# 1. video preload: only clip 1 eagerly, the rest queued by script (flight clips first)
for vid in ['v2','v6','v8','v3','v5','v7']:
    s,n=re.subn(r'(<video id="%s" [^>]*?)preload="(?:auto|metadata)"'%vid, r'\1preload="none"', s); assert n==1,vid
# 2. loading pill
rep('<div id="scrollCue" aria-hidden="true">','<div id="ldCue" aria-hidden="true">Loading</div>\n  <div id="scrollCue" aria-hidden="true">')
rep('#scrollCue.on { opacity: 1; }','''#scrollCue.on { opacity: 1; }
#ldCue { position: absolute; left: 50%; bottom: max(34px, env(safe-area-inset-bottom, 0px)); z-index: 7; transform: translateX(-50%); display: flex; align-items: center; gap: 12px; padding: 11px 20px 11px 16px; border-radius: 99px; background: rgba(20, 16, 12, .55); color: #fff; pointer-events: none; opacity: 0; transition: opacity .35s ease; font: 500 10px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; }
#ldCue.on { opacity: 1; }
#ldCue::before { content: ""; width: 13px; height: 13px; border-radius: 50%; border: 1.5px solid rgba(255, 255, 255, .35); border-top-color: #fff; animation: ldspin .8s linear infinite; }
@keyframes ldspin { to { transform: rotate(360deg); } }''')
# 3. seekTo with loading gate
old=s[s.index('  function seekTo(el, t) {'):s.index('  // Lay out the picture, the two clips')]
new='''  // ---- Loading. Only clip 1 is fetched at once; the flight clips follow, then the walkthrough of the level on show, then the rest. Anything the visitor asks for sooner is fetched at once
  //      (vload), and a flight never starts before its clip is in memory (seekTo waits for it), so a fresh page cannot stutter in the middle of a move. ----
  var ldCue = document.getElementById("ldCue"), LDN = 0;
  function vload(el) {                            // resolves once the whole clip is buffered (or the browser has stopped fetching it, or it failed / took far too long)
    if (el.__ld) return el.__ld;
    var wasNone = el.preload === "none"; el.preload = "auto";
    el.__ld = new Promise(function (res) {
      var t0 = Date.now(), lastEnd = 0, lastGrow = t0;
      if (wasNone) { try { el.load(); } catch (e) {} }
      (function poll() {
        var d = el.duration, e = 0; try { var b = el.buffered; e = b.length ? b.end(b.length - 1) : 0; } catch (x) {}
        if (e > lastEnd + 0.05) { lastEnd = e; lastGrow = Date.now(); }
        if ((d && e >= d - 0.3) || el.error || (el.readyState >= 3 && el.networkState === 1 && Date.now() - lastGrow > 1500) || Date.now() - t0 > 45000) return res();
        setTimeout(poll, 100);
      })();
    });
    return el.__ld;
  }
  function gate(el) {                             // like vload, and shows the small Loading pill if the wait is noticeable
    var p = vload(el), tm = setTimeout(function () { tm = 0; LDN++; ldCue.classList.add("on"); }, 500);
    return p.then(function () { if (tm) clearTimeout(tm); else if (--LDN <= 0) { LDN = 0; ldCue.classList.remove("on"); } });
  }
  var LOW = [v2, v3, v8, v6], lowOn = false, wFiles = 0;
  function lowKick() { if (lowOn) return; lowOn = true; LOW.reduce(function (p, el) { return p.then(function () { return vload(el); }); }, Promise.resolve()); }
  [v1, v5, v7].reduce(function (p, el) { return p.then(function () { return vload(el); }); }, Promise.resolve()).then(function () { setTimeout(lowKick, 12000); });
  function seekTo(el, t) {                        // resolves once the video really shows time t
    return gate(el).then(function () {
      return new Promise(function (res) {
        if (Math.abs(el.currentTime - t) < 0.001 && !el.seeking) return res();
        var done = false, to = 0, f = function () { if (done) return; done = true; clearTimeout(to); el.removeEventListener("seeked", f); res(); };
        to = setTimeout(f, 4000); el.addEventListener("seeked", f); try { el.currentTime = t; } catch (e) { f(); }
      });
    });
  }

'''
s=s.replace(old,new)
# 4. walkthrough files wait for the flight clips, and nudge the low-priority queue after a few
rep('    var chain = Promise.resolve();\n    order.forEach(function (key) {','    var chain = Promise.all([vload(v1), vload(lv === 30 ? v5 : v7)]);          // the flight comes first\n    order.forEach(function (key) {')
rep('var done = function () { ready[key] = true; res(); };','var done = function () { ready[key] = true; if (++wFiles >= 3) lowKick(); res(); };')
# 5. starved of footage while touring: say so
rep("    if (wMoving || wAct) dirty = true;\n    if (mode === \"floor\") {","    if (wMoving || wAct) dirty = true;\n    var starve = mode === \"floor\" && !wMoving && !wTele && wT * wTotal > wLimit() + 0.05;    // the visitor is ahead of the footage that has arrived\n    if (starve !== wStarve) { wStarve = starve; ldCue.classList.toggle(\"on\", starve || LDN > 0); }\n    if (mode === \"floor\") {")
rep('var wFast = false, planGate = false,','var wStarve = false, wFast = false, planGate = false,')
# 6. faster way back from the level 20 unit
rep('var u = Math.max(0, fc.T - (now - t0) / 1000), t = Math.min(posAt(fc.W, u), d - 0.03);','var u = Math.max(0, fc.T - (now - t0) / 1000 * BACK20), t = Math.min(posAt(fc.W, u), d - 0.03);')
rep('  function backFloor20() {','  var BACK20 = 1.45;                                // the way back to the building plays this much faster than the way in\n  function backFloor20() {')
open(p,'w',encoding='utf-8').write(s)
print('ok')
