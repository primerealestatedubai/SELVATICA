"""Project Explorer (left panel, top box): image tiles instead of the plain buttons.

Each of the six buttons becomes a short picture tile, label bottom left and an arrow bottom right
(Trailer keeps a play icon in the middle). The Residence Finder (filter box) under it does not move:
centerFilters() still lays the pair out with the old button box height (class px-meas while it
measures), then lets the taller explorer grow upward from the same bottom edge.
Idempotent: python3 -B tools/apply_px_tiles.py <page.html> ...
"""
import re
import sys

MARK = "/* ---- Project Explorer image tiles (apply_px_tiles.py) ---- */"

CSS = MARK + """
.px-im, .px-ar { display: none; }
#lnav:not(.px-meas) .px-grid { gap: 8px; }
#lnav:not(.px-meas) .px-b { position: relative; overflow: hidden; isolation: isolate; height: 66px; padding: 0 9px 9px 11px; align-items: flex-end; justify-content: space-between; gap: 4px; border-radius: 9px;
  font: 500 14px/1 var(--font-body); color: #fff; text-shadow: 0 1px 4px rgba(0, 0, 0, .55); background: #2c3d57; border: 1px solid rgba(255, 255, 255, .34); box-shadow: 0 4px 14px rgba(8, 22, 48, .22); transition: border-color .2s ease, box-shadow .2s ease; }
#lnav:not(.px-meas) .px-im { display: block; position: absolute; inset: 0; z-index: -1; background-position: center; background-size: cover; background-repeat: no-repeat; transition: transform .6s cubic-bezier(.2, .8, .2, 1); }
#lnav:not(.px-meas) .px-im::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8, 18, 34, 0) 30%, rgba(8, 18, 34, .26) 58%, rgba(8, 18, 34, .7)); }
#lnav:not(.px-meas) .px-b > svg:not(.px-ar) { display: none; }
#lnav:not(.px-meas) #lnTrailer > svg:not(.px-ar) { display: block; position: absolute; left: 50%; top: 40%; width: 26px; height: 26px; transform: translate(-50%, -50%); stroke-width: 1.2; filter: drop-shadow(0 1px 3px rgba(0, 0, 0, .4)); }
#lnav:not(.px-meas) .px-b span { overflow: hidden; text-overflow: ellipsis; }
#lnav:not(.px-meas) .px-ar { display: block; flex: none; width: 15px; height: 15px; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; transition: transform .25s ease; }
#lnav:not(.px-meas) .px-b:hover { background: #2c3d57; border-color: rgba(255, 255, 255, .7); box-shadow: 0 6px 18px rgba(8, 22, 48, .32); }
#lnav:not(.px-meas) .px-b:hover .px-im { transform: scale(1.07); }
#lnav:not(.px-meas) .px-b:hover .px-ar { transform: translateX(2px); }
#lnAvail .px-im { background-image: url(px_inventory.webp); }
#lnBro .px-im { background-image: url(px_brochure.webp); }
#lnTrailer .px-im { background-image: url(px_trailer.webp); }
#lnRoof .px-im { background-image: url(px_rooftop.webp); }
#lnSocial .px-im { background-image: url(px_amenities.webp); }
#lnLobby .px-im { background-image: url(px_lobby.webp); }
"""

ANCHOR_CSS = "/* ---- end left panel ---- */\n"
IM = '<i class="px-im" aria-hidden="true"></i>'
AR = '<svg class="px-ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13.5 6.5 19 12l-5.5 5.5"/></svg>'

OLD_JS = ('    var t0 = c.offsetTop + ((centerFilters.ref || 742) - ((f.offsetHeight + n.offsetHeight) * k + G)) * ps / 2;'
          '   // the pair is 16 % shorter than the level card (the card is the main box) and centred on it, same gap above and below\n'
          '    n.style.top = t0.toFixed(1) + "px"; f.style.top = (t0 + (n.offsetHeight * k + G) * ps).toFixed(1) + "px";   // the explorer on top, the finder under it\n')
NEW_JS = ('    var t0 = c.offsetTop + ((centerFilters.ref || 742) - ((f.offsetHeight + n.offsetHeight) * k + G)) * ps / 2;'
          '   // the pair is 16 % shorter than the level card (the card is the main box) and centred on it, same gap above and below\n'
          '    var oh = n.offsetHeight; n.classList.remove("px-meas"); var nh = n.offsetHeight;   // image tiles (apply_px_tiles.py): the layout above used the old button box (px-meas); the taller explorer grows upward, the finder stays put\n'
          '    n.style.top = (t0 - (nh - oh) * k * ps).toFixed(1) + "px"; f.style.top = (t0 + (oh * k + G) * ps).toFixed(1) + "px";   // the explorer on top, the finder under it\n')
OLD_JS2 = '    f.style.removeProperty("--gv"); n.style.removeProperty("--gv");\n    var CUT = 72,'
NEW_JS2 = '    f.style.removeProperty("--gv"); n.style.removeProperty("--gv"); n.classList.add("px-meas");\n    var CUT = 72,'


def patch(s):
    if MARK in s:
        return s, False
    assert s.count(ANCHOR_CSS) == 1
    s = s.replace(ANCHOR_CSS, ANCHOR_CSS + CSS, 1)
    i = s.index('<nav id="lnav"'); j = s.index("</nav>", i)
    nav = s[i:j]
    n0 = nav.count('class="px-b"')
    assert n0 == 6, n0
    nav = re.sub(r'(<button type="button" class="px-b" id="ln\w+"[^>]*>)', r'\1' + IM, nav)
    nav = nav.replace("</span></button>", "</span>" + AR + "</button>")
    assert nav.count(IM) == 6 and nav.count(AR) == 6
    s = s[:i] + nav + s[j:]
    for old, new in ((OLD_JS, NEW_JS), (OLD_JS2, NEW_JS2)):
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    return s, True


for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    s, ch = patch(s)
    if ch:
        open(p, "w", encoding="utf-8").write(s)
    print("patched" if ch else "already", p)
