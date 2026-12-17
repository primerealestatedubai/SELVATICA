"""1) View availability (the grey overlay on the building): the top storey (level 34, the rooftop, a taller band) shows no block.
2) Inventory pop-up: the residence tiles look like glass: a light tinted fill with a soft sheen and a hairline border instead of
   the solid green / yellow; the price takes the status colour. (idempotent)"""
import sys
A1 = 'var u = lv ? lv[(n >= PH_FROM ? FACING_PH : FACING)[c]] : null, show = !!u && u.status !== "sold" && isMatch(u);'
B1 = 'var u = lv ? lv[(n >= PH_FROM ? FACING_PH : FACING)[c]] : null, show = !!u && n !== PLAN_TO && u.status !== "sold" && isMatch(u);   // the top storey (the taller rooftop band) shows no block'
ANCH = '.iv-t:focus-visible { outline: 2px solid #9cc4ff; outline-offset: 1px; }\n'
CSS = ('/* glass tiles (apply_inv_glass.py): a light tinted fill, a soft sheen at the top and a hairline border; the price carries the status colour */\n'
 '.iv-t { border-radius: 8px; background: rgba(255, 255, 255, .022); border-color: rgba(255, 255, 255, .045); color: rgba(214, 226, 242, .42); }\n'
 '.iv-t.a, .iv-t.r { -webkit-backdrop-filter: blur(6px) saturate(1.3); backdrop-filter: blur(6px) saturate(1.3); }\n'
 '.iv-t.a { color: rgba(214, 250, 234, .72); background: linear-gradient(180deg, rgba(255, 255, 255, .09), rgba(255, 255, 255, 0) 55%), linear-gradient(180deg, rgba(70, 222, 164, .18), rgba(30, 160, 112, .08));\n'
 '  border-color: rgba(130, 240, 196, .24); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .10), inset 0 0 14px rgba(70, 220, 160, .05); }\n'
 '.iv-t.r { color: rgba(255, 240, 206, .72); background: linear-gradient(180deg, rgba(255, 255, 255, .09), rgba(255, 255, 255, 0) 55%), linear-gradient(180deg, rgba(255, 214, 110, .19), rgba(240, 186, 74, .09));\n'
 '  border-color: rgba(255, 220, 140, .24); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .09), inset 0 0 14px rgba(240, 190, 80, .04); }\n'
 '.iv-t.a b { color: #9cf2cd; } .iv-t.r b { color: #ffdc8e; }\n'
 '.iv-t.a:hover, .iv-t.r:hover { filter: none; }\n'
 '.iv-t.a:hover { background: linear-gradient(180deg, rgba(255, 255, 255, .10), rgba(255, 255, 255, 0) 55%), linear-gradient(180deg, rgba(62, 214, 156, .30), rgba(30, 160, 112, .15)); border-color: rgba(140, 242, 200, .55); }\n'
 '.iv-t.r:hover { background: linear-gradient(180deg, rgba(255, 255, 255, .10), rgba(255, 255, 255, 0) 55%), linear-gradient(180deg, rgba(246, 198, 84, .28), rgba(200, 150, 40, .14)); border-color: rgba(255, 222, 140, .52); }\n'
 '.iv-t.sel { outline: 1.5px solid rgba(255, 255, 255, .92); outline-offset: 1px; box-shadow: 0 0 0 4px rgba(140, 190, 255, .18), 0 0 18px rgba(140, 190, 255, .35); }\n')
for p in sys.argv[1:]:
    s = open(p).read()
    if B1 not in s:
        assert s.count(A1) == 1, (p, "overlay"); s = s.replace(A1, B1)
    if "/* glass tiles (apply_inv_glass.py)" not in s:
        assert s.count(ANCH) == 1, (p, "css"); s = s.replace(ANCH, ANCH + CSS)
    open(p, "w").write(s); print(p, "ok")
