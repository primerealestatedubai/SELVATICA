"""Left panel: Project Explorer and Residence Finder together another 24 px (panel scale, about 20 px on screen) lower: 42 -> 66 px below centred on the card. Idempotent."""
import sys

OLD = "    t0 += 42 * k * ps;                               // both boxes sit 42 px (panel scale) lower than centred on the card (apply_left_lower.py, apply_left_lower2.py)\n"
NEW = "    t0 += 66 * k * ps;                               // both boxes sit 66 px (panel scale) lower than centred on the card (apply_left_lower.py, apply_left_lower2.py, apply_left_lower3.py)\n"
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if NEW in s:
        print("already", p); continue
    assert s.count(OLD) == 1, p
    open(p, "w", encoding="utf-8").write(s.replace(OLD, NEW))
    print("patched", p)
