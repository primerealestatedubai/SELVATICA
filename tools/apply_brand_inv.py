# 1. Main view logo: the Selvatica logo instead of the Prime Proptech AI one, at the same height
#    (the Prime logo is 1080 x 450 with its ink 446 px tall, so its height was 0.413 x its width; the Selvatica logo takes that height, width follows).
#    The dark copy (#brandD, for the white plan screens) is the same logo turned black.
# 2. Inventory pop-up: Model filter A 62 m2 / B 78 m2 / C 80-85 m2 / D 110-115 m2 / Penthouse; the unit details follow the same letters.
# usage: apply_brand_inv.py <page> [<page> ...]   (idempotent)
import sys
REPS = [
    ('<img id="brand" src="logo_prime_white.png" alt="Prime Proptech AI" draggable="false"><img id="brandD" src="logo_prime_black.png" alt="" aria-hidden="true" draggable="false">',
     '<img id="brand" src="logo_selvatica.png" alt="Selv&aacute;tica Residences" draggable="false"><img id="brandD" src="logo_selvatica.png" alt="" aria-hidden="true" draggable="false">'),
    ('#brand, #brandD { position: absolute; left: var(--m); top: max(24px, env(safe-area-inset-top, 0px)); width: clamp(88px, 9vw, 136px); height: auto; display: block; }',
     '#brand, #brandD { position: absolute; left: var(--m); top: max(24px, env(safe-area-inset-top, 0px)); height: calc(clamp(88px, 9vw, 136px) * .413); width: auto; display: block; }   /* the Selvatica logo, as tall as the Prime logo was (apply_brand_inv.py) */\n#brandD { filter: brightness(0); }'),
    ('@media (max-aspect-ratio: 1/1) { #brand, #brandD { width: 72px; left: max(18px, env(safe-area-inset-left, 0px)); } }',
     '@media (max-aspect-ratio: 1/1) { #brand, #brandD { height: calc(72px * .413); width: auto; left: max(18px, env(safe-area-inset-left, 0px)); } }'),
    ('<button type="button" data-v="B" aria-pressed="false">B &middot; 78&ndash;85 m&sup2;</button><button type="button" data-v="C" aria-pressed="false">C &middot; 110&ndash;115 m&sup2;</button>',
     '<button type="button" data-v="B" aria-pressed="false">B &middot; 78 m&sup2;</button><button type="button" data-v="C" aria-pressed="false">C &middot; 80&ndash;85 m&sup2;</button><button type="button" data-v="D" aria-pressed="false">D &middot; 110&ndash;115 m&sup2;</button>'),
    ('var MODEL = [0, "C", "B", "B", "A", "B", "C", "B", "C", "A"]',
     'var MODEL = [0, "D", "C", "C", "A", "C", "D", "B", "D", "A"]'),
    ('''    C: { name: "Model C", beds: "2 + opt. 3", baths: "2.5", plan: "inventory/plan_C.webp", img: "brochure/p31.webp" },''',
     '''    C: { name: "Model C", beds: "2", baths: "2", plan: "inventory/plan_B.webp", img: "brochure/p29.webp" },
    D: { name: "Model D", beds: "2 + opt. 3", baths: "2.5", plan: "inventory/plan_C.webp", img: "brochure/p31.webp" },'''),
    ('["A", "B", "C"].forEach(function (k) { new Image().src = MD[k].plan; });', '["A", "B", "D"].forEach(function (k) { new Image().src = MD[k].plan; });'),
]
for p in sys.argv[1:]:
    s = open(p).read(); n = 0
    for a, b in REPS:
        if a in s:
            assert s.count(a) == 1, (p, a[:60]); s = s.replace(a, b); n += 1
        else:
            assert b in s, (p, 'missing', a[:60])
    open(p, 'w').write(s); print(p, 'changed', n)
