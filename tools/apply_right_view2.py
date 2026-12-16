# Right view: faster move (RATE_VIEW 1.15 -> 1.6, about 3.5 s -> 2.5 s), and the Left view button looks exactly like Right view when it cannot be used (not greyed out, just not clickable).
# usage: python3 tools/apply_right_view2.py <html file> ...
import sys
EDITS = [
 ('var RATE_VIEW = 1.15;                            // playback speed of the move both ways (1 = natural, 4 s; 1.15 = about 3.5 s)',
  'var RATE_VIEW = 1.6;                             // playback speed of the move both ways (1 = natural, 4 s; 1.6 = about 2.5 s)'),
 ('#ui #viewsw button:disabled { opacity: .4; cursor: default; }', '#ui #viewsw button:disabled { cursor: default; }'),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'RATE_VIEW = 1.6;' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
