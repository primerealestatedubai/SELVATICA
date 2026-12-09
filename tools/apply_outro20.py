import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('''vintro.setAttribute("data-src", "plan_living20.mp4"); vintro.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vintro, wsnap.nextSibling);''',
'''vintro.setAttribute("data-src", "plan_living20.mp4"); vintro.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vintro, wsnap.nextSibling);
  var voutro = document.createElement("video"); voutro.id = "voutro"; voutro.className = "vid"; voutro.muted = true; voutro.setAttribute("muted", ""); voutro.setAttribute("playsinline", ""); voutro.playsInline = true; voutro.preload = "none"; voutro.setAttribute("aria-hidden", "true");   // level 20: Back to the overview flies from the living room out to the plan (the same clip as the way in, forwards)
  voutro.setAttribute("data-src", "living_plan20.mp4"); voutro.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(voutro, vintro.nextSibling);''')
rep('.concat([wsnap, vintro]).forEach(','.concat([wsnap, vintro, voutro]).forEach(')
rep('''    if (lv === 20) chain = chain.then(function () {
      var url = vintro.getAttribute("data-src");
      return fetch(url).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (bl) { vintro.src = URL.createObjectURL(bl); }, function () { vintro.src = url; }).then(function () { vintro.preload = "auto"; vintro.load(); });
    });''','''    if (lv === 20) [vintro, voutro].forEach(function (vx) { chain = chain.then(function () {
      var url = vx.getAttribute("data-src");
      return fetch(url).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (bl) { vx.src = URL.createObjectURL(bl); }, function () { vx.src = url; }).then(function () { vx.preload = "auto"; vx.load(); });
    }); });''')
rep('''        var pr = vintro.play(); if (pr && pr.catch) pr.catch(function () {});
        (function run() {''','''        vintro.playbackRate = W_INTRO_RATE; var pr = vintro.play(); if (pr && pr.catch) pr.catch(function () {});
        (function run() {''')
rep('var wIntro = false,','var W_INTRO_RATE = 1.5, wIntro = false,')
rep('''    if (wLvl === 20) { if (wTau > 0.3) wTeleport(0, 1, rewind); else rewind(); }       // level 20: straight from where the visitor is to the plan, the front door is not visited''',
'''    if (wLvl === 20) {                               // level 20: from where the visitor is, a fade to the living room, then the flight out to the plan (the way in, backwards in time: the same clip forwards)
      var lp = wE("E02");
      if (wTau > 0.3 && voutro.readyState >= 2 && voutro.duration) {
        wTeleport(lp, 1, function () {
          var t0 = performance.now();
          wTele = true; wTau = lp; wT = lp / wTotal;
          try { voutro.currentTime = 0; } catch (e) {}
          voutro.style.opacity = 1; dirty = true; voutro.playbackRate = W_INTRO_RATE;
          var pr = voutro.play(); if (pr && pr.catch) pr.catch(function () {});
          (function run() {
            if (!(voutro.ended || voutro.currentTime >= voutro.duration - 0.05) && performance.now() - t0 < 12000) { dirty = true; requestAnimationFrame(run); return; }
            voutro.pause(); wTele = false; done();    // (the plan under the clip is the same picture as its last frame)
            requestAnimationFrame(function () { requestAnimationFrame(function () { voutro.style.opacity = 0; dirty = true; }); });
          })();
        });
      } else if (wTau > 0.3) wTeleport(0, 1, rewind); else rewind();
    }''')
open(p,'w').write(s)
