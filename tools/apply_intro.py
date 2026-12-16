#!/usr/bin/env python3
"""Intro animation (made with session 2 for the public site, intro.mp4): right after the login, a ~4 s clip starts close on the tower at dusk and
pulls back while light runs up it into daylight, ending exactly on the first screen; the Selvatica logo shows over its first dark second;
then the filter box, the menu box, the PRIME logo and the Left / Right view buttons glide in (the level card on the right still only appears
when the building is hovered). Skip with a click, Escape, Enter, Space or the wheel. ?nologin skips the intro too (for testing; ?nologin&intro=1
plays it), ?nointro skips it, reduced motion skips it. Idempotent. Usage: apply_intro.py <html files...>"""
import sys

CSS = r'''/* ---- Intro after the login (about 4 s): the clip pulls back from the tower at dusk into the first screen; then the boxes glide in ---- */
#pubIntro { position: fixed; inset: 0; z-index: 60; background: #0e1a25; overflow: hidden; transition: opacity .7s ease; cursor: pointer; }
#pubIntro.done { opacity: 0; pointer-events: none; }
#pubIntro::after { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .05; background-image: radial-gradient(rgba(255, 255, 255, .9) .5px, transparent .6px); background-size: 3px 3px; }   /* a soft grain */
#pubIntroV { position: absolute; left: 0; top: 0; display: block; opacity: 0; transition: opacity .25s ease; object-fit: cover; }
#pubIntro.play #pubIntroV { opacity: 1; }
#pubIntro .pubSide { opacity: 0; transition: opacity .25s ease; }
#pubIntro.play .pubSide { opacity: 1; }
#pubIntro .lg { position: absolute; left: 50%; top: 50%; width: min(440px, 62vw); transform: translate(-50%, -58%); display: flex; flex-direction: column; align-items: center; gap: 20px; transition: opacity .6s ease, transform .8s cubic-bezier(.2, .8, .2, 1); }
#pubIntro .lg img { width: 100%; height: auto; display: block; clip-path: inset(0 100% 0 0); transform: scaleX(1.14); filter: blur(6px) drop-shadow(0 2px 14px rgba(0, 0, 0, 0)); opacity: .2;
  transition: clip-path .55s cubic-bezier(.5, .05, .2, 1), transform .8s cubic-bezier(.2, .8, .2, 1), filter .6s ease, opacity .5s ease; }
#pubIntro .lg i { display: block; height: 1px; width: 100%; background: linear-gradient(90deg, rgba(244, 234, 214, 0), rgba(244, 234, 214, .85), rgba(244, 234, 214, 0)); transform: scaleX(0); transition: transform .5s cubic-bezier(.2, .8, .2, 1) .3s; }
#pubIntro.lgon .lg img { clip-path: inset(0 0 0 0); transform: none; filter: blur(0) drop-shadow(0 2px 14px rgba(0, 0, 0, .55)); opacity: 1; }
#pubIntro.lgon .lg i { transform: scaleX(1); }
#pubIntro.lgoff .lg { opacity: 0; transform: translate(-50%, -66%); }
#pubIntro .skip { position: absolute; right: 26px; bottom: max(22px, env(safe-area-inset-bottom, 0px)); z-index: 1; font: 500 12px/1 var(--font-body); letter-spacing: .18em; text-transform: uppercase; color: rgba(244, 234, 214, .6); background: none; border: 0; cursor: pointer; padding: 8px; }
#pubIntro .skip:hover { color: #fff; }
/* the boxes and the logo wait for the intro, then glide in one after the other (the level card keeps waiting for the first hover) */
#stage.intro #filters, #stage.intro #lnav { transition: translate 1s cubic-bezier(.2, .8, .2, 1), opacity .9s ease, transform .6s ease; }
#stage.intro #lnav { transition-delay: .18s, .18s, 0s; }
#stage.intro #brand, #stage.intro #viewsw { transition: opacity .9s ease .55s; }
#stage.pre #filters, #stage.pre #lnav { translate: -70px 0; opacity: 0; }
#stage.pre #brand, #stage.pre #viewsw { opacity: 0; }
@media (prefers-reduced-motion: reduce) { #pubIntro { display: none; } }
'''

HTML = '''<div id="pubIntro" aria-hidden="true">
  <video id="pubIntroV" muted playsinline preload="auto"></video>
  <div class="lg"><img src="logo_selvatica.png" alt="" draggable="false"><i></i></div>
  <button class="skip" type="button">Skip intro</button>
</div>
'''

JS = r'''<script id="introJs">
(function () {
  var box = document.getElementById("pubIntro"), v = document.getElementById("pubIntroV"), stage = document.getElementById("stage"), tw = document.getElementById("tower");
  if (!box || !v || !stage || !tw) return;
  var q = location.search, force = /[?&]intro=1/.test(q), still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  if ((/[?&]nologin\b/.test(q) && !force) || /[?&]nointro\b/.test(q) || still) { box.parentNode.removeChild(box); return; }
  var t = [], over = false, rolled = false, started = false;
  stage.classList.add("pre", "intro");                  // the boxes wait (behind the login and then the clip) until the intro ends
  function smear(ctx, src, x, y, W, H, pad) {           // stretch the top and bottom rows outward so the blur has colour to work with at the window's edge
    var sw = src.videoWidth, sh = src.videoHeight; if (!sw || !sh) return;
    ctx.drawImage(src, 0, 0, sw, 2, x, y - pad, W, pad); ctx.drawImage(src, 0, sh - 2, sw, 2, x, y + H, W, pad);
  }
  function place() {                                    // the clip sits exactly where the building picture is, so its last frame is the first screen
    var r = tw.getBoundingClientRect(); v.style.left = r.left + "px"; v.style.top = r.top + "px"; v.style.width = r.width + "px"; v.style.height = r.height + "px";
    v.style.webkitMaskImage = v.style.maskImage = tw.style.maskImage || "none";   // the same soft edges as the picture
  }
  // on a window wider than the picture the page fills each side with the picture's own edge, mirrored and blurred: the intro does the same with the clip, frame by frame
  var sides = [document.createElement("canvas"), document.createElement("canvas")];
  sides.forEach(function (c) { c.className = "side pubSide"; c.setAttribute("aria-hidden", "true"); box.insertBefore(c, v); });
  function drawSidesIntro() {
    var r = tw.getBoundingClientRect(), ox = r.left, oy = r.top, W = r.width, Hh = r.height, h = innerHeight;
    if (ox <= 0.5 || v.readyState < 2) { sides.forEach(function (c) { c.style.display = "none"; }); return; }
    var dpr = Math.min(window.devicePixelRatio || 1, 2), pad = 40, FP = 100, sw = Math.ceil(ox) + pad + FP + 3;
    [[sides[0], -pad, ox + pad, ox + pad], [sides[1], ox + W - FP - 3, W + FP + 3, FP + 3 - W]].forEach(function (a) {
      var c = a[0], ctx = c.getContext("2d");
      c.style.display = "block"; c.style.left = a[1] + "px"; c.style.top = -pad + "px"; c.style.width = sw + "px"; c.style.height = h + 2 * pad + "px";
      var cw = Math.round(sw * dpr), chh = Math.round((h + 2 * pad) * dpr);
      if (c.width !== cw || c.height !== chh) { c.width = cw; c.height = chh; }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, sw, h + 2 * pad);
      ctx.drawImage(v, a[3], oy + pad, W, Hh); smear(ctx, v, a[3], oy + pad, W, Hh, pad);
      ctx.save(); ctx.translate(a[2], 0); ctx.scale(-1, 1); ctx.drawImage(v, 0, oy + pad, W, Hh); smear(ctx, v, 0, oy + pad, W, Hh, pad); ctx.restore();
    });
  }
  (function sideLoop() { if (over) return; if (rolled) drawSidesIntro(); requestAnimationFrame(sideLoop); })();
  place(); addEventListener("resize", place); addEventListener("load", place);
  v.src = "intro.mp4"; v.load();                        // fetched while the login screen is up
  function end() {
    if (over) return; over = true; t.forEach(clearTimeout);
    box.classList.add("done");
    setTimeout(function () { stage.classList.remove("pre"); }, 250);
    setTimeout(function () { stage.classList.remove("intro"); removeEventListener("resize", place); if (box.parentNode) box.parentNode.removeChild(box); }, 2400);
  }
  function roll() {
    if (over || rolled) return; rolled = true;
    place(); var p = v.play(); box.classList.add("play");
    if (p && p.catch) p.catch(end);
    t.push(setTimeout(function () { box.classList.add("lgoff"); }, 1500));   // the logo leaves as the light starts to climb
    t.push(setTimeout(end, 5000));                      // never longer than the clip
  }
  function start() {                                    // called when the visitor has signed in
    if (started || over) return; started = true; place();
    t.push(setTimeout(function () { box.classList.add("lgon"); }, 60));
    if (v.readyState >= 3) roll(); else v.addEventListener("canplay", roll, { once: true });
    t.push(setTimeout(function () { if (!rolled) end(); }, 2600));   // a slow connection goes straight to the first screen
  }
  v.addEventListener("ended", end); v.addEventListener("error", end);
  box.addEventListener("click", end);
  addEventListener("keydown", function (e) { if (started && !over && /^(Escape|Enter| )$/.test(e.key)) { e.preventDefault(); end(); } }, true);
  box.addEventListener("wheel", function (e) { e.preventDefault(); if (started) end(); }, { passive: false });
  if (document.getElementById("login")) addEventListener("selvLogin", start, { once: true }); else start();
})();
</script>
'''

def patch(s):
    ch = []
    if "id=\"pubIntro\"" not in s:
        a = "/* ---- Screens added on top: the plan screen"
        if a not in s: sys.exit("css anchor missing")
        s = s.replace(a, CSS + "\n" + a, 1); ch.append("css")
        a = "<!-- LOGIN-DEMO:BEGIN -->"
        if a not in s: sys.exit("html anchor missing")
        s = s.replace(a, HTML + a, 1); ch.append("html")
    if 'id="introJs"' not in s:
        a = "<!-- LOGIN-DEMO:END -->"
        if a not in s: sys.exit("js anchor missing")
        s = s.replace(a, a + "\n" + JS, 1); ch.append("js")
    h = 'window.dispatchEvent(new Event("selvLogin")); login.classList.add("out");'
    if h not in s:
        a = 'login.classList.add("out");'
        if a not in s: sys.exit("login hook anchor missing")
        s = s.replace(a, h, 1); ch.append("hook")
    return s, ch

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
