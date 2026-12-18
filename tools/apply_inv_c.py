"""Inventory filter: Model C label lists its exact sizes (80 / 81 / 85 m2), not a range.
Usage: python3 -B tools/apply_inv_c.py <page.html> [more pages...]   (idempotent)"""
import sys
OLD = '>C &middot; 80&ndash;85 m&sup2;</button>'
NEW = '>C &middot; 80 / 81 / 85 m&sup2;</button>'
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if NEW in s:
        print(p, "already applied"); continue
    assert s.count(OLD) == 1, (p, s.count(OLD))
    open(p, "w", encoding="utf-8").write(s.replace(OLD, NEW))
    print(p, "updated")
