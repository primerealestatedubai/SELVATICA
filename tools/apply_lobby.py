"""Lobby (Project Explorer > Lobby): one continuous flight from the whole building to the lobby entrance.

lobby.mp4 plays forward from the building view and rests on its last frame (the lobby entrance);
Back (or Escape) plays lobby_r.mp4 (the same clip reversed) back to the building, like the Social Area.
Both clips: 121 frames, 1920x1080, 24 fps, 5.04 s natural; RATE_LOB 1.26 plays them in 4.0 s.

Usage: python3 tools/apply_lobby.py FILE [FILE ...]   (idempotent)
"""
import sys

FUNCS = '''  // Lobby (menu box): one continuous flight from the whole building down to the lobby entrance (lobby.mp4, apply_lobby.py); Back plays it in reverse (lobby_r.mp4) to the building
  var RATE_LOB = 1.26;                             // playback speed of the lobby clip both ways (1 = natural, 5.04 s; 1.26 = 4.0 s)
  function goLobby() {
    if (mode !== "hub") return;
    if (availOn) availSet(false);
    mode = "lobpl"; atTop = false; var my = ++token;
    setBand(null); shade.classList.add("dim"); ui.classList.add("hide");
    vlob.pause(); vlobr.style.opacity = 0;
    vload(vlob).then(function () { return seekTo(vlob, 0); }).then(function () {
      if (my !== token) return;
      vlob.playbackRate = RATE_LOB; vlob.style.opacity = 1; var pr = vlob.play(); if (pr && pr.catch) pr.catch(function () {});
      (function loop() {
        if (my !== token) return;
        var d = vlob.duration || 5.04, t = vlob.currentTime;
        setScale(Math.min(1, t / d)); dirty = true;
        if (t < d - 0.05 && !vlob.ended) { requestAnimationFrame(loop); return; }
        vlob.pause(); mode = "lobby"; backBtn.classList.add("on"); vload(vlobr);
      })();
    });
  }
  function backLobby() {                           // Back plays the same flight in reverse, lobby entrance to the whole building
    if (mode !== "lobby") return;
    mode = "lobpl"; var my = ++token, uiBack = false; backBtn.classList.remove("on");
    vlobr.pause();
    vload(vlobr).then(function () { return seekTo(vlobr, 0); }).then(function () {
      if (my !== token) return;
      vlobr.playbackRate = RATE_LOB; vlobr.style.opacity = 1; vlob.style.opacity = 0; var pr = vlobr.play(); if (pr && pr.catch) pr.catch(function () {});
      (function loop() {
        if (my !== token) return;
        var d = vlobr.duration || 5.04, t = vlobr.currentTime;
        setScale(Math.max(0, 1 - t / d)); dirty = true;
        if (!uiBack && t > d * 0.85) { uiBack = true; shade.classList.remove("dim"); ui.classList.remove("hide"); }   // the boxes ease in during the last stretch
        if (t < d - 0.05 && !vlobr.ended) { requestAnimationFrame(loop); return; }
        vlobr.pause(); mode = "hub"; atTop = true; show(0); shade.classList.remove("dim"); ui.classList.remove("hide");
        requestAnimationFrame(function () { if (my === token) vlobr.style.opacity = 0; });
      })();
    });
  }
'''

EDITS = [
    # (old, new, expected count)
    ('<video id="vsocr" class="vid" src="social_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n',
     '<video id="vsocr" class="vid" src="social_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n'
     '  <video id="vlob" class="vid" src="lobby.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n'
     '  <video id="vlobr" class="vid" src="lobby_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n', 1),
    ('vsocr = document.getElementById("vsocr"), ',
     'vsocr = document.getElementById("vsocr"), vlob = document.getElementById("vlob"), vlobr = document.getElementById("vlobr"), ', 1),
    ('[tower, v1, v2, vsoc, vsocr, vrt, vrtr, socimg]', '[tower, v1, v2, vsoc, vsocr, vlob, vlobr, vrt, vrtr, socimg]', 1),
    ('[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vrt, vrtr, socimg,', '[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vlob, vlobr, vrt, vrtr, socimg,', 1),
    ('[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vrt, vrtr].concat(WA)', '[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vlob, vlobr, vrt, vrtr].concat(WA)', 1),
    ('+vsocr.style.opacity > 0 ? vsocr :', '+vlobr.style.opacity > 0 ? vlobr : +vlob.style.opacity > 0 ? vlob : +vsocr.style.opacity > 0 ? vsocr :', 1),
    ('else if (mode === "social") backSocial();', 'else if (mode === "lobby") backLobby(); else if (mode === "social") backSocial();', 2),
    ('var s = mode === "roof" || mode === "social" ||', 'var s = mode === "roof" || mode === "lobby" || mode === "social" ||', 1),
    ('    gid("lnLobby").addEventListener("click", function () { soon("Lobby"); });\n', '', 1),
    ('// Trailer and Lobby: no clip on this page yet', '// Trailer: no clip on this page yet (Lobby: apply_lobby.py)', 1),
    ('["lnAvail", "lnRoof", "lnSocial", "matchBtn"]', '["lnAvail", "lnRoof", "lnSocial", "lnLobby", "matchBtn"]', 1),
    ('  gid("lnSocial").addEventListener("click", goSocial);\n',
     '  gid("lnSocial").addEventListener("click", goSocial);\n'
     '  gid("lnLobby").addEventListener("pointerenter", function () { vload(vlob); });\n'
     '  gid("lnLobby").addEventListener("click", goLobby);\n', 1),
    ('  // Left view / Right view (buttons at the bottom of the building view).', FUNCS + '  // Left view / Right view (buttons at the bottom of the building view).', 1),
]

for path in sys.argv[1:]:
    h = open(path, encoding="utf-8").read()
    if "function goLobby()" in h:
        print(path, "unchanged"); continue
    for old, new, n in EDITS:
        c = h.count(old)
        if c != n:
            sys.exit("%s: expected %d of %r, found %d" % (path, n, old[:70], c))
    for old, new, n in EDITS:
        h = h.replace(old, new)
    open(path, "w", encoding="utf-8").write(h)
    print(path, "updated")
