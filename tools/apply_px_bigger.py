"""Project Explorer tiles: label text 3 px bigger (14 -> 17 px, arrow 15 -> 17 px) and pictures 15% taller
(100 -> 115 px). The box still grows upward only; the Residence Finder does not move. Idempotent."""
import sys

MARK = "/* ---- explorer tiles: bigger labels, 15% taller (apply_px_bigger.py) ---- */"
CSS = MARK + """
#lnav:not(.px-meas) .px-b { height: 115px; font-size: 17px; }
#lnav:not(.px-meas) .px-ar { width: 17px; height: 17px; }
#lnav:not(.px-meas) #lnBro .px-im { background-position: 0% center; }
"""
ANCHOR = "#lnav:not(.px-meas) .px-b { height: 100px; }\n"
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already", p); continue
    i = s.index(ANCHOR) + len(ANCHOR)
    j = s.index("\n", s.index("#filters .f-count .fc span { white-space: nowrap;", i)) + 1   # after the count-row block
    s = s[:j] + CSS + s[j:]
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
