# Social Area: the labels fly into their areas (socf_*.mp4, 3 s, ending on the area's picture) instead of the digital zoom;
# Back plays the flight backwards (socf_*_r.mp4). A label whose flight is not ready yet (null in SCLIP) keeps the zoom.
# usage: apply_soc_flights.py file.html [...]   (idempotent)
import sys

def rep(s, old, new, n=1):
    assert s.count(old) == n, (old[:70], s.count(old))
    return s.replace(old, new)

for path in sys.argv[1:]:
    s = open(path, encoding='utf-8').read()
    if 'var SCLIP = ' in s:
        print(path, 'already done'); continue
    # 1. flights, built like the top-floor ones, under the area picture
    s = rep(s, '''  var SLAB_AREA = [4, 3, 2, 1, 0];                    // SLAB order is Relaxation, Pickleball, BBQ, Playground, Pool; SAREAS is the other way round
''', '''  var SLAB_AREA = [4, 3, 2, 1, 0];                    // SLAB order is Relaxation, Pickleball, BBQ, Playground, Pool; SAREAS is the other way round
  // a label plays a short flight from the terrace into its area (socf_*.mp4, 3 s); the flight ends on the area's picture, which then stays on screen.
  // Back plays it backwards (socf_*_r.mp4). A label with no flight yet (null) keeps the digital zoom.
  var SCLIP = ["socf_relax", "socf_pickle", null, "socf_play", "socf_pool"], RATE_SF = 1, VSV = [];   // SLAB order
  var VS = SCLIP.map(function (n) {
    if (!n) return null;
    function mk(f) { var v = document.createElement("video"); v.className = "vid"; v.muted = true; v.playsInline = true; v.preload = "none"; v.setAttribute("aria-hidden", "true"); v.src = f; socimg.parentNode.insertBefore(v, socimg); VSV.push(v); return v; }
    return { f: mk(n + ".mp4"), r: mk(n + "_r.mp4") };
  });
  function fitSF() { VSV.forEach(function (v) { ["left", "top", "width", "height", "webkitMaskImage", "maskImage"].forEach(function (k) { v.style[k] = socimg.style[k]; }); }); }
  function sfVis() {                                   // the flight on screen, if any (for the side strips)
    var i, c;
    for (i = 0; i < VS.length; i++) { c = VS[i]; if (c && +c.r.style.opacity > 0) return c.r; }
    for (i = 0; i < VS.length; i++) { c = VS[i]; if (c && +c.f.style.opacity > 0) return c.f; }
    return null;
  }
  function sfHide() { VSV.forEach(function (v) { v.pause(); v.style.opacity = 0; }); }
  function playSF(v, my, done) {                       // play v from the start; done() at its last frame
    v.pause(); fitSF();
    vload(v).then(function () { return seekTo(v, 0); }).then(function () {
      if (my !== token) return;
      v.playbackRate = RATE_SF; v.style.opacity = 1; var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
      (function loop() {
        if (my !== token) return;
        var d = v.duration || 3.04;
        if (v.currentTime < d - 0.05 && !v.ended) { requestAnimationFrame(loop); return; }
        v.pause(); done();
      })();
    });
  }
''')
    # 2. go / back use the flight when there is one
    s = rep(s, '''  function goSocArea(l) {
    if (mode !== "social") return;
    mode = "socaz";''', '''  function goSocArea(l) {
    if (mode !== "social") return;
    var c = VS[l];
    if (c) {
      mode = "socaz"; socCur = l; var my0 = ++token, a0 = SLAB_AREA[l]; backBtn.classList.remove("on");
      socPre(a0); socimg.src = SAREAS[a0]; socimg.style.transition = "none"; socimg.style.transform = ""; socimg.style.opacity = 0;
      playSF(c.f, my0, function () {
        socimg.style.opacity = 1;                      // the flight ends on this very picture; the clip stays underneath on its last frame
        mode = "socarea"; backBtn.textContent = "← Back to Social Area"; backBtn.classList.add("on");
        vload(c.r);
      });
      return;
    }
    mode = "socaz";''')
    s = rep(s, '''  function backSocArea() {
    if (mode !== "socarea") return;
    mode = "socaz";''', '''  function backSocArea() {
    if (mode !== "socarea") return;
    var c = socCur >= 0 ? VS[socCur] : null;
    if (c) {
      mode = "socaz"; var my0 = ++token; backBtn.classList.remove("on");
      c.r.pause(); fitSF();
      vload(c.r).then(function () { return seekTo(c.r, 0); }).then(function () {
        if (my0 !== token) return;
        c.r.style.opacity = 1;
        requestAnimationFrame(function () { if (my0 === token) { socimg.style.transition = "none"; socimg.style.opacity = 0; c.f.style.opacity = 0; } });
        playSF(c.r, my0, function () {
          socCur = -1; mode = "social"; backBtn.textContent = "← Back to Building"; backBtn.classList.add("on");
          requestAnimationFrame(function () { if (my0 === token) c.r.style.opacity = 0; });
        });
      });
      return;
    }
    mode = "socaz";''')
    # 3. a resized window refits the flight instead of re-zooming the terrace
    s = rep(s, '''    if ((mode === "socarea" || mode === "socaz") && socCur >= 0) { vsoc.style.transition = "none"; vsoc.style.transform = socTf(socCur); }''',
            '''    if ((mode === "socarea" || mode === "socaz") && socCur >= 0) { if (VS[socCur]) fitSF(); else { vsoc.style.transition = "none"; vsoc.style.transform = socTf(socCur); } }''')
    # 4. hovering a label fetches its flight; the terrace at rest fetches them all, one after another
    s = rep(s, '''el.addEventListener("click", function () { goSocArea(li); });''',
            '''el.addEventListener("click", function () { goSocArea(li); }); el.addEventListener("pointerenter", function () { if (VS[li]) vload(VS[li].f); });''')
    s = rep(s, '''vsoc.pause(); mode = "social"; placeSoc(); backBtn.classList.add("on"); vload(vsocr); socPre();''',
            '''vsoc.pause(); mode = "social"; placeSoc(); backBtn.classList.add("on"); vload(vsocr); socPre(); VS.reduce(function (p, c) { return c ? p.then(function () { return vload(c.f); }) : p; }, Promise.resolve());''')
    # 5. side strips and the frame keeper know the flights
    s = rep(s, '''    var srcEl = atTop ? tower : (+vrtr.style.opacity > 0 ? vrtr :''', '''    var srcEl = atTop ? tower : (sfVis() ? sfVis() : +vrtr.style.opacity > 0 ? vrtr :''')
    s = rep(s, '''[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vlob, vlobr, vrt, vrtr].concat(WA).forEach(function (v) { if (+v.style.opacity > 0) frameFor(v); });''',
            '''[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vlob, vlobr, vrt, vrtr].concat(WA).concat(VSV || []).forEach(function (v) { if (+v.style.opacity > 0) frameFor(v); });''')
    open(path, 'w', encoding='utf-8').write(s)
    print(path, 'ok')
