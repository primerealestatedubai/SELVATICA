p='site2/artifact_tpl.html'; s=open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:70],s.count(o)); s=s.replace(o,n)
# hint pill (same look as the tour's)
rep('#tbHint { position: absolute;','#tbHint, #spHint { position: absolute;')
rep('#tbHint.on { opacity: 1; transform: translateX(-50%); }','#tbHint.on, #spHint.on { opacity: 1; transform: translateX(-50%); }\n#spHint { bottom: max(34px, env(safe-area-inset-bottom, 0px)); }   /* the rooftop: bottom centre */')
rep('<div id="tbHint" aria-hidden="true">Select an area or scroll to explore</div>','<div id="tbHint" aria-hidden="true">Select an area or scroll to explore</div>\n  <div id="spHint" aria-hidden="true">Scroll to explore</div>')
# prefetch the two rooftop clips as soon as the rooftop opens
rep('  function go() {                                 // forward: native playback, clip 1 then clip 2\n    if (mode !== "hub") return;','  function go() {                                 // forward: native playback, clip 1 then clip 2\n    if (mode !== "hub") return;\n    vload(v6); vload(v8);                         // the terrace and pool clips are fetched while the camera flies up')
# goSpot
rep('    var p8 = pool ? seekTo(v8, (v8.duration || 18) - 0.04) : null;                  // the pool view (the last picture of the footage) waits ready, out of sight',
    '    spotKind = pool ? "pool" : "terrace"; v8ok = false; scrollLive = false; poolView = false;\n    var p8 = pool ? seekTo(v8, (v8.duration || 18) - 0.04) : vload(v8).then(function () { return seekTo(v8, 0); });   // the pool view (the last picture of the footage) / the start of the scroll clip waits ready, out of sight\n    p8.then(function () { if (my === token) v8ok = true; });')
rep('        if (!pool) { mode = "spot"; backBtn.classList.add("on"); return; }','        if (!pool) { mode = "spot"; backBtn.classList.add("on"); spHint.classList.add("on"); scrollStart(); return; }')
rep('poolView = true; mode = "spot"; backBtn.classList.add("on"); })();','poolView = true; mode = "spot"; backBtn.classList.add("on"); spHint.classList.add("on"); scrollStart(); })();')
# backSpot: ease the scroll back to the start at a steady speed first
i=s.index('    mode = "spotpl"; var my = ++token; backBtn.classList.remove("on"); v6.pause();\n    scrollCue.classList.remove("on");')
j=s.index('      scrollC = 0; poolBack = false; scrollLive = false; scrubbing = true;')
s=s[:i]+'''    mode = "spotpl"; var my = ++token; backBtn.classList.remove("on"); v6.pause(); spHint.classList.remove("on");
    scrollCue.classList.remove("on");
    scrollT = 0; poolBack = scrollC > 0.004;        // if the visitor has scrolled on, the picture first runs back to where the click left it, at a steady speed
    (function settle() {
      if (my !== token) return;
      if (scrollC > 0.004) { scrollT = 0; requestAnimationFrame(settle); return; }
'''+s[j:]
# scroll engine
i=s.index('  var SCROLL_PX = 8800;'); j=s.index('  window.addEventListener("wheel", function (e) {\n    if (mode !== "spot") return;')
s=s[:i]+'''  // The terrace scrolls forwards through the long clip up to just before the pool; the pool view scrolls backwards from the view of the sea to the run in close to the pool.
  var SPOT_END = { terrace: 7.0, pool: 9.0 };        // seconds in the 18 s clip where the scroll stops (terrace: from 0 forwards; pool: from the last picture backwards)
  var SPOT_PX = 130;                                 // wheel distance per second of footage
  var spotKind = "terrace", v8ok = false, scrollRun = false;
  var s8 = new Scrubber(v8), poolBack = false, scrollT = 0, scrollC = 0, scrollLive = false, touchY = null;
  var scrollCue = document.getElementById("scrollCue"), spHint = document.getElementById("spHint");
  function spotSpan() { var d = v8.duration || 18, a = spotKind === "pool" ? d - 0.04 : 0, b = SPOT_END[spotKind]; return { a: a, b: b, s: Math.abs(b - a) }; }
  function scrollTick() {
    if (!scrollLive) { scrollRun = false; return; }
    var sp = spotSpan(), nowT = performance.now(), dt = Math.min(0.05, (nowT - (scrollTick.t || nowT)) / 1000); scrollTick.t = nowT;
    if (poolBack) scrollC = Math.max(scrollT, scrollC - dt * RATE_POOL / sp.s);   // the way back runs at a steady speed
    else { scrollC += (scrollT - scrollC) * 0.14; if (Math.abs(scrollT - scrollC) < 0.0004) scrollC = scrollT; }
    v8.style.opacity = (poolView || scrollC > 0.002) ? 1 : 0;
    if (scrollC !== scrollTick.c) { scrollTick.c = scrollC; s8.seek(Math.max(0, Math.min(sp.a + (sp.b - sp.a) * scrollC, (v8.duration || 18) - 0.04))); dirty = true; }
    requestAnimationFrame(scrollTick);
  }
  function scrollStart() { scrollT = scrollC = 0; poolBack = false; scrollTick.c = -1; scrollTick.t = 0; scrollLive = true; if (!scrollRun) { scrollRun = true; requestAnimationFrame(scrollTick); } }
  function scrollBy(dq) {
    if (mode !== "spot" || !scrollLive) return false;
    if (!v8ok) { gate(v8); return false; }            // the clip is still arriving: the Loading pill shows meanwhile
    scrollT = Math.max(0, Math.min(1, scrollT + dq)); return true;
  }
'''+s[j:]
rep('    scrollBy(dy / SCROLL_PX);','    scrollBy(dy / (SPOT_PX * spotSpan().s));')
open(p,'w',encoding='utf-8').write(s); print('ok')
