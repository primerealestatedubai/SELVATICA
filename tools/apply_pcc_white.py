"""Purchase Command Center: white page background (was cream #f4ecd9). Idempotent."""
import sys

OLD = "#pcc { --cs: 1; position: fixed; inset: 0; z-index: 15; overflow: hidden; background: #f4ecd9;"
NEW = "#pcc { --cs: 1; position: fixed; inset: 0; z-index: 15; overflow: hidden; background: #ffffff;"

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if NEW in s:
        print("already", p); continue
    assert s.count(OLD) == 1, p
    open(p, "w", encoding="utf-8").write(s.replace(OLD, NEW))
    print("patched", p)
