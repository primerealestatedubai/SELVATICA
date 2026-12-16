#!/usr/bin/env python3
"""Brochure: the menu box's Wellness button becomes Brochure (open-book icon). It opens a pop-up that previews the project brochure
(BrochureSelvatica.pdf, 40 pages, rendered to site/brochure/p01.webp ... p40.webp, 960 x 1280 each): the cover alone, then the
spreads 2-3 ... 38-39, then the back cover (one page at a time on a portrait window). Arrows, the arrow keys, a click on the left or
right page, or a swipe turn the pages; Escape, the X or a click outside closes it. The Download PDF button is shown and clickable
but does nothing yet (no PDF is published). Idempotent. Usage: apply_brochure.py <html files...>"""
import sys

CSS = r'''/* ---- Brochure pop-up (menu box > Brochure): page previews of the brochure, a Download button (not active yet) ---- */
#bpop { padding: 0; -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px); background: rgba(8, 13, 22, .78); }
#bpop .bp-top { position: absolute; left: 0; right: 0; top: 0; z-index: 2; display: flex; align-items: center; gap: 18px; padding: 18px clamp(18px, 2.6vw, 40px); color: var(--cream); }
#bpop .bp-t { display: flex; flex-direction: column; gap: 6px; min-width: 0; }
#bpop .bp-t span { font: 500 11px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; color: var(--cream-dim); }
#bpop .bp-t b { font: 500 26px/1 var(--font-display); letter-spacing: .01em; white-space: nowrap; }
#bpop .bp-n { margin-left: auto; font: 500 13px/1 var(--font-body); letter-spacing: .08em; color: var(--cream-dim); font-variant-numeric: tabular-nums; white-space: nowrap; }
#broDl { display: inline-flex; align-items: center; gap: 9px; padding: 12px 22px; border-radius: 999px; cursor: pointer; font: 500 15px/1 var(--font-body); color: #fff; white-space: nowrap;
  background: linear-gradient(180deg, rgba(54, 106, 172, .92), rgba(28, 68, 124, .94)); border: 1px solid rgba(190, 215, 245, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 4px 14px rgba(8, 22, 48, .28); transition: filter .2s ease, transform .15s ease; }
#broDl:hover { filter: brightness(1.15); }
#broDl:active { transform: scale(.97); }
#broDl svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
#bpop .x { position: static; flex: none; background: rgba(255, 255, 255, .14); color: #fff; border: 1px solid rgba(255, 255, 255, .45); }
#bpop .x:hover { background: rgba(255, 255, 255, .28); }
#bpop .bp-view { position: absolute; left: 0; right: 0; top: 84px; bottom: 54px; display: flex; align-items: center; justify-content: center; }
#bpop .bp-sp { display: flex; box-shadow: 0 30px 80px rgba(0, 0, 0, .5); transition: opacity .28s ease, transform .4s cubic-bezier(.2, .8, .2, 1); background: #efe6d4; }
#bpop .bp-sp.out { opacity: 0; transform: translateX(calc(var(--dir, 1) * -18px)); }
#bpop .bp-sp img { display: block; width: var(--pw); height: var(--ph); object-fit: cover; cursor: pointer; user-select: none; -webkit-user-drag: none; }
#bpop .bp-sp img + img { box-shadow: inset 10px 0 18px -14px rgba(0, 0, 0, .35); }
#bpop .bp-ar { position: absolute; top: 50%; z-index: 2; width: 50px; height: 50px; margin-top: -25px; border-radius: 50%; padding: 0; display: flex; align-items: center; justify-content: center; cursor: pointer; color: #fff;
  background: rgba(255, 255, 255, .12); border: 1px solid rgba(255, 255, 255, .45); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); transition: background .2s ease, opacity .25s ease; }
#bpop .bp-ar:hover { background: rgba(255, 255, 255, .26); }
#bpop .bp-ar:disabled { opacity: .25; cursor: default; }
#bpop .bp-ar svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
#bpop .bp-prev { left: clamp(12px, 2.4vw, 40px); } #bpop .bp-next { right: clamp(12px, 2.4vw, 40px); }
#bpop .bp-bar { position: absolute; left: 50%; bottom: 22px; width: min(420px, 60vw); height: 3px; margin-left: calc(min(420px, 60vw) / -2); border-radius: 3px; background: rgba(255, 255, 255, .16); overflow: hidden; }
#bpop .bp-bar i { display: block; height: 100%; width: 0; background: rgba(244, 234, 214, .85); border-radius: 3px; transition: width .35s ease; }
#bpop button:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
@media (max-width: 640px) { #bpop .bp-t b { font-size: 20px; } #bpop .bp-n { display: none; } #broDl { padding: 10px 14px; font-size: 13px; } #bpop .bp-top { gap: 10px; } #bpop .bp-ar { width: 40px; height: 40px; margin-top: -20px; } }
'''

ICON_OLD = '<button type="button" class="ln-tab" id="lnWell" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19c-2.5-2-3.5-4.5-3.5-7S10 6.5 12 4.5c2 2 3.5 5 3.5 7.5s-1 5-3.5 7Z"/><path d="M12 19c-3.5 0-7-2-8.5-6 2.2-.6 4.3-.3 6 .8"/><path d="M12 19c3.5 0 7-2 8.5-6-2.2-.6-4.3-.3-6 .8"/></svg>Wellness</button>'
ICON_NEW = '<button type="button" class="ln-tab" id="lnBro" aria-pressed="false" aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.2C9.6 4.6 6.4 4.3 3 5.3v13.4c3.4-1 6.6-.7 9 .9 2.4-1.6 5.6-1.9 9-.9V5.3c-3.4-1-6.6-.7-9 .9Z"/><path d="M12 6.2v13.4"/><path d="M5.8 9.2c1.4-.3 2.8-.2 4 .3M5.8 12.2c1.4-.3 2.8-.2 4 .3M14.2 9.5c1.2-.5 2.6-.6 4-.3M14.2 12.5c1.2-.5 2.6-.6 4-.3"/></svg>Brochure</button>'

HTML = '''<div id="bpop" class="ov" aria-hidden="true" role="dialog" aria-label="Selvatica brochure">
  <div class="bp-top">
    <div class="bp-t"><span>Selv&aacute;tica Residences</span><b>Brochure</b></div>
    <div class="bp-n" id="broN"></div>
    <button type="button" id="broDl"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/></svg>Download PDF</button>
    <button type="button" class="x" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  </div>
  <div class="bp-view"><div class="bp-sp" id="broSp"></div></div>
  <button type="button" class="bp-ar bp-prev" id="broPrev" aria-label="Previous pages"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>
  <button type="button" class="bp-ar bp-next" id="broNext" aria-label="Next pages"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>
  <div class="bp-bar"><i id="broBar"></i></div>
</div>
'''

JS = r'''<script id="broJs">
(function () {   // Brochure pop-up: the cover, the spreads 2-3 ... 38-39 and the back cover; single pages on a portrait window
  var N = 40, pop = document.getElementById("bpop"), sp = document.getElementById("broSp"), btn = document.getElementById("lnBro");
  if (!pop || !btn) return;
  var view = pop.querySelector(".bp-view"), prev = document.getElementById("broPrev"), next = document.getElementById("broNext"), cur = 1, busy = 0, lastFocus = null;
  function src(p) { return "brochure/p" + (p < 10 ? "0" : "") + p + ".webp"; }
  function single() { return innerWidth < innerHeight || innerWidth < 760; }
  function pages(p) { if (single() || p === 1 || p === N) return [p]; var a = p % 2 ? p - 1 : p; return [a, a + 1]; }   // spreads start on an even page
  function step(d) { var pg = pages(cur); return d > 0 ? pg[pg.length - 1] + 1 : pg[0] - 1; }
  var cache = {};
  function pre(p) { if (p < 1 || p > N || cache[p]) return; var i = new Image(); i.decoding = "async"; i.src = src(p); cache[p] = i; }
  function size(n) {
    var W = view.clientWidth - (innerWidth < 640 ? 24 : 150), H = view.clientHeight, ph = Math.min(H, W / (n * 0.75));
    sp.style.setProperty("--ph", Math.floor(ph) + "px"); sp.style.setProperty("--pw", Math.floor(ph * 0.75) + "px");
  }
  function info() {
    var pg = pages(cur), a = pg[0], b = pg[pg.length - 1];
    document.getElementById("broN").textContent = (a === b ? "Page " + a : "Pages " + a + "–" + b) + " of " + N;
    document.getElementById("broBar").style.width = (b / N * 100).toFixed(1) + "%";
    prev.disabled = a <= 1; next.disabled = b >= N;
  }
  function render() {
    var pg = pages(cur), h = "";
    pg.forEach(function (p, k) { h += '<img src="' + src(p) + '" alt="Brochure page ' + p + '" draggable="false" data-side="' + (pg.length === 1 ? 0 : k ? 1 : -1) + '">'; });
    sp.innerHTML = h; size(pg.length); info();
    pre(step(1)); pre(step(1) + 1); pre(step(-1)); pre(step(-1) - 1);
  }
  function go(d) {
    var t = step(d); if (t < 1 || t > N || busy) return;
    busy = 1; sp.style.setProperty("--dir", d); sp.classList.add("out");
    setTimeout(function () {
      cur = t; render();
      var imgs = sp.querySelectorAll("img"), left = imgs.length;
      function done() { if (--left > 0) return; sp.style.setProperty("--dir", -d); sp.classList.remove("out"); busy = 0; }
      Array.prototype.forEach.call(imgs, function (im) { if (im.complete) done(); else { im.onload = im.onerror = done; } });
    }, 220);
  }
  function open() {
    lastFocus = document.activeElement; cur = 1; sp.classList.remove("out"); busy = 0;
    pop.classList.add("on"); pop.setAttribute("aria-hidden", "false"); render(); pop.querySelector(".x").focus({ preventScroll: true });
  }
  function close() { pop.classList.remove("on"); pop.setAttribute("aria-hidden", "true"); if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); }
  btn.addEventListener("click", open);
  btn.addEventListener("pointerenter", function () { pre(1); pre(2); pre(3); }, { once: true });
  prev.addEventListener("click", function () { go(-1); }); next.addEventListener("click", function () { go(1); });
  document.getElementById("broDl").addEventListener("click", function (e) { e.preventDefault(); });   // not active yet: the PDF download comes later
  sp.addEventListener("click", function (e) {   // a click on the right page turns forward, on the left page back
    var im = e.target.closest && e.target.closest("img"); if (!im) return;
    var s = +im.getAttribute("data-side"); if (!s) { var r = im.getBoundingClientRect(); s = e.clientX > r.left + r.width / 2 ? 1 : -1; }
    go(s);
  });
  pop.addEventListener("click", function (e) { if (e.target === pop || e.target === view || (e.target.closest && e.target.closest(".x"))) close(); });
  ["pointerdown", "pointermove", "wheel", "touchstart", "touchmove"].forEach(function (t) { pop.addEventListener(t, function (e) { e.stopPropagation(); }, { passive: true }); });
  var sx = null;
  pop.addEventListener("touchstart", function (e) { sx = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  pop.addEventListener("touchend", function (e) { if (sx === null || !e.changedTouches.length) return; var dx = e.changedTouches[0].clientX - sx; sx = null; if (Math.abs(dx) > 50) go(dx < 0 ? 1 : -1); }, { passive: true });
  addEventListener("keydown", function (e) {
    if (!pop.classList.contains("on")) return;
    var k = e.key;
    if (k === "Escape") close();
    else if (k === "ArrowRight" || k === "ArrowDown" || k === "PageDown") go(1);
    else if (k === "ArrowLeft" || k === "ArrowUp" || k === "PageUp") go(-1);
    else if (k === "Home") { cur = 1; render(); } else if (k === "End") { cur = N; render(); }
    else if (k === "Tab") return;
    else return;
    e.preventDefault(); e.stopImmediatePropagation();
  }, true);
  addEventListener("resize", function () { if (pop.classList.contains("on")) render(); });
})();
</script>
'''

def patch(s):
    ch = []
    if 'id="bpop"' not in s:
        a = "/* ---- Screens added on top: the plan screen"
        if a not in s: sys.exit("css anchor missing")
        s = s.replace(a, CSS + "\n" + a, 1); ch.append("css")
        a = "<!-- LOGIN-DEMO:BEGIN -->"
        if a not in s: sys.exit("html anchor missing")
        s = s.replace(a, HTML + a, 1); ch.append("html")
    if 'id="lnBro"' not in s:
        if ICON_OLD not in s: sys.exit("wellness button missing")
        s = s.replace(ICON_OLD, ICON_NEW, 1); ch.append("button")
    if 'id="broJs"' not in s:
        a = "<!-- LOGIN-DEMO:END -->"
        if a not in s: sys.exit("js anchor missing")
        s = s.replace(a, a + "\n" + JS, 1); ch.append("js")
    return s, ch

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
