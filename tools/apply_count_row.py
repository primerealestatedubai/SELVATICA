"""Residence Finder count row: "Matching residences" on one line, the number in the button's font (Jost).

The row keeps its 40 px line height, so the filter box keeps its exact size and position.
Idempotent: python3 -B tools/apply_count_row.py <page.html> ...
"""
import sys

MARK = "/* ---- count row: one line, number in the CTA font (apply_count_row.py) ---- */"
CSS = MARK + """
#filters .f-count .fc { align-items: center; gap: 11px; }
#filters #fCount { font: 500 31px/40px var(--font-body); letter-spacing: .01em; }
#filters .f-count .fc span { white-space: nowrap; font-size: 15px; line-height: 40px; }
"""
ANCHOR = "#lnav:not(.px-meas) .px-b { height: 86px; }\n"
SWAPS = [
    ('<span id="fCountT">Matching<br>residences</span>', '<span id="fCountT">Matching residences</span>'),
    ('ft.innerHTML = matchCnt === 1 ? "Matching<br>residence" : "Matching<br>residences";',
     'ft.textContent = matchCnt === 1 ? "Matching residence" : "Matching residences";'),
]

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already", p); continue
    assert s.count(ANCHOR) == 1, p
    s = s.replace(ANCHOR, ANCHOR + CSS, 1)
    for old, new in SWAPS:
        assert s.count(old) == 1, (p, old[:40])
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
