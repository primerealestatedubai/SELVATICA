"""Level 20 (Residence 1805): no more quick clips. The living room <> dining room / kitchen clicks play the walkthrough footage itself
at the normal room-click speed again (the footage is now smooth): the vlk / vkl / vld / vdl overlay videos, wQuick and wAtView
are removed (they came from apply_walk20_lk.py, apply_walk20_kl.py and apply_walk20_ld.py). Idempotent."""
import re, sys

def cut(s, start, stop):                       # remove from `start` up to (not including) `stop`
    a = s.index(start); b = s.index(stop, a)
    return s[:a] + s[b:]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if "function wQuick(" not in s:
        print("already", p); continue
    lines = s.split("\n")
    drop = [i for i, l in enumerate(lines) if re.match(r'  var (vlk|vkl|vld|vdl) = document\.createElement\("video"\);', l) or re.match(r'  (vlk|vkl|vld|vdl)\.setAttribute\("data-src", ', l)]
    assert len(drop) == 8, (p, len(drop))
    s = "\n".join(l for i, l in enumerate(lines) if i not in drop)
    for old, new in [(".concat([wsnap, vintro, voutro, vlk, vkl, vld, vdl]).forEach(", ".concat([wsnap, vintro, voutro]).forEach("),
                     ("if (lv === 20) [vintro, voutro, vlk, vkl, vld, vdl].forEach(", "if (lv === 20) [vintro, voutro].forEach("),
                     ("    if (wQuick(r)) return;\n", "")]:
        assert s.count(old) == 1, (p, old[:50]); s = s.replace(old, new)
    s = cut(s, "  function wAtView(v) {", "  function jumpRoom(r) {")
    assert "vlk" not in s and "vdl" not in s and "wQuick" not in s and "wAtView" not in s, p
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
