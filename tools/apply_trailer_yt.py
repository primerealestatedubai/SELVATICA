"""Trailer tile: the new trailer (YouTube wFxiVZf_yQ4). The tile picture is its thumbnail
(site/px_trailer.webp); a click opens the trailer on YouTube in a new tab. Idempotent."""
import sys
URL = "https://youtu.be/wFxiVZf_yQ4"
R = [
    ('    gid("lnTrailer").addEventListener("click", function () { soon("Trailer"); });',
     '    gid("lnTrailer").addEventListener("click", function () { var w = window.open("' + URL + '", "_blank"); if (w) w.opener = null; else { t.textContent = "Watch the trailer: youtu.be/wFxiVZf_yQ4"; t.classList.add("on"); clearTimeout(tm); tm = setTimeout(function () { t.classList.remove("on"); }, 5000); } });   // the trailer on YouTube (apply_trailer_yt.py)'),
    ("#lnTrailer .px-im { background-image: url(px_trailer.webp); }",
     "#lnTrailer .px-im { background-image: url(px_trailer.webp?v=yt1); }\n#lnav:not(.px-meas) #lnTrailer .px-im { background-position: center; }"),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for old, new in R:
        if new in s: continue
        assert s.count(old) == 1, (p, old[:60]); s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s); print("ok", p)
