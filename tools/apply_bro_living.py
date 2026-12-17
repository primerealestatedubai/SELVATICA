"""Project Explorer: the Brochure tile shows the apartment living room (px_living.webp, from the 2508 living
room picture) instead of the brochure cover. Idempotent."""
import sys
PAIRS = [
    ("#lnBro .px-im { background-image: url(px_brochure.webp); }", "#lnBro .px-im { background-image: url(px_living.webp); }"),
    ("#lnav:not(.px-meas) #lnBro .px-im { background-position: 0% center; }", "#lnav:not(.px-meas) #lnBro .px-im { background-position: center; }"),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for old, new in PAIRS:
        if new in s: continue
        assert s.count(old) == 1, (p, old[:40]); s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s); print("ok", p)
