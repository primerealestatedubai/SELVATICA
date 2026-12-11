# Rooftop pool icon: one continuous clip (corner view -> pool side view) replaces the "half-way down the terrace clip + dissolve to the pool view".
# The clip (pool_flight.mp4) is #vp, stacked above #v8. Forward: vp plays; at its last picture v8 (the pool view, last frame of stage14) is switched on beneath and vp fades out.
# Back: vp is put on top at its last picture, v8 is hidden, vp is scrubbed in reverse to the corner view.
import sys
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
p=W+'/site2/artifact_tpl.html'; s=open(p).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:80]); s=s.replace(old,new)
rep('<video id="v8" class="vid" src="stage14.mp4" muted playsinline preload="none" aria-hidden="true"></video>',
    '<video id="v8" class="vid" src="stage14.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n  <video id="vp" class="vid" src="pool_flight.mp4" muted playsinline preload="none" aria-hidden="true"></video>')
rep('var v8 = document.getElementById("v8"), v6 = document.getElementById("v6"),','var v8 = document.getElementById("v8"), vp = document.getElementById("vp"), v6 = document.getElementById("v6"),')
rep('[v1, v2, v3, v5, v6, v7, v8, planMain, planTop, areasSvg, availSvg].concat(WA)','[v1, v2, v3, v5, v6, v7, v8, vp, planMain, planTop, areasSvg, availSvg].concat(WA)')
rep('if (OX > 0.5 && mode !== "hub") [v1, v2, v3, v5, v6, v7, v8].concat(WA)','if (OX > 0.5 && mode !== "hub") [v1, v2, v3, v5, v6, v7, v8, vp].concat(WA)')
rep('[v1, v2, v3, v5, v6, v7, v8].filter(function (v) { return v.__ld','[v1, v2, v3, v5, v6, v7, v8, vp].filter(function (v) { return v.__ld')
rep('var LOW = [v2, v3, v8, v6],','var LOW = [v2, v3, v8, v6, vp],')
rep('vload(v6); vload(v8);                         // the terrace and pool clips','vload(v6); vload(v8); vload(vp);              // the terrace and pool clips')
rep('var srcEl = atTop ? tower : (+v8.style.opacity > 0 ? v8 :','var srcEl = atTop ? tower : (+vp.style.opacity > 0 ? vp : +v8.style.opacity > 0 ? v8 :')
rep('var SPOT = {','var RATE_PCLIP = 2;                              // playback speed of the pool clip (1 = natural, 8 s; 2 = 4 s)\n  var SPOT = {')
# forward: the pool uses its own clip
old_go=s[s.index('  function goSpot(pool) {'):s.index('  function backSpot() {')]
new_go='''  function goSpot(pool) {
    if (mode !== "roof") return;
    mode = "spotpl"; var my = ++token; spotOn(false); backBtn.classList.remove("on"); cta.classList.remove("on");
    spotKind = pool ? "pool" : "terrace"; v8ok = false; scrollLive = false; poolView = false;
    var p8 = pool ? seekTo(v8, (v8.duration || 18) - 0.04) : vload(v8).then(function () { return seekTo(v8, 0); });   // the pool view (the last picture of the footage) / the start of the scroll clip waits ready, out of sight
    p8.then(function () { if (my === token) v8ok = true; });
    if (pool) {                                    // the pool: one clip, the corner view down to the pool side view, then the scroll clip takes over from its last picture
      vp.pause(); vp.playbackRate = RATE_PCLIP;
      seekTo(vp, 0).then(function () {
        if (my !== token) return;
        vp.style.transition = "opacity .25s ease"; vp.style.opacity = 1; var pr = vp.play(); if (pr && pr.catch) pr.catch(function () {});
        (function loop() {
          if (my !== token) return;
          if (vp.currentTime < (vp.duration || 8) - 0.06 && !vp.ended) { dirty = true; requestAnimationFrame(loop); return; }
          vp.pause(); dirty = true; scrollT = scrollC = 0;
          p8.then(function () {
            if (my !== token) return;
            v8.style.transition = ""; v8.style.opacity = 1; dirty = true;               // the pool view comes on beneath the clip's last picture, which then fades away
            vp.style.transition = "opacity .5s ease"; vp.style.opacity = 0;
            var fa = performance.now();
            (function fade() { if (my !== token) return; dirty = true; if (performance.now() - fa < 560) { requestAnimationFrame(fade); return; } vp.style.transition = ""; poolView = true; mode = "spot"; backBtn.classList.add("on"); spHint.classList.add("on"); scrollStart(); })();
          });
        })();
      });
      return;
    }
    v6.pause(); v6.playbackRate = RATE6;
    seekTo(v6, 0).then(function () {
      if (my !== token) return;
      v6.style.opacity = 1; var pr = v6.play(); if (pr && pr.catch) pr.catch(function () {});
      (function loop() {
        if (my !== token) return;
        if (v6.currentTime < (v6.duration || 5) - 0.05 && !v6.ended) { dirty = true; requestAnimationFrame(loop); return; }
        v6.pause(); dirty = true; scrollT = scrollC = 0;
        mode = "spot"; backBtn.classList.add("on"); spHint.classList.add("on"); scrollStart();
      })();
    });
  }
'''
s=s.replace(old_go,new_go)
# back: the pool clip runs in reverse
old_dis='if (poolView) { poolView = false; v8.style.transition = "opacity .9s ease"; v8.style.opacity = 0; var fb0 = performance.now(); (function fo() { if (my !== token) return; dirty = true; if (performance.now() - fb0 < 950) { requestAnimationFrame(fo); return; } v8.style.transition = ""; reverse(true); })(); }   // dissolve back to the half-way terrace picture, then the camera rises to the corner view'
assert s.count(old_dis)==1
new_dis='if (poolView) { poolView = false; reversePool(); }   // the pool clip runs backwards: the camera rises from the pool deck to the corner view'
s=s.replace(old_dis,new_dis)
old_rev='    function reverse(half) {'
new_rev='''    function reversePool() {
      var d = vp.duration || 8, last = d - 0.04, t0;
      vp.pause(); sPool.want = last; vp.style.transition = "";
      seekTo(vp, last).then(function () {
        if (my !== token) return;
        vp.style.opacity = 1; dirty = true;
        requestAnimationFrame(function () { requestAnimationFrame(function () {          // the clip's last picture is on screen: now the pool view beneath it can go
          if (my !== token) return;
          v8.style.transition = ""; v8.style.opacity = 0; dirty = true; t0 = performance.now();
          (function loop(now) {
            if (my !== token) return;
            var t = Math.max(0, last - (now - t0) / 1000 * RATE_PCLIP);
            sPool.seek(t); dirty = true;
            if (t > 0) { requestAnimationFrame(loop); return; }
            seekTo(vp, 0).then(function () {
              if (my !== token) return;
              scrubbing = false; vp.style.transition = "opacity .3s ease"; vp.style.opacity = 0; dirty = true;
              setTimeout(function () { if (my !== token) return; vp.style.transition = ""; mode = "roof"; backBtn.classList.add("on"); showCta("Show top view"); dirty = true; }, 330);
            });
          })(t0);
        }); });
      });
    }
    function reverse(half) {'''
assert s.count(old_rev)==1
s=s.replace(old_rev,new_rev)
rep('var s6 = new Scrubber(v6), spotIn','var s6 = new Scrubber(v6), sPool = new Scrubber(vp), spotIn')
open(p,'w').write(s); print('patched')
