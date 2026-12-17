"""Inventory pop-up: level 35 removed (the matrix runs from level 34 down to 7; the totals are counted from the grid)."""
import sys
R = [("// every residence: levels 7 to 32 have 9 units, 33 to 35 six penthouses each (252 in all)",
      "// every residence: levels 7 to 32 have 9 units, 33 and 34 six penthouses each (246 in all; level 35 is not listed)"),
     ("for (var n = 35; n >= 7; n--) LEVELS.push(n);", "for (var n = 34; n >= 7; n--) LEVELS.push(n);"),
     ("if (n < 7 || n > 35) return;", "if (n < 7 || n > 34) return;")]
for p in sys.argv[1:]:
    s = open(p).read()
    for a, b in R:
        if b in s: continue
        assert s.count(a) == 1, (p, a); s = s.replace(a, b)
    open(p, 'w').write(s); print(p, 'ok')
