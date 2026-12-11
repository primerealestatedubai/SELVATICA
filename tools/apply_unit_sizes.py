# units.json: the total area of each unit type matches the typical floor plan (1:115, 2:81, 3:85, 4:62, 5:81, 6:112, 7:78, 8:110, 9:62 m2);
# interior + terrace add up to it. Beds, views and prices per m2 are unchanged.
import json, sys
SZ = {"1": (100, 15), "2": (71, 10), "3": (75, 10), "4": (56, 6), "5": (71, 10), "6": (97, 15), "7": (66, 12), "8": (96, 14), "9": (56, 6)}
TOT = {k: a + b for k, (a, b) in SZ.items()}
for p in sys.argv[1:]:
    d = json.load(open(p))
    for k, (a, b) in SZ.items():
        t = d["types"][k]; t.setdefault("priceArea", t["interior"] + t["exterior"]); t["interior"], t["exterior"] = a, b   # priceArea keeps the price as it was
    for lv, ov in d.get("override", {}).items():
        for k, o in ov.items():
            if "interior" in o or "exterior" in o:
                o.setdefault("priceArea", o.get("interior", 0) + o.get("exterior", 0))
                ext = o.get("exterior", d["types"][k]["exterior"]); o["exterior"] = ext; o["interior"] = TOT[k] - ext
    d["_readme"] = d["_readme"].replace("level 30 unit 8 = 110 m2, level 20 unit 5 = 80 m2", "level 30 unit 8 = 110 m2, level 20 unit 5 = 81 m2") + " Total areas (interior + exterior) follow the typical floor plan. priceArea: the area the price is worked out from (kept from the earlier placeholder sizes so the prices stay as they were)."
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False); print("ok", p, d.get("override"))
