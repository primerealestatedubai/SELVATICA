"""The two residences with a walkthrough, 2005 and 3008, are Available on the level card's floor plan and in the Inventory pop-up.
They are not on the price list, so their price is the page's own per-m2 rate: 81 m2 x 4,900 and 110 m2 x 5,000."""
import json, sys
ADD = {"2005": [81, 396900, "a"], "3008": [110, 550000, "a"]}
for p in sys.argv[1:]:
    s = open(p).read()
    for name in ("INV", "LIST"):
        head = "var " + name + " = "; i = s.index(head) + len(head)
        d, end = json.JSONDecoder().raw_decode(s[i:]); old = s[i:i + end]
        assert json.dumps(d, separators=(",", ":")) == old, (p, name)
        d.update(ADD); new = json.dumps(dict(sorted(d.items())), separators=(",", ":"))
        s = s[:i] + new + s[i + end:]
    open(p, "w").write(s); print(p, "ok")
