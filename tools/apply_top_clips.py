# Top floor (rooftop plan): no BBQ Area button or hover area (we have no picture for it);
# Solarium / Pool / Firepit play a short clip from the plan down to the area's picture.
# Idempotent. Run on site/index.html, tools/page_template.html and the artifact copy.
import re, sys

def patch(s):
    # 1) BBQ Area: drop the top-floor button and the top-floor hover area (the Social Area BBQ label stays)
    s = re.sub(r'\n      \{ t: "BBQ Area", lab: \[0\.375, 0\.861\][^\n]*', '', s)
    s = s.replace('"top":[{"id":1,"name":"BBQ Area","pts":[[455,530],[800,530],[800,712],[455,712]]},', '"top":[')
    return s

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read(); t = patch(s)
    if t != s: open(p, "w", encoding="utf-8").write(t); print("patched", p)
    else: print("unchanged", p)
