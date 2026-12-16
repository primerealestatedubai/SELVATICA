# Rooftop animations a little faster: building <-> corner view 3.2x -> 3.8x (about 2.0 s -> 1.6 s), corner view <-> top view 2.4x -> 3.6x (about 2.4 s -> 1.6 s).
# usage: python3 tools/apply_rooftop_speed.py <html file> ...
import sys
EDITS = [
 ('RATE = 3.2;          // seconds per clip (clip 2 frame 0 is clip 1\'s last frame); playback speed (1 = natural, 6 s in total; 3.2 = about 1.9 s)',
  'RATE = 3.8;          // seconds per clip (clip 2 frame 0 is clip 1\'s last frame); playback speed (1 = natural, 6 s in total; 3.8 = about 1.6 s)'),
 ('var RATE3 = RATE * 0.75, PLAN_W = 1670', 'var RATE3 = 3.6, PLAN_W = 1670'),   # the corner view <-> top view clip, about 1.6 s
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'RATE = 3.8;' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
