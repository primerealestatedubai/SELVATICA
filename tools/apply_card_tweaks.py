"""Level card: the level indicator above the right box about 40% smaller; City View sits further right of the plan;
the north arrow is centred over Sea View. (idempotent)"""
import sys
ANCH = '.c-mapwrap.noplan .c-side { opacity: 0; }\n'
CSS = ('/* apply_card_tweaks.py: a smaller level indicator (about 40% smaller, centred where it was), City View further from the plan, N centred over Sea View */\n'
 '#cLvl { font-size: calc(20.5px * var(--ps)); gap: calc(13px * var(--ps)); top: calc(max(84px, 50% - 345px * var(--ps)) - 42px * var(--ps)); }\n'
 '#cLvl .lv-arrow { width: calc(24px * var(--ps)); height: calc(24px * var(--ps)); }\n'
 '#cLvl .lv-arrow svg { width: calc(10px * var(--ps)); height: calc(10px * var(--ps)); }\n'
 '.c-side.r .in { left: calc(50% + 16px); }\n'
 '.c-side.l .n { left: 50%; transform: translateX(-50%); }\n')
for p in sys.argv[1:]:
    s = open(p).read()
    if "/* apply_card_tweaks.py:" not in s:
        assert s.count(ANCH) == 1, p; s = s.replace(ANCH, ANCH + CSS)
    open(p, "w").write(s); print(p, "ok")
