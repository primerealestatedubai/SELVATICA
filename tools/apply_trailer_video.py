"""Trailer tile: a silent loop of the new trailer plays in the tile (site/px_trailer.mp4, still
site/px_trailer.webp under it), and a click plays the full trailer with sound in a pop-up
(site/trailer.mp4). Replaces the YouTube link of apply_trailer_yt.py. Idempotent.

The dev artifact is at its 256 MB file limit, so its copy of the page plays the trailer from the
artifact's asset store instead: src="/_blob/c5784483d9a8aab416e21197b120ba0d" (assets capability).
Keep that src in the artifact copy when re-running scripts on it."""
import sys

YT_OLD = ('    gid("lnTrailer").addEventListener("click", function () { var w = window.open("https://youtu.be/wFxiVZf_yQ4", "_blank"); if (w) w.opener = null; else { t.textContent = "Watch the trailer: youtu.be/wFxiVZf_yQ4"; t.classList.add("on"); clearTimeout(tm); tm = setTimeout(function () { t.classList.remove("on"); }, 5000); } });   // the trailer on YouTube (apply_trailer_yt.py)')
JS_NEW = ('    (function () {   // the trailer pop-up (apply_trailer_video.py)\n'
          '      var tp = gid("trlPop"), tv = gid("trlVid");\n'
          '      function tClose() { tp.classList.remove("on"); tp.setAttribute("aria-hidden", "true"); tv.pause(); }\n'
          '      gid("lnTrailer").addEventListener("click", function () { tp.classList.add("on"); tp.setAttribute("aria-hidden", "false"); try { tv.currentTime = 0; } catch (e) {} var pr = tv.play(); if (pr && pr.catch) pr.catch(function () {}); });\n'
          '      tp.querySelector(".x").addEventListener("click", tClose);\n'
          '      tp.addEventListener("click", function (e) { if (e.target === tp) tClose(); });\n'
          '      document.addEventListener("keydown", function (e) { if (e.key === "Escape" && tp.classList.contains("on")) { e.stopImmediatePropagation(); tClose(); } }, true);\n'
          '    })();')

POP = ('<div id="trlPop" class="ov" aria-hidden="true" role="dialog" aria-label="Selv&aacute;tica trailer">\n'
       '  <div class="card"><video id="trlVid" src="trailer.mp4" poster="trailer_poster.webp" controls playsinline preload="none"></video>'
       '<button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div>\n'
       '</div>\n\n')
PCC = '<div id="pcc" aria-hidden="true" role="dialog" aria-label="Purchase Command Center">'

CSS_OLD = "#lnTrailer .px-im { background-image: url(px_trailer.webp?v=yt1); }\n"
CSS_NEW = ("#lnTrailer .px-im { background-image: url(px_trailer.webp?v=tv1); }\n"
           "#lnTrailer .px-vid { position: absolute; inset: 0; display: block; width: 100%; height: 100%; object-fit: cover; pointer-events: none; }   /* the trailer loop (apply_trailer_video.py) */\n"
           "#trlPop { background: rgba(6, 12, 24, .72); }\n"
           "#trlPop .card { width: min(92vw, calc(86vh * 16 / 9)); aspect-ratio: 16 / 9; border-radius: 18px; overflow: hidden; background: #000; box-shadow: 0 30px 80px rgba(0, 0, 0, .45); }\n"
           "#trlPop video { display: block; width: 100%; height: 100%; object-fit: contain; background: #000; }\n"
           "#trlPop .x { top: 14px; right: 14px; }\n")

TILE_OLD = '<button type="button" class="px-b" id="lnTrailer"><i class="px-im" aria-hidden="true"></i>'
TILE_NEW = ('<button type="button" class="px-b" id="lnTrailer"><i class="px-im" aria-hidden="true">'
            '<video class="px-vid" src="px_trailer.mp4" muted loop autoplay playsinline preload="auto" disablepictureinpicture></video></i>')

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if JS_NEW not in s:
        assert s.count(YT_OLD) == 1, (p, "js"); s = s.replace(YT_OLD, JS_NEW)
    if 'id="trlPop"' not in s:
        assert s.count(PCC) == 1, (p, "pcc"); s = s.replace(PCC, POP + PCC)
    if CSS_NEW not in s:
        assert s.count(CSS_OLD) == 1, (p, "css"); s = s.replace(CSS_OLD, CSS_NEW)
    if TILE_NEW not in s:
        assert s.count(TILE_OLD) == 1, (p, "tile"); s = s.replace(TILE_OLD, TILE_NEW)
    open(p, "w", encoding="utf-8").write(s)
    print("ok", p)
