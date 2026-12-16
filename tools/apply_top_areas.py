# Top floor: the Solarium, Pool and Firepit buttons digitally zoom the plan in toward their spot, then the area's picture dissolves in over it
# (same effect as the Social Area). Back (button or Escape) dissolves the picture out and zooms the plan back out. Needs tools/apply_plan_labels.py and apply_plan_labels2.py first.
# Pictures: site/top_solarium.webp, top_pool.webp, top_firepit.webp (1920x1080). The Solarium button now points where the user marked it.
# usage: python3 tools/apply_top_areas.py <html file> ...
import sys
JS = r'''
  // Top floor: Solarium / Pool / Firepit zoom the plan in toward their spot (TOP_K x, the spot moves to the middle), then the area's picture dissolves in
  var TAREAS = ["top_solarium.webp", "top_pool.webp", "top_firepit.webp"], topCache = {}, topCur = null, TOP_K = 1.6;   // r.ai picks the picture
  function topPre() { TAREAS.forEach(function (f, i) { if (!topCache[i]) { var im = new Image(); im.src = f; topCache[i] = im; } }); }
  function topTf(r) {                                  // move the button's dot to the middle of the window while the plan grows, never showing beyond the plan's edges
    var w = stage.clientWidth, h = stage.clientHeight, bw = IMG_W * S, bh = IMG_H * S, k = TOP_K, d = r.dot;
    var tx = w / 2 - OX - k * d[0] * bw, ty = h / 2 - OY - k * d[1] * bh;
    tx = Math.min(-OX, Math.max(w - OX - k * bw, tx)); ty = Math.min(-OY, Math.max(h - OY - k * bh, ty));
    return "translate(" + tx.toFixed(1) + "px," + ty.toFixed(1) + "px) scale(" + k + ")";
  }
  function goTopArea(r) {
    if (mode !== "top" || plan !== "top" || r.ai === undefined) return;
    mode = "topaz"; topCur = r; var my = ++token; setHot(null);
    xscr.classList.remove("on"); floorsw.classList.remove("on"); cta.classList.remove("on");
    topimg.src = TAREAS[r.ai];
    planTop.style.transformOrigin = "0 0"; planTop.style.transition = "transform 1.2s cubic-bezier(.5, 0, .2, 1)"; planTop.style.transform = topTf(r);
    topimg.style.transition = "none"; topimg.style.transformOrigin = "50% 50%"; topimg.style.transform = "scale(1.07)"; topimg.style.opacity = 0;
    setTimeout(function () {                           // the dissolve starts once the zoom is well under way
      if (my !== token) return;
      topimg.style.transition = "opacity .85s ease, transform 1.1s cubic-bezier(.2, .7, .2, 1)"; topimg.style.opacity = 1; topimg.style.transform = "scale(1)";
    }, 620);
    setTimeout(function () {
      if (my !== token) return;
      mode = "toparea"; backBtn.textContent = "← Back to Top Floor"; backBtn.classList.add("on");
    }, 1750);
  }
  function backTopArea() {
    if (mode !== "toparea") return;
    mode = "topaz"; var my = ++token; backBtn.classList.remove("on");
    topimg.style.transition = "opacity .8s ease, transform 1s cubic-bezier(.4, 0, .2, 1)"; topimg.style.opacity = 0; topimg.style.transform = "scale(1.07)";
    planTop.style.transition = "transform 1.2s cubic-bezier(.4, 0, .2, 1)"; planTop.style.transform = "translate(0px, 0px) scale(1)";
    setTimeout(function () { if (my !== token) return; floorsw.classList.add("on"); cta.classList.add("on"); xscr.classList.add("on"); }, 950);   // the controls return as the plan settles
    setTimeout(function () {
      if (my !== token) return;
      planTop.style.transition = "none"; planTop.style.transform = ""; planTop.style.transformOrigin = ""; topimg.style.transition = "none"; topCur = null;
      mode = "top"; floorsw.classList.add("on"); cta.classList.add("on"); xscr.classList.add("on"); placeX();
      requestAnimationFrame(function () { planTop.style.transition = ""; });
    }, 1250);
  }
'''
EDITS = [
 ('#planTop { z-index: 1; }\n', '#planTop { z-index: 1; }\n#topimg { z-index: 3; }\n'),
 ('  <img id="planTop" class="plan" src="plan_top.webp" alt="Top floor of the rooftop amenities, seen from above" draggable="false">\n',
  '  <img id="planTop" class="plan" src="plan_top.webp" alt="Top floor of the rooftop amenities, seen from above" draggable="false">\n  <img id="topimg" class="vid" alt="" draggable="false">\n'),
 ('socimg = document.getElementById("socimg"),', 'socimg = document.getElementById("socimg"), topimg = document.getElementById("topimg"),'),
 ('socimg, planMain, planTop, areasSvg, availSvg]', 'socimg, topimg, planMain, planTop, areasSvg, availSvg]'),
 ('{ t: "Solarium", lab: [0.6625, 0.344], dot: [0.6625, 0.564], ic:', '{ t: "Solarium", lab: [0.499, 0.300], dot: [0.499, 0.541], ai: 0, ic:'),
 ('{ t: "Firepit", lab: [0.548, 0.861], dot: [0.548, 0.692], ic:', '{ t: "Firepit", lab: [0.548, 0.861], dot: [0.548, 0.692], ai: 2, ic:'),
 ('{ t: "Pool", lab: [0.706, 0.861], dot: [0.706, 0.700], ic: IC.waves }', '{ t: "Pool", lab: [0.706, 0.861], dot: [0.706, 0.700], ai: 1, ic: IC.waves }'),
 ('el.className = "rl"; el.setAttribute("data-p", k);\n', 'el.className = "rl"; el.setAttribute("data-p", k); el.addEventListener("click", function () { goTopArea(r); });   // only buttons with a picture (r.ai) do anything yet\n'),
 ("    xsvg.innerHTML = '<g data-p=\"main\">' + g.main + '</g><g data-p=\"top\">' + g.top + '</g>';\n  }\n",
  "    xsvg.innerHTML = '<g data-p=\"main\">' + g.main + '</g><g data-p=\"top\">' + g.top + '</g>';\n    if ((mode === \"toparea\" || mode === \"topaz\") && topCur) { planTop.style.transition = \"none\"; planTop.style.transform = topTf(topCur); }   // a resized window keeps the zoom on its spot\n  }\n" + JS),
 ('var s = mode === "roof" || mode === "social" || mode === "socaz" || mode === "socarea" ? "roof"', 'var s = mode === "roof" || mode === "social" || mode === "socaz" || mode === "socarea" || mode === "topaz" || mode === "toparea" ? "roof"'),
 ('backBtn.textContent = s === "tour" ?', 'backBtn.textContent = (mode === "topaz" || mode === "toparea") ? "\\u2190 Back to Top Floor" : s === "tour" ?'),
 ('else if (mode === "socarea") backSocArea(); else back();\n  }', 'else if (mode === "socarea") backSocArea(); else if (mode === "toparea") backTopArea(); else back();\n  }'),
 ('if (mode === "top") backCorner(); else if (mode === "floor") { if (backBtn.classList.contains("on")) backClick(); }', 'if (mode === "top") backCorner(); else if (mode === "toparea") backTopArea(); else if (mode === "topaz") return; else if (mode === "floor") { if (backBtn.classList.contains("on")) backClick(); }'),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'function goTopArea' in s: print('already applied', p); continue
    assert 'id="xscr"' in s and 'lab: [0.653, 0.353]' in s, 'apply_plan_labels.py and apply_plan_labels2.py first'
    s = s.replace('xscr.classList.add("on"); placeX()', 'xscr.classList.add("on"); placeX(); topPre()')   # the three pictures load as the top view opens
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
