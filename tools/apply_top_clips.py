# Top floor (rooftop plan): no BBQ Area button or hover area (we have no picture for it);
# Solarium / Pool / Firepit play a short clip from the plan down to the area's picture.
# Idempotent. Run on site/index.html, tools/page_template.html and the artifact copy.
import re, sys

NEW_JS = r"""  // Top floor: Solarium / Pool / Firepit play a short flight from the plan down to the area (top_*.mp4, 4 s); its last frame is the area's picture,
  // which then stays on screen. Back plays the same flight backwards (top_*_r.mp4) and ends on the plan. The clips were lined up with the plan and the pictures beforehand.
  var TAREAS = ["top_solarium.webp", "top_pool.webp", "top_firepit.webp"], TCLIP = ["top_solarium", "top_pool", "top_firepit"], topCache = {}, topCur = null, RATE_TOP = 1;   // r.ai picks the clip
  var VT = TCLIP.map(function (n) {                 // one forward and one backward video per area, above the plan and under the picture
    function mk(f) { var v = document.createElement("video"); v.className = "vid tclip"; v.muted = true; v.playsInline = true; v.preload = "none"; v.setAttribute("aria-hidden", "true"); v.src = f; planTop.parentNode.insertBefore(v, topimg); return v; }
    return { f: mk(n + ".mp4"), r: mk(n + "_r.mp4") };
  });
  function topPre() { TAREAS.forEach(function (f, i) { if (!topCache[i]) { var im = new Image(); im.src = f; topCache[i] = im; } }); }
  function fitClips() { VT.forEach(function (c) { [c.f, c.r].forEach(function (v) { ["left", "top", "width", "height"].forEach(function (k) { v.style[k] = topimg.style[k]; }); }); }); }
  function playTop(v, my, near, done) {            // play v from the start; near() once most of it has played, done() at its last frame
    v.pause(); fitClips();
    vload(v).then(function () { return seekTo(v, 0); }).then(function () {
      if (my !== token) return;
      v.playbackRate = RATE_TOP; v.style.opacity = 1; var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
      var nearDone = false;
      (function loop() {
        if (my !== token) return;
        var d = v.duration || 4.04;
        if (!nearDone && v.currentTime > d * 0.8) { nearDone = true; if (near) near(); }
        if (v.currentTime < d - 0.05 && !v.ended) { requestAnimationFrame(loop); return; }
        v.pause(); done();
      })();
    });
  }
  function goTopArea(r) {
    if (mode !== "top" || plan !== "top" || r.ai === undefined) return;
    mode = "topaz"; topCur = r; var my = ++token, c = VT[r.ai]; setHot(null); topPre();
    xscr.classList.remove("on"); floorsw.classList.remove("on"); cta.classList.remove("on");
    topimg.src = TAREAS[r.ai]; topimg.style.transition = "none"; topimg.style.transform = ""; topimg.style.opacity = 0;
    playTop(c.f, my, null, function () {
      topimg.style.opacity = 1;                      // the clip ends on this very picture
      requestAnimationFrame(function () { if (my === token) c.f.style.opacity = 0; });
      mode = "toparea"; backBtn.textContent = "\u2190 Back to Top Floor"; backBtn.classList.add("on");
      vload(c.r);
    });
  }
  function backTopArea() {
    if (mode !== "toparea" || !topCur) return;
    mode = "topaz"; var my = ++token, c = VT[topCur.ai]; backBtn.classList.remove("on");
    c.r.pause(); fitClips();
    vload(c.r).then(function () { return seekTo(c.r, 0); }).then(function () {
      if (my !== token) return;
      c.r.style.opacity = 1;
      requestAnimationFrame(function () { if (my === token) topimg.style.opacity = 0; });
      playTop(c.r, my, function () { floorsw.classList.add("on"); cta.classList.add("on"); xscr.classList.add("on"); }, function () {   // the controls return as the plan comes back
        mode = "top"; topCur = null; floorsw.classList.add("on"); cta.classList.add("on"); xscr.classList.add("on"); placeX();
        requestAnimationFrame(function () { if (my === token) c.r.style.opacity = 0; });
      });
    });
  }
  setTimeout(function () { VT.reduce(function (p, c) { return p.then(function () { return vload(c.f); }); }, Promise.resolve()); }, 35000);   // the three flights in are fetched quietly once the rest has had its turn
"""

def patch(s):
    # 1) BBQ Area: drop the top-floor button and the top-floor hover area (the Social Area BBQ label stays)
    s = re.sub(r'\n      \{ t: "BBQ Area", lab: \[0\.375, 0\.861\][^\n]*', '', s)
    s = s.replace('"top":[{"id":1,"name":"BBQ Area","pts":[[455,530],[800,530],[800,712],[455,712]]},', '"top":[')
    # 2) the zoom-and-dissolve is replaced by the clips
    a = s.find("  // Top floor: Solarium / Pool / Firepit zoom the plan in toward their spot")
    if a < 0: a = s.find("  // Top floor: Solarium / Pool / Firepit play a short flight")
    b = s.find("  // Social Area labels: positions are fractions of the terrace picture")
    assert a > 0 and b > a, "top area block not found"
    s = s[:a] + NEW_JS + "\n" + s[b:]
    s = s.replace('    if ((mode === "toparea" || mode === "topaz") && topCur) { planTop.style.transition = "none"; planTop.style.transform = topTf(topCur); }   // a resized window keeps the zoom on its spot',
                  '    if ((mode === "toparea" || mode === "topaz") && topCur && typeof fitClips === "function") fitClips();   // a resized window keeps the clips on the plan')
    s = s.replace('el.addEventListener("click", function () { goTopArea(r); });   // only buttons with a picture (r.ai) do anything yet',
                  'el.addEventListener("click", function () { goTopArea(r); }); if (r.ai !== undefined) el.addEventListener("pointerenter", function () { vload(VT[r.ai].f); });   // the flight in is fetched on hover')
    s = s.replace("#topimg { z-index: 3; }\n", "#topimg { z-index: 3; }\n.tclip { z-index: 2; }\n") if ".tclip { z-index" not in s else s
    return s

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read(); t = patch(s)
    if t != s: open(p, "w", encoding="utf-8").write(t); print("patched", p)
    else: print("unchanged", p)
