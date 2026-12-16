# Social Area: each of the five labels zooms (digitally) toward its spot on the terrace picture, then the area's own picture dissolves in over the zoomed terrace.
# Back (or Escape) dissolves the area picture out and zooms the terrace back out; the labels return. Needs tools/apply_social_labels.py first.
# Pictures: site/soc_pool.webp, soc_play.webp, soc_bbq.webp, soc_pickle.webp, soc_relax.webp (1920x1080), in the same order as the SLAB labels.
# usage: python3 tools/apply_social_areas.py <html file> ...
import sys
JS = r'''
  // Social Area: a label digitally zooms the terrace in toward its spot (SOC_K x, the spot moves to the middle), then the area's picture dissolves in
  var SAREAS = ["soc_pool.webp", "soc_play.webp", "soc_bbq.webp", "soc_pickle.webp", "soc_relax.webp"], socCache = {}, socCur = -1, SOC_K = 1.8;   // same order as SLAB: pool, playground, BBQ, pickleball, relaxation
  var SLAB_AREA = [4, 3, 2, 1, 0];                    // SLAB order is Relaxation, Pickleball, BBQ, Playground, Pool; SAREAS is the other way round
  function socPre(i) {
    if (i === undefined) { SAREAS.forEach(function (_, k) { socPre(k); }); return; }
    if (!socCache[i]) { var im = new Image(); im.src = SAREAS[i]; socCache[i] = im; }
    return socCache[i];
  }
  function socTf(l) {                                  // move the label's dot to the middle of the window while the picture grows, never showing beyond the picture's edges
    var w = stage.clientWidth, h = stage.clientHeight, bw = IMG_W * S, bh = IMG_H * S, k = SOC_K, d = SLAB[l].dot;
    var tx = w / 2 - OX - k * d[0] * bw, ty = h / 2 - OY - k * d[1] * bh;
    tx = Math.min(-OX, Math.max(w - OX - k * bw, tx)); ty = Math.min(-OY, Math.max(h - OY - k * bh, ty));
    return "translate(" + tx.toFixed(1) + "px," + ty.toFixed(1) + "px) scale(" + k + ")";
  }
  function goSocArea(l) {
    if (mode !== "social") return;
    mode = "socaz"; socCur = l; var my = ++token, a = SLAB_AREA[l]; backBtn.classList.remove("on");
    socPre(a); socimg.src = SAREAS[a];
    vsoc.style.transition = "transform 1.2s cubic-bezier(.5, 0, .2, 1)"; vsoc.style.transform = socTf(l);
    socimg.style.transition = "none"; socimg.style.transformOrigin = "50% 50%"; socimg.style.transform = "scale(1.07)"; socimg.style.opacity = 0;
    setTimeout(function () {                           // the dissolve starts once the zoom is well under way
      if (my !== token) return;
      socimg.style.transition = "opacity .85s ease, transform 1.1s cubic-bezier(.2, .7, .2, 1)"; socimg.style.opacity = 1; socimg.style.transform = "scale(1)";
    }, 620);
    setTimeout(function () {
      if (my !== token) return;
      mode = "socarea"; backBtn.textContent = "← Back to Social Area"; backBtn.classList.add("on");
    }, 1750);
  }
  function backSocArea() {
    if (mode !== "socarea") return;
    mode = "socaz"; var my = ++token; backBtn.classList.remove("on");
    socimg.style.transition = "opacity .8s ease, transform 1s cubic-bezier(.4, 0, .2, 1)"; socimg.style.opacity = 0; socimg.style.transform = "scale(1.07)";
    vsoc.style.transition = "transform 1.2s cubic-bezier(.4, 0, .2, 1)"; vsoc.style.transform = "translate(0px, 0px) scale(1)";
    setTimeout(function () {
      if (my !== token) return;
      vsoc.style.transition = "none"; vsoc.style.transform = ""; socimg.style.transition = "none"; socCur = -1;
      mode = "social"; backBtn.textContent = "← Back to Building"; backBtn.classList.add("on");
      requestAnimationFrame(function () { vsoc.style.transition = ""; });
    }, 1250);
  }
'''
EDITS = [
 ('#sscr * { pointer-events: none !important; }', '#sscr:not(.on) * { pointer-events: none !important; }'),
 ('  <video id="vsocr" class="vid" src="social_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n',
  '  <video id="vsocr" class="vid" src="social_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n  <img id="socimg" class="vid" alt="" draggable="false">\n'),
 ('vsocr = document.getElementById("vsocr"),', 'vsocr = document.getElementById("vsocr"), socimg = document.getElementById("socimg"),'),
 ('[tower, v1, v2, vsoc, vsocr].forEach(function (el) { el.style.webkitMaskImage', '[tower, v1, v2, vsoc, vsocr, socimg].forEach(function (el) { el.style.webkitMaskImage'),
 ('[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, planMain, planTop, areasSvg, availSvg]', '[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, socimg, planMain, planTop, areasSvg, availSvg]'),
 ('  SLAB.forEach(function (r) {\n    var el = document.createElement("span"); el.className = "rl" + (r.two ? " two" : "");\n',
  '  SLAB.forEach(function (r, li) {\n    var el = document.createElement("button"); el.type = "button"; el.className = "rl" + (r.two ? " two" : ""); el.addEventListener("click", function () { goSocArea(li); });\n'),
 ('    ssvg.innerHTML = lines;\n  }\n', '    ssvg.innerHTML = lines;\n    if ((mode === "socarea" || mode === "socaz") && socCur >= 0) { vsoc.style.transition = "none"; vsoc.style.transform = socTf(socCur); }   // a resized window keeps the zoom on its spot\n  }\n' + JS),
 ('var s = mode === "roof" || mode === "social" ? "roof"', 'var s = mode === "roof" || mode === "social" || mode === "socaz" || mode === "socarea" ? "roof"'),
 ('else if (mode === "social") backSocial(); else back();\n  }', 'else if (mode === "social") backSocial(); else if (mode === "socarea") backSocArea(); else back();\n  }'),
 ('else if (mode === "social") backSocial(); else back(); } });', 'else if (mode === "social") backSocial(); else if (mode === "socarea") backSocArea(); else back(); } });'),
 ('if (mode === "roof" || mode === "social" || mode === "socpl") return;', 'if (mode === "roof" || mode === "social" || mode === "socpl" || mode === "socaz" || mode === "socarea") return;'),
 ('vsoc.pause(); mode = "social"; placeSoc(); backBtn.classList.add("on"); vload(vsocr);', 'vsoc.pause(); mode = "social"; placeSoc(); backBtn.classList.add("on"); vload(vsocr); socPre();'),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'function goSocArea' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
