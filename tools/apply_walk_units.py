"""The two walkthroughs now belong to other residences (the clips themselves are unchanged and keep their keys 30 / 20):
  the level 30 walkthrough (clips keyed 30) is Residence 2508 (level 25, unit 08: on the price list, Available, USD 539,000, 110 m2);
  the level 20 walkthrough (clips keyed 20) is Residence 1805 (level 18, unit 05: was Reserved, now Available at its list price USD 388,800, 81 m2).
Usage: apply_walk_units.py <page.html | units.json> ...  (idempotent)"""
import json, re, sys
PAGE = [
    ("var FLOOR_LEVEL = 30, FLOOR_UNIT = 8, FLOOR2_LEVEL = 20, FLOOR2_UNIT = 5;",
     "var FLOOR_LEVEL = 25, FLOOR_UNIT = 8, FLOOR2_LEVEL = 18, FLOOR2_UNIT = 5;"),   # 2508 (the level 30 clips), 1805 (the level 20 clips)
    ('function planUnit(lv) { var id = lv === 30 ? FLOOR_UNIT : FLOOR2_UNIT; return UD && ULV[lv] ? ULV[lv][id] : null; }',
     'function planUnit(lv) { var n = lv === 30 ? FLOOR_LEVEL : FLOOR2_LEVEL, id = lv === 30 ? FLOOR_UNIT : FLOOR2_UNIT; return UD && ULV[n] ? ULV[n][id] : null; }   // lv is the clip key (30 or 20); the residence is FLOOR_LEVEL / FLOOR2_LEVEL'),
    ('exImg.src = n === 30 ? "res30.webp" : n === 20 ? "res20.webp" : "residence.webp";',
     'exImg.src = n === FLOOR_LEVEL ? "res30.webp" : n === FLOOR2_LEVEL ? "res20.webp" : "residence.webp";'),
    ('if (typeof wLoad === "function") { if (info.n === FLOOR_LEVEL) wLoad(30);',      # the first card (level 18) is drawn before the walkthrough data exists
     'if (typeof wLoad === "function" && typeof WSTATE === "object") { if (info.n === FLOOR_LEVEL) wLoad(30);'),
]
for p in sys.argv[1:]:
    s = open(p).read()
    if p.endswith(".json"):
        d = json.loads(s); ov = d["override"]
        if "30" in ov: ov["25"] = ov.pop("30")
        if "20" in ov: ov["18"] = ov.pop("20")
        d["override"] = dict(sorted(ov.items(), key=lambda kv: -int(kv[0])))
        open(p, "w").write(json.dumps(d, indent=1, ensure_ascii=False) + ("\n" if s.endswith("\n") else "")); print(p, "ok"); continue
    for a, b in PAGE:
        if b in s: continue
        assert s.count(a) == 1, (p, a); s = s.replace(a, b)
    for name in ("INV", "LIST"):
        head = "var " + name + " = "; i = s.index(head) + len(head)
        d, end = json.JSONDecoder().raw_decode(s[i:])
        assert d["1805"][:2] == [81, 388800] and d["2508"] == [110, 539000, "a"], (p, name)
        d["1805"][2] = "a"
        s = s[:i] + json.dumps(d, separators=(",", ":")) + s[i + end:]
    open(p, "w").write(s); print(p, "ok")
