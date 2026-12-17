# Social Area: the new end frame (session 2's regenerated clip B, Dec 17) sits about 0-5 px off the old one,
# so the five labels (SLAB lab / dot / ls fractions) move with it. Positions were mapped with a SIFT homography
# from the old last frame to the new one and checked spot by spot. Idempotent.
import sys
MAP = [('lab: [0.4128, 0.2822], dot: [0.4132, 0.4148]', 'lab: [0.4130, 0.2824], dot: [0.4135, 0.4152]'),
       ('lab: [0.5856, 0.2363], dot: [0.5857, 0.3468]', 'lab: [0.5845, 0.2365], dot: [0.5847, 0.3471]'),
       ('lab: [0.7625, 0.2452], dot: [0.7403, 0.3613], ls: [0.7403, 0.2452]', 'lab: [0.7601, 0.2453], dot: [0.7382, 0.3616], ls: [0.7382, 0.2453]'),
       ('lab: [0.4575, 0.7139], dot: [0.5559, 0.7136]', 'lab: [0.4577, 0.7148], dot: [0.5554, 0.7145]'),
       ('lab: [0.8941, 0.6445], dot: [0.8600, 0.7590], ls: [0.8600, 0.6445]', 'lab: [0.8913, 0.6453], dot: [0.8575, 0.7601], ls: [0.8574, 0.6453]')]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read(); t = s
    for a, b in MAP:
        if b not in t: assert t.count(a) == 1, (p, a); t = t.replace(a, b)
    if t != s: open(p, 'w', encoding='utf-8').write(t); print('patched', p)
    else: print('unchanged', p)
