# The front screen (the whole building) shows no Request Information button; every other screen keeps it at the top right.
# usage: apply_req_front.py file.html [...]   (idempotent)
import sys
ANCHOR = '/* ---- end left panel ---- */\n'
NEW = '#ui:not(.hide) ~ #req { opacity: 0 !important; pointer-events: none !important; }   /* the front screen (whole building) has no Request Information button */\n'
for path in sys.argv[1:]:
    s = open(path, encoding='utf-8').read()
    if NEW in s: print(path, 'already done'); continue
    assert s.count(ANCHOR) == 1, path
    s = s.replace(ANCHOR, ANCHOR + NEW)
    open(path, 'w', encoding='utf-8').write(s); print(path, 'ok')
