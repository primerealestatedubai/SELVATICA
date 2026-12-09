import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
# 1. the intro video element, next to the snapshot canvas
rep('''(function () { var l = WSETS[20].R.length ? WSETS[20].R : WSETS[30].R, e = l[l.length - 1]; if (e) e.parentNode.insertBefore(wsnap, e.nextSibling); })();''',
'''(function () { var l = WSETS[20].R.length ? WSETS[20].R : WSETS[30].R, e = l[l.length - 1]; if (e) e.parentNode.insertBefore(wsnap, e.nextSibling); })();
  var vintro = document.createElement("video"); vintro.id = "vintro"; vintro.className = "vid"; vintro.muted = true; vintro.setAttribute("muted", ""); vintro.setAttribute("playsinline", ""); vintro.playsInline = true; vintro.preload = "none"; vintro.setAttribute("aria-hidden", "true");   // level 20: the plan flies into the living room (the building flight's lift, played backwards) when the tour starts
  vintro.setAttribute("data-src", "plan_living20.mp4"); vintro.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vintro, wsnap.nextSibling);''')
rep('''.concat(WA).concat([wsnap]).forEach(''','''.concat(WA).concat([wsnap, vintro]).forEach(''')
# 2. load it right after the flight
rep('''    var chain = Promise.all([vload(v1), vload(lv === 30 ? v5 : v7)]);          // the flight comes first''',
'''    var chain = Promise.all([vload(v1), vload(lv === 30 ? v5 : v7)]);          // the flight comes first
    if (lv === 20) chain = chain.then(function () {
      var url = vintro.getAttribute("data-src");
      return fetch(url).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (bl) { vintro.src = URL.createObjectURL(bl); }, function () { vintro.src = url; }).then(function () { vintro.preload = "auto"; vintro.load(); });
    });''')
# 3. enterTour
rep('''    if (wLvl === 20) {                               // level 20: no front-door clips, the plan fades straight into the living room (where the first clips would have ended, matching the picture in the box)
      var lp = wE("E02");
      wTeleport(lp, 1, function () { if (Math.abs(wTau - lp) > 0.12) wT = lp / wTotal; });   // (if the footage has not arrived yet, it plays there as before)
    } else''',
'''    if (wLvl === 20) {                               // level 20: no front-door clips; the plan flies into the living room (its own clip), and the footage waits there on the same picture
      var lp = wE("E02");
      if (vintro.readyState >= 2 && vintro.duration) {
        var s = wSrc(wItemAt(lp, 1), 1, lp), t0 = performance.now(), fin = false;
        wTele = true; wTau = lp; wT = lp / wTotal; wAct && wAct.pause();
        try { vintro.currentTime = 0; } catch (e) {}
        vintro.style.opacity = 1; dirty = true;
        var pr = vintro.play(); if (pr && pr.catch) pr.catch(function () {});
        (function run() {
          var end = vintro.ended || vintro.currentTime >= vintro.duration - 0.05;
          if (!end && performance.now() - t0 < 12000) { dirty = true; requestAnimationFrame(run); return; }
          vintro.pause();                             // the last picture stays up until the walkthrough footage is on the very same frame
          (function land() {
            if (wAt(s.el, s.t) || performance.now() - t0 > 16000) {
              wShow(s.el); dirty = true;
              requestAnimationFrame(function () { requestAnimationFrame(function () { vintro.style.opacity = 0; dirty = true; wTele = false; }); });
              return;
            }
            wPark(s); dirty = true; requestAnimationFrame(land);
          })();
        })();
      } else wTeleport(lp, 1, function () { if (Math.abs(wTau - lp) > 0.12) wT = lp / wTotal; });   // (clip not loaded yet: the old fade)
    } else''')
open(p,'w').write(s)
