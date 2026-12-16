#!/usr/bin/env python3
"""Price list (Salesforce export, 1 Dec 2026): the 37 available units of levels 7-25 get their real
total area and list price; every other unit of levels 1-32 is sold, except a few reserved ones.
Sold units show no price. Levels 33 and 34 of the list are ignored for now. Idempotent.
Usage: apply_pricelist.py [html files...]   (units.json is rewritten from the table below)"""
import json, sys, random, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# level: {unit: total m2}   (from the price list)
AV = {7: {3: 80, 5: 80, 6: 110, 7: 78}, 8: {2: 80, 3: 80, 5: 80, 6: 110, 7: 78, 8: 110},
      9: {3: 85, 5: 81, 6: 112, 7: 78, 8: 110}, 10: {6: 110}, 11: {6: 110, 8: 110}, 12: {6: 112, 8: 110},
      13: {3: 85, 6: 112}, 14: {6: 110}, 16: {3: 85, 6: 112}, 17: {6: 110}, 19: {6: 110, 8: 110},
      21: {6: 110}, 22: {6: 110, 8: 110}, 24: {8: 110}, 25: {6: 110, 8: 110},
      20: {5: 81}, 30: {8: 110}}   # 20 / 5 and 30 / 8: the two walkthrough units, for sale although they are not on the list
def rate(n):          # USD per m2 on the list
    return 4700 if n <= 14 else 4800 if n <= 19 else 4900 if n <= 25 else 5000

def build_units():
    p = os.path.join(ROOT, "site", "units.json"); d = json.load(open(p))
    d["avail"] = {str(n): {str(u): [m, rate(n)] for u, m in us.items()} for n, us in AV.items()}
    d["rate"] = [[1, 14, 4700], [15, 19, 4800], [20, 25, 4900], [26, 32, 5000]]   # USD/m2, used only for the estimated price of reserved units
    if "reserved_old" not in d: d["reserved_old"] = d["reserved"]
    rnd = random.Random(2005); res = {}
    cand = [(n, u) for n in range(2, 33) for u in (2, 3, 4, 5, 6, 7, 8) if not (n in AV and u in AV[n]) and not (n == 30 and u == 8) and not (n == 20 and u == 5)]
    for n, u in rnd.sample(cand, 18): res.setdefault(str(n), []).append(u)
    d["reserved"] = {k: sorted(v) for k, v in sorted(res.items(), key=lambda kv: int(kv[0]))}
    d["sold"] = {}           # not used any more: a unit that is neither on the price list nor reserved is sold
    d["_readme"] = ("Unit data from the price list (1 Dec 2026). 'avail': level -> unit -> [total area m2, USD per m2]: these are the only units for sale; "
                    "price = area x rate. Every other unit of levels 1 to 32 is sold (no price shown) unless it is in 'reserved' (level -> unit numbers, placeholder picks, shown with an estimated price from 'rate'). "
                    "'types': beds, baths, view and the interior/exterior split (applied proportionally to the listed total area) of the 9 units of the floor plan; bay = which third of the facade the unit shows in on the availability overlay. "
                    "override: the two walkthrough units (level 30 unit 8, level 20 unit 5) are sold but still open their walkthrough. Levels 33 and 34 of the price list are ignored for now.")
    json.dump(d, open(p, "w"), indent=1); return d

def sub(s, a, b, tag):
    if b in s: return s, False
    if a not in s: sys.exit("anchor missing: " + tag)
    return s.replace(a, b, 1), True

def patch(s):
    ch = []
    # 1. unit data
    a = s[s.index("  function unitInfo(n, id) {"):s.index("  var FG = {")]
    b = '''  function unitInfo(n, id) {
    var t = UD.types[id], ov = UD.override && UD.override[n] && UD.override[n][id]; if (ov) t = Object.assign({}, t, ov);
    var av = UD.avail && UD.avail[n] && UD.avail[n][id], total = t.interior + t.exterior, interior = t.interior, exterior = t.exterior, price = null, st, rt = 0, i;
    if (av) {                                                   // on the price list: its real total area (interior / exterior split in the ratio of the unit type) and its list price
      total = av[0]; interior = ov ? t.interior : Math.round(total * t.interior / (t.interior + t.exterior)); exterior = total - interior; price = total * av[1]; st = "available";
    } else if ((UD.reserved[n] || []).indexOf(id) >= 0) {       // reserved: an estimated price from the level's rate
      for (i = 0; i < (UD.rate || []).length; i++) if (n >= UD.rate[i][0] && n <= UD.rate[i][1]) rt = UD.rate[i][2];
      price = Math.round(total * (rt || 4800) / 1000) * 1000; st = "reserved";
    } else { for (i = 0; i < (UD.rate || []).length; i++) if (n >= UD.rate[i][0] && n <= UD.rate[i][1]) rt = UD.rate[i][2]; st = "sold"; }                                         // everything that is not on the price list: sold, and no price is shown for it
    return { n: n, id: id, num: n * 100 + id, beds: t.beds, interior: interior, exterior: exterior, total: total, price: price, baths: t.baths || t.beds, ppm: price ? Math.round(price / total) : null, est: Math.round(total * (rt || 4800) / 1000) * 1000, estRate: rt || 4800, yld: (6.2 + ((n + id) % 9) * 0.1).toFixed(1), view: t.view, bay: t.bay, status: st };
  }
  function pUsd(u) { return u.price ? "USD " + fmt(u.price) : "Sold"; }           // the price of a unit: nothing for sold units
  function pPpm(u) { return u.ppm ? "USD " + fmt(u.ppm) + " / m²" : ""; }
'''
    if "function pUsd(" not in s: s = s.replace(a, b, 1); ch.append("unitInfo")
    # 2. level card
    s, c = sub(s, 'rPrice.textContent = "USD " + fmt(u.price); rPpm.textContent = "USD " + fmt(u.ppm) + " / m²";',
               'rPrice.textContent = u.price ? "USD " + fmt(u.price) : "From USD " + fmt(u.est); rPpm.textContent = "USD " + fmt(u.ppm || u.estRate) + " / m²";', "card price"); c and ch.append("card")
    s, c = sub(s, '</td><td>" + fmt(u.price) + \'</td><td><span class="st">',
               '</td><td>" + (u.price ? fmt(u.price) : "–") + \'</td><td><span class="st">', "table price"); c and ch.append("table")
    s, c = sub(s, '<li>" + ICON.yld + "Est. Gross Yield " + u.yld + "%</li>";', '<li>" + ICON.yld + "Est. Gross Yield " + u.yld + "%</li>";', "yield"); c and ch.append("yield")
    # 3. plan box
    s, c = sub(s, 'gid("pbPrice").textContent = "USD " + fmt(u.price); gid("pbPpm").textContent = "USD " + fmt(u.ppm) + " / m²";',
               'gid("pbPrice").textContent = pUsd(u); gid("pbPpm").textContent = pPpm(u);', "pb price"); c and ch.append("planbox")
    s, c = sub(s, 'var rent = Math.round(u.price * (+u.yld) / 100 / 12 / 10) * 10;', 'var rent = u.price ? Math.round(u.price * (+u.yld) / 100 / 12 / 10) * 10 : 0;', "rent"); c and ch.append("rent")
    s, c = sub(s, '["tag", "Price per m²", "USD " + fmt(u.ppm)], ["bars", "Estimated Rental Yield", u.yld + "% gross"], ["coins", "Estimated Monthly Rent", "USD " + fmt(rent)]];',
               '].concat(u.price ? [["tag", "Price per m²", "USD " + fmt(u.ppm)], ["bars", "Estimated Rental Yield", u.yld + "% gross"], ["coins", "Estimated Monthly Rent", "USD " + fmt(rent)]] : []);', "pb rows"); c and ch.append("rows")
    # 4. command centre: the headline price of a sold unit is not shown; its calculators work on an indicative price
    s, c = sub(s, 'var sea = u.view === "sea", P = u.price;\n    gid("pcName")', 'if (!u.price) u = PC_U = Object.assign({}, u, { price: Math.round(u.total * 4900 / 1000) * 1000, sold: true });   /* sold walkthrough unit: indicative figures for the calculators only */\n    var sea = u.view === "sea", P = u.price;\n    gid("pcName")', "pc"); c and ch.append("pc")
    s, c = sub(s, 'gid("pcPrice").textContent = usd(P); gid("pcPpm").textContent = usd(u.ppm) + " / m²";',
               'gid("pcPrice").textContent = u.sold ? "Sold" : usd(P); gid("pcPpm").textContent = u.sold ? "" : usd(Math.round(P / u.total)) + " / m²";', "pc head"); c and ch.append("pchead")
    # 5. View Options: counts only the units for sale; the chips grey out when no unit for sale would be left; the building overlay shows units for sale (green) and reserved (yellow), not the sold ones
    s, c = sub(s, 'for (i = 0; i < ALLU.length; i++) if (isMatch(ALLU[i])) cnt++;', 'for (i = 0; i < ALLU.length; i++) if (ALLU[i].status === "available" && isMatch(ALLU[i])) cnt++;', "count"); c and ch.append("count")
    s, c = sub(s, 'if (isMatch(ALLU[i], g) && chipOk(g, v, ALLU[i])) ok = true;', 'if (ALLU[i].status === "available" && isMatch(ALLU[i], g) && chipOk(g, v, ALLU[i])) ok = true;', "chips"); c and ch.append("chips")
    s, c = sub(s, 'show = !!u && isMatch(u);', 'show = !!u && u.status !== "sold" && isMatch(u);', "overlay"); c and ch.append("overlay")
    s, c = sub(s, "#rPrice { margin: 7px 0 0;", "#rPrice.sold { color: rgba(255, 255, 255, .72); font-size: 22px; }\n#rPrice { margin: 7px 0 0;", "css"); c and ch.append("css")
    return s, ch

if __name__ == "__main__":
    build_units()
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
