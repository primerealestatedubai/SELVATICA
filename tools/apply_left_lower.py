"""Left panel: count number 20% smaller, explorer tiles 86 -> 100 px (grow upward), both boxes 30 px lower
(at the panel scale). Widths and sizes of the boxes are unchanged. Idempotent."""
import sys

PAIRS = [
    ("#filters #fCount { font: 300 31px/40px var(--font-body);", "#filters #fCount { font: 300 25px/40px var(--font-body);"),
    ("#lnav:not(.px-meas) .px-b { height: 86px; }", "#lnav:not(.px-meas) .px-b { height: 100px; }"),
    ('    n.style.top = (t0 - (nh - oh) * k * ps).toFixed(1) + "px"; f.style.top = (t0 + (oh * k + G) * ps).toFixed(1) + "px";   // the explorer on top, the finder under it\n',
     '    t0 += 30 * k * ps;                               // both boxes sit 30 px (panel scale) lower than centred on the card (apply_left_lower.py)\n'
     '    n.style.top = (t0 - (nh - oh) * k * ps).toFixed(1) + "px"; f.style.top = (t0 + (oh * k + G) * ps).toFixed(1) + "px";   // the explorer on top, the finder under it\n'),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if "apply_left_lower.py)\n" in s:
        print("already", p); continue
    for old, new in PAIRS:
        assert s.count(old) == 1, (p, old[:50])
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
