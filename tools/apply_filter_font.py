"""Left panel: every text in the Residence Finder (filter box) 1 px bigger, and taller Project Explorer tiles.

The filter box keeps its exact size and position: each line height stays at its old pixel value, so the
box is not one pixel taller and centerFilters() lays the pair out as before. The explorer tiles go from
66 to 86 px tall; the box grows upward only (apply_px_tiles.py keeps its bottom edge in place).
Idempotent: python3 -B tools/apply_filter_font.py <page.html> ...
"""
import sys

MARK = "/* ---- Residence Finder text +1 px, taller explorer tiles (apply_filter_font.py) ---- */"
CSS = MARK + """
#filters h3.px-h { font-size: 13px; line-height: 12px; }
#filters .f-g h4 { font-size: 16px; line-height: 18px; }
#filters .f-chip { font-size: 15.5px; line-height: 14.5px; }
#filters .f-sel select { font-size: 16px; line-height: 18px; }
#filters #fCount { font-size: 41px; line-height: 40px; }
#filters .f-count .fc span { font-size: 15px; line-height: 17.5px; }
#filters #resetBtn { font-size: 15.5px; line-height: 14.5px; }
#filters #matchBtn { font-size: 14.5px; line-height: 13.5px; }
#lnav:not(.px-meas) .px-b { height: 86px; }
"""
ANCHOR = "#lnLobby .px-im { background-image: url(px_lobby.webp); }\n"

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already", p); continue
    assert s.count(ANCHOR) == 1, p
    open(p, "w", encoding="utf-8").write(s.replace(ANCHOR, ANCHOR + CSS, 1))
    print("patched", p)
