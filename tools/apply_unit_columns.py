#!/usr/bin/env python3
"""The unit table of the level card: Unit | Level | Total Area | Price | Price per m2 | Status
(was Unit | Beds | Interior | Exterior | Total Area | Price | Status). No change to the data. Idempotent.
Usage: apply_unit_columns.py [html files...]"""
import sys

def sub(s, a, b, tag):
    if b in s: return s, False
    if a not in s: sys.exit("anchor missing: " + tag)
    return s.replace(a, b, 1), True

def patch(s):
    ch = []
    s, c = sub(s, '<colgroup><col style="width:11%"><col style="width:8%"><col style="width:15%"><col style="width:15%"><col style="width:16%"><col style="width:16%"><col style="width:19%"></colgroup>',
               '<colgroup><col style="width:14%"><col style="width:11%"><col style="width:16%"><col style="width:19%"><col style="width:19%"><col style="width:21%"></colgroup>', "colgroup"); c and ch.append("cols")
    s, c = sub(s, '<th>Unit</th><th>Beds</th><th>Interior</th><th>Exterior</th><th>Total Area</th><th>Price (USD)</th><th>Status</th>',
               '<th>Unit</th><th>Level</th><th>Total Area</th><th>Price</th><th>Price per m²</th><th>Status</th>', "head"); c and ch.append("head")
    s, c = sub(s, 'u.num + "</td><td>" + u.beds + "</td><td>" + u.interior + " m²</td><td>" + u.exterior + " m²</td><td>" + u.total + " m²</td><td>" + (u.price ? fmt(u.price) : "–") + \'</td><td><span class="st">',
               'u.num + "</td><td>" + u.n + "</td><td>" + u.total + " m²</td><td>" + (u.price ? "$" + fmt(u.price) : "–") + "</td><td>" + (u.price ? "$" + fmt(u.ppm) : "–") + \'</td><td><span class="st">', "row"); c and ch.append("row")
    return s, ch

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
