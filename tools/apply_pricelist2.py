#!/usr/bin/env python3
"""Follow-up to apply_pricelist.py (run that one first; it also rewrites site/units.json):
- the two walkthrough units (2005, 3008) are for sale and show green with a price (in units.json 'avail')
- sold units show a starting price ("From USD ...", level rate x area) in the level card only, never in the unit table
- the card always has the same height (yield row for every unit), so the filter box beside it stops resizing on fully sold floors
Idempotent. Usage: apply_pricelist2.py [html files...]"""
import sys

def sub(s, a, b, tag):
    if b in s: return s, False
    if a not in s: sys.exit("anchor missing: " + tag)
    return s.replace(a, b, 1), True

def patch(s):
    ch = []
    s, c = sub(s, 'interior = Math.round(total * t.interior / (t.interior + t.exterior)); exterior = total - interior;',
               'interior = ov ? t.interior : Math.round(total * t.interior / (t.interior + t.exterior)); exterior = total - interior;', "split"); c and ch.append("split")
    s, c = sub(s, '} else st = "sold";', '} else { for (i = 0; i < (UD.rate || []).length; i++) if (n >= UD.rate[i][0] && n <= UD.rate[i][1]) rt = UD.rate[i][2]; st = "sold"; }', "sold rate"); c and ch.append("rate")
    s, c = sub(s, 'ppm: price ? Math.round(price / total) : null, yld', 'ppm: price ? Math.round(price / total) : null, est: Math.round(total * (rt || 4800) / 1000) * 1000, estRate: rt || 4800, yld', "est"); c and ch.append("est")
    s, c = sub(s, 'rPrice.textContent = pUsd(u); rPpm.textContent = pPpm(u); rPrice.classList.toggle("sold", !u.price);',
               'rPrice.textContent = u.price ? "USD " + fmt(u.price) : "From USD " + fmt(u.est); rPpm.textContent = "USD " + fmt(u.ppm || u.estRate) + " / m²";', "card"); c and ch.append("card")
    s, c = sub(s, '</li>" + (u.price ? "<li>" + ICON.yld + "Est. Gross Yield " + u.yld + "%</li>" : "");', '</li><li>" + ICON.yld + "Est. Gross Yield " + u.yld + "%</li>";', "yield"); c and ch.append("yield")
    s, c = sub(s, 'rPrice.textContent = u.price ? "USD " + fmt(u.price) : "From USD " + fmt(u.est);', 'rPrice.innerHTML = u.price ? "USD " + fmt(u.price) : "<small>From</small>USD " + fmt(u.est);', "from"); c and ch.append("from")
    s, c = sub(s, "#rPrice.sold { color: rgba(255, 255, 255, .72); font-size: 22px; }", "#rPrice { white-space: nowrap; } #rPrice small { margin-right: 7px; font: 400 12px/1 var(--font-body); letter-spacing: .04em; color: var(--cream-dim); }", "css"); c and ch.append("css")
    return s, ch

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
