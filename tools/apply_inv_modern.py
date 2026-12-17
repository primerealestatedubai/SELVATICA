"""Inventory pop-up, a cleaner modern grid (same colours, same sizes): sold residences are plain text with no box;
available / reserved tiles have sharp corners (3px), the same tint, a hairline border in the status colour and a
faint top sheen; flat column headers with a hairline; 'Details unconfirmed' without the dashed box.
Goes after the glass block (apply_inv_glass.py). (idempotent)"""
import sys
ANCH = '.iv-t.sel { outline: 1.5px solid rgba(255, 255, 255, .92); outline-offset: 1px; box-shadow: 0 0 0 4px rgba(140, 190, 255, .18), 0 0 18px rgba(140, 190, 255, .35); }\n'
CSS = ('/* modern grid (apply_inv_modern.py): sharp tiles with a hairline in the status colour, no boxes on sold units, flat headers */\n'
 '.iv-t { border-radius: 3px; border-color: transparent; background: rgba(255, 255, 255, .018); }\n'
 '.iv-t:hover { background: rgba(255, 255, 255, .06); border-color: transparent; }\n'
 '.iv-t.a { border-color: rgba(130, 240, 196, .26); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .08); }\n'
 '.iv-t.r { border-color: rgba(255, 220, 140, .24); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .08); }\n'
 '.iv-t.a:hover { border-color: rgba(140, 242, 200, .55); } .iv-t.r:hover { border-color: rgba(255, 222, 140, .52); }\n'
 '.iv-t b { font-weight: 600; letter-spacing: .01em; } .iv-t.a em, .iv-t.r em { opacity: .62; }\n'
 '.iv-t.u { background: none; border-color: transparent; font-style: italic; color: rgba(200, 216, 238, .34); }\n'
 '.iv-t.n { color: rgba(200, 216, 238, .12); }\n'
 '.iv-t.sel { border-radius: 3px; outline: 1.5px solid rgba(255, 255, 255, .9); outline-offset: 1px; box-shadow: 0 0 0 4px rgba(140, 190, 255, .14), 0 0 16px rgba(140, 190, 255, .28); }\n'
 '.iv-ch { border-radius: 0; background: rgba(9, 18, 34, .96); box-shadow: inset 0 -1px 0 rgba(255, 255, 255, .10); color: rgba(210, 224, 242, .7); }\n'
 '.iv-ch.hot { background: rgba(9, 18, 34, .96); color: #fff; box-shadow: inset 0 -2px 0 rgba(140, 190, 255, .7); }\n'
 '.iv-lv { border-radius: 3px; } .iv-lv.hot { box-shadow: inset 2px 0 0 rgba(140, 190, 255, .7); }\n')
for p in sys.argv[1:]:
    s = open(p).read()
    if "/* modern grid (apply_inv_modern.py)" not in s:
        assert s.count(ANCH) == 1, p; s = s.replace(ANCH, ANCH + CSS)
    open(p, "w").write(s); print(p, "ok")
