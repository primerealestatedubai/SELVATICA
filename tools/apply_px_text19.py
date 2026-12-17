"""Project Explorer tile labels 2 px bigger again (17 -> 19 px). Idempotent."""
import sys
OLD = "#lnav:not(.px-meas) .px-b { height: 115px; font-size: 17px; }"
NEW = "#lnav:not(.px-meas) .px-b { height: 115px; font-size: 19px; }"
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if NEW not in s:
        assert s.count(OLD) == 1, p; s = s.replace(OLD, NEW)
        open(p, "w", encoding="utf-8").write(s)
    print("ok", p)
