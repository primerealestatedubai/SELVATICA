"""Social Area: Relaxation Area, BBQ Area and Pickleball Court moved to the spots the user marked (Dec 17).

The dots sit where the user's red arrows point (measured on the marked picture and mapped to the clip's last
frame with a SIFT homography). Each pill is centred straight above its dot (same x, 0.12 of the picture's
height higher), so the line drops vertically from the middle of the pill. Children's Pool keeps its dot and height;
its pill moves left to sit centred over the dot. Playground is unchanged.

Usage: python3 tools/apply_social_labels3.py FILE [FILE ...]   (idempotent)
"""
import re
import sys

NEW = {
    "Relaxation Area": "lab: [0.2141, 0.5572], dot: [0.2141, 0.6772]",
    "Pickleball Court": "lab: [0.6633, 0.3030], dot: [0.6633, 0.4230]",
    "BBQ Area": "lab: [0.4388, 0.3444], dot: [0.4388, 0.4644]",
    "Children’s Pool": "lab: [0.8575, 0.6453], dot: [0.8575, 0.7601]",   # same spot, pill now centred over its dot
}

for path in sys.argv[1:]:
    h = open(path, encoding="utf-8").read(); t = h
    for name, pos in NEW.items():
        pat = re.compile(r'(\{ t: "' + re.escape(name) + r'", )lab: \[[0-9., ]+\], dot: \[[0-9., ]+\](?:, ls: \[[0-9., ]+\])?')
        if len(pat.findall(t)) != 1:
            sys.exit("%s: %s entry not found once" % (path, name))
        t = pat.sub(lambda m: m.group(1) + pos, t)
    if t != h:
        open(path, "w", encoding="utf-8").write(t); print(path, "updated")
    else:
        print(path, "unchanged")
