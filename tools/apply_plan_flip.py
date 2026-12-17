"""Right box (level card): the floor plan is mirrored left-right back to how it was shown before 9447869
(unit 01 on the right, 08 top left), with City View on the left and Sea View on the right again.
Only the card is flipped; PLANS itself (also used by the Inventory pop-up) is unchanged."""
import re, sys
A = 'var P = PLANS[kind], defs = '
B = 'var P = flipPlan(PLANS[kind]), defs = '
FN = ('  function flipPlan(P) {                          // the card shows the plan mirrored left-right (unit 01 on the right, as before), City View left, Sea View right\n'
      '    var x0 = P.vb[0], w = P.vb[2], u = {};\n'
      '    Object.keys(P.units).forEach(function (id) { var q = P.units[id];\n'
      '      u[id] = { d: q.d.replace(/(-?[\\d.]+)[ ,](-?[\\d.]+)/g, function (m, x, y) { return Math.round((2 * x0 + w - x) * 100) / 100 + " " + y; }), c: [2 * x0 + w - q.c[0], q.c[1]] }; });\n'
      '    return { vb: P.vb, units: u };\n'
      '  }\n')
ANCH = '  var planKind = "";\n'
for p in sys.argv[1:]:
    s = open(p).read()
    if B not in s:
        assert s.count(A) == 1 and s.count(ANCH) == 1, p
        s = s.replace(A, B).replace(ANCH, ANCH + FN)
    l = re.search(r'<div class="c-side l">(<div class="n">.*?</div>)(<div class="in sea">.*?</svg></div>)</div>(\n\s*<div class="c-map empty" id="cMap"></div>\n\s*)<div class="c-side r">(<div class="in">.*?</svg></div>)</div>', s)
    if l:
        s = s[:l.start()] + '<div class="c-side l">' + l.group(1) + l.group(4) + '</div>' + l.group(3) + '<div class="c-side r">' + l.group(2) + '</div>' + s[l.end():]
    else:
        assert re.search(r'<div class="c-side r"><div class="in sea">', s), p
    open(p, 'w').write(s); print(p, 'ok')
