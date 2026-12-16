# Top view buttons, round 2: every leader line is perfectly vertical (the pill sits straight above or below its dot), and the
# "Back to corner view" button takes the place and size of the other Back buttons (bottom left, blue pill).
# usage: python3 tools/apply_plan_labels2.py <html file> ...   (after tools/apply_plan_labels.py)
import sys
EDITS = [
 ('lab: [0.253, 0.236], dot: [0.253, 0.298]', 'lab: [0.253, 0.236], dot: [0.253, 0.298]'),
 ('lab: [0.325, 0.861], dot: [0.345, 0.694]', 'lab: [0.345, 0.861], dot: [0.345, 0.694]'),
 ('lab: [0.494, 0.861], dot: [0.509, 0.694]', 'lab: [0.509, 0.861], dot: [0.509, 0.694]'),
 ('lab: [0.631, 0.861], dot: [0.667, 0.694]', 'lab: [0.653, 0.353], dot: [0.653, 0.694]'),      # Yoga Rooms: the pill moves above the building so it never meets Beauty Room
 ('lab: [0.775, 0.861], dot: [0.724, 0.694]', 'lab: [0.724, 0.861], dot: [0.724, 0.694]'),
 ('lab: [0.789, 0.353], dot: [0.781, 0.556]', 'lab: [0.797, 0.353], dot: [0.797, 0.556]'),
 ('lab: [0.369, 0.861], dot: [0.375, 0.656]', 'lab: [0.375, 0.861], dot: [0.375, 0.656]'),
 ('lab: [0.531, 0.861], dot: [0.548, 0.692]', 'lab: [0.548, 0.861], dot: [0.548, 0.692]'),
 ('lab: [0.6625, 0.344], dot: [0.6625, 0.564]', 'lab: [0.6625, 0.344], dot: [0.6625, 0.564]'),
 # "Back to corner view": same place, size and look as the Back button on the rooftop screen (bottom left, blue)
 ('  position: absolute; left: 50%; bottom: max(30px, env(safe-area-inset-bottom, 0px)); z-index: 4; transform: translate(-50%, 12px); opacity: 0; pointer-events: none;\n  font: 500 12px/1 var(--font-body); letter-spacing: .22em; text-transform: uppercase; color: var(--cream); white-space: nowrap; cursor: pointer;\n  padding: 16px 30px; border-radius: 999px;\n',
  '  position: absolute; left: var(--m); bottom: max(30px, env(safe-area-inset-bottom, 0px)); z-index: 5; transform: translate(0, 12px); opacity: 0; pointer-events: none;\n  font: 500 calc(17px * var(--ps)) / 1 var(--font-body); letter-spacing: .01em; text-transform: none; color: #fff; white-space: nowrap; cursor: pointer;\n  padding: calc(13px * var(--ps)) calc(26px * var(--ps)); border-radius: 999px;\n'),
 ('#cta.on { opacity: 1; transform: translate(-50%, 0); pointer-events: auto; }', '#cta.on { opacity: 1; transform: none; pointer-events: auto; }'),
 ('  #cta { padding: 14px 22px; font-size: 11px; letter-spacing: .18em; }\n', ''),
]
def patch(s):
    return s.replace('showCta("Back to corner view")', 'showCta("← Back to Corner View")')
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'lab: [0.653, 0.353]' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    s = patch(s)
    assert 'Back to corner view")' not in s
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
