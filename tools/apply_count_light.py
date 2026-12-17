"""Count row number (Residence Finder): lighter, Jost 300 instead of 500; loads the 300 weight. Idempotent."""
import sys

PAIRS = [
    ("family=Jost:wght@400;500", "family=Jost:wght@300;400;500"),
    ("#filters #fCount { font: 500 31px/40px var(--font-body);", "#filters #fCount { font: 300 31px/40px var(--font-body);"),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for old, new in PAIRS:
        if new in s:
            continue
        assert s.count(old) == 1, (p, old)
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("ok", p)
