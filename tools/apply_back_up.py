"""Walkthrough (tour) screens: the Back to Residence button moves up to where Request Information
used to be (top right, same top as the old #req button). Idempotent."""
import sys
OLD = '#stage[data-scr="tour"] #back { left: auto; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 62px); }'
NEW = '#stage[data-scr="tour"] #back { left: auto; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); }   /* the old Request Information spot (apply_back_up.py) */'
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if NEW not in s:
        assert s.count(OLD) == 1, p; s = s.replace(OLD, NEW)
        open(p, "w", encoding="utf-8").write(s)
    print("ok", p)
