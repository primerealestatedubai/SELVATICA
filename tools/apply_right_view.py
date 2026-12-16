# Right view / Left view buttons at the bottom of the building view.
# Right view: the camera moves from the front of the building round to its right side (right.mp4, Higgsfield cinematic_studio_video_v2, 4 s,
# Topaz 1080p); the left and right boxes fade out for the move and come back when it ends. Left view (only available from the right view)
# plays it back (right_r.mp4 = right.mp4 backwards). A left view for the front still has no clip, so Left view is greyed out on the front.
# usage: python3 tools/apply_right_view.py <html file> ...
import sys

EDITS = [
 # the two clips, after the social still
 ('<img id="socimg" class="vid" alt="" draggable="false">',
  '<img id="socimg" class="vid" alt="" draggable="false">\n'
  '  <video id="vrt" class="vid" src="right.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n'
  '  <video id="vrtr" class="vid" src="right_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>'),
 # the buttons
 ('<button type="button" aria-pressed="true">Front</button><button type="button" aria-pressed="false">Left</button><button type="button" aria-pressed="false">Rear</button><button type="button" aria-pressed="false">Right</button>',
  '<button type="button" id="vwL" aria-pressed="false" disabled>&larr; Left view</button><button type="button" id="vwR" aria-pressed="false">Right view &rarr;</button>'),
 # their look: small blue pills like the other buttons, the current view in cream
 ('#fToggle { display: none; }\n',
  '#fToggle { display: none; }\n'
  '#ui #viewsw { display: flex !important; gap: 10px; padding: 0; border-radius: 0; background: none; border: 0; box-shadow: none; -webkit-backdrop-filter: none; backdrop-filter: none; }\n'
  '#ui #viewsw button { min-width: 0; padding: calc(10px * var(--ps)) calc(20px * var(--ps)); border-radius: 999px; font: 500 calc(14.5px * var(--ps)) / 1 var(--font-body); letter-spacing: .01em; white-space: nowrap; color: #fff; cursor: pointer;\n'
  '  background: var(--blue); border: 1px solid var(--blue-edge); box-shadow: var(--blue-shadow); -webkit-backdrop-filter: blur(12px) saturate(1.2); backdrop-filter: blur(12px) saturate(1.2); transition: opacity .3s ease, filter .2s ease, background .25s ease, color .25s ease; }\n'
  '#ui #viewsw button:hover:not(:disabled):not([aria-pressed="true"]) { color: #fff; filter: brightness(1.15); }\n'
  '#ui #viewsw button[aria-pressed="true"] { background: linear-gradient(180deg, #ffffff, #f1ead9); color: #1f4a86; border-color: rgba(255, 255, 255, .9); box-shadow: 0 2px 10px rgba(8, 22, 48, .3); filter: none; }\n'
  '#ui #viewsw button:disabled { opacity: .4; cursor: default; }\n'),
 # the clips are sized, masked and drawn like the other clips
 ('socimg = document.getElementById("socimg"), topimg', 'socimg = document.getElementById("socimg"), vrt = document.getElementById("vrt"), vrtr = document.getElementById("vrtr"), topimg'),
 ('[tower, v1, v2, vsoc, vsocr, socimg].forEach', '[tower, v1, v2, vsoc, vsocr, vrt, vrtr, socimg].forEach'),
 ('vsoc, vsocr, socimg, topimg, planMain', 'vsoc, vsocr, vrt, vrtr, socimg, topimg, planMain'),
 ('var srcEl = atTop ? tower : (+vsocr.style.opacity > 0 ? vsocr :', 'var srcEl = atTop ? tower : (+vrtr.style.opacity > 0 ? vrtr : +vrt.style.opacity > 0 ? vrt : +vsocr.style.opacity > 0 ? vsocr :'),
 ('[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr].concat(WA).forEach(function (v) { if (+v.style.opacity > 0) frameFor(v); })', '[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr, vrt, vrtr].concat(WA).forEach(function (v) { if (+v.style.opacity > 0) frameFor(v); })'),
 # no floor bands on the right view (they are drawn for the front view)
 ('  function setBand(b) {\n    if (b === current) return;',
  '  function setBand(b) {\n    if (b && mode === "right") return;                   // the right view has no floor bands (they are drawn for the front view)\n    if (b === current) return;'),
 # the old toggle-only code goes
 ('  [].forEach.call(document.querySelectorAll("#viewsw button"), function (bt) {   // Front / Left / Rear / Right: only toggles for now\n'
  '    bt.addEventListener("click", function () { [].forEach.call(document.querySelectorAll("#viewsw button"), function (o) { o.setAttribute("aria-pressed", o === bt ? "true" : "false"); }); });\n'
  '  });\n',
  '  // (the Left view / Right view buttons are wired below, after the social area code)\n'),
 # the behaviour
 ('  gid("lnSocial").addEventListener("pointerenter", function () { vload(vsoc); });\n',
  '''  // Left view / Right view (buttons at the bottom of the building view). Right view: the camera moves round the building from the front to the right side (right.mp4, one clip);
  // the boxes fade out for the move and come back when it ends. Left view (from the right view) plays it back (right_r.mp4 is right.mp4 backwards). Any other button pressed
  // while on the right view first goes back to the front, then does its job.
  var RATE_VIEW = 1.15;                            // playback speed of the move both ways (1 = natural, 4 s; 1.15 = about 3.5 s)
  var vwL = gid("vwL"), vwR = gid("vwR");
  function viewBtns() {
    vwR.setAttribute("aria-pressed", mode === "right" ? "true" : "false");
    vwR.disabled = mode !== "hub" && mode !== "right"; vwL.disabled = mode !== "right";
  }
  function goRight() {
    if (mode !== "hub") return;
    if (availOn) availSet(false);
    mode = "rvpl"; atTop = false; var my = ++token; viewBtns();
    setBand(null); shade.classList.add("dim"); ui.classList.add("hide");
    vrt.pause(); vrtr.style.opacity = 0;
    vload(vrt).then(function () { return seekTo(vrt, 0); }).then(function () {
      if (my !== token) return;
      vrt.playbackRate = RATE_VIEW; vrt.style.opacity = 1; var pr = vrt.play(); if (pr && pr.catch) pr.catch(function () {});
      (function loop() {
        if (my !== token) return;
        var d = vrt.duration || 4.04; dirty = true;
        if (vrt.currentTime < d - 0.05 && !vrt.ended) { requestAnimationFrame(loop); return; }
        vrt.pause(); mode = "right"; viewBtns(); vload(vrtr);
        shade.classList.remove("dim"); ui.classList.remove("hide");   // the boxes come back when the move is over
      })();
    });
  }
  function goFront(after) {
    if (mode !== "right") return;
    mode = "rvpl"; var my = ++token; viewBtns();
    shade.classList.add("dim"); ui.classList.add("hide");
    vrtr.pause();
    vload(vrtr).then(function () { return seekTo(vrtr, 0); }).then(function () {
      if (my !== token) return;
      vrtr.playbackRate = RATE_VIEW; vrtr.style.opacity = 1; vrt.style.opacity = 0; var pr = vrtr.play(); if (pr && pr.catch) pr.catch(function () {});
      (function loop() {
        if (my !== token) return;
        var d = vrtr.duration || 4.04; dirty = true;
        if (vrtr.currentTime < d - 0.05 && !vrtr.ended) { requestAnimationFrame(loop); return; }
        vrtr.pause(); mode = "hub"; atTop = true; show(0); viewBtns(); shade.classList.remove("dim"); ui.classList.remove("hide");
        requestAnimationFrame(function () { if (my === token) vrtr.style.opacity = 0; });
        if (after) after();
      })();
    });
  }
  vwR.addEventListener("click", goRight);
  vwL.addEventListener("click", function () { goFront(); });
  vwR.addEventListener("pointerenter", function () { vload(vrt); });
  vwL.addEventListener("pointerenter", function () { vload(vrtr); });
  ["lnAvail", "lnRoof", "lnSocial", "matchBtn"].forEach(function (id) {
    gid(id).addEventListener("click", function (e) { if (mode !== "right") return; e.stopImmediatePropagation(); var b = this; goFront(function () { b.click(); }); }, true);
  });
  window.addEventListener("keydown", function (e) { if (e.key === "Escape" && mode === "right") goFront(); });
  setTimeout(function () { vload(vrt).then(function () { return vload(vrtr); }); }, 25000);   // both clips are fetched quietly once the rest has had its turn
  viewBtns();
  gid("lnSocial").addEventListener("pointerenter", function () { vload(vsoc); });
'''),
]

for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'function goRight()' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
