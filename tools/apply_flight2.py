# Level 30 flight v2: swaps in the new joined flight file (bridge to the 5-floor close-up + new glass pass + lift) and its speed table.
# usage: apply_flight2.py <template.html> <rates30.json>   (the timing constants WHITE_AT / PLAIN_AT come from the json too)
import re, sys, json
p, rj = sys.argv[1], sys.argv[2]
s = open(p).read(); d = json.load(open(rj))
new = 'var FLIGHT_R = { r1: [%s], r5: [%s] };' % (', '.join(repr(x) for x in d['r1']), ', '.join(repr(x) for x in d['r5']))
s, n = re.subn(r'var FLIGHT_R = \{ r1: \[[^\]]*\], r5: \[[^\]]*\] \};', lambda m: new, s); assert n == 1
s, n = re.subn(r'T2 = [0-9.]+;', 'T2 = %r;' % d['lift_t'], s, count=1); assert n == 1
s, n = re.subn(r'var WHITE_AT = [0-9.]+;', 'var WHITE_AT = %r;' % d['white_at'], s); assert n == 1
s, n = re.subn(r'var PLAIN_AT = [0-9.]+;', 'var PLAIN_AT = %r;' % d['plain_at'], s); assert n == 1
s = s.replace('return v5.duration || 11.375;', 'return v5.duration || %r;' % (d['frames'] / 24.0))
open(p, 'w').write(s); print('patched', len(d['r1']), len(d['r5']), d['lift_t'], d['white_at'], d['plain_at'])
