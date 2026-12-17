"""Level indicator above the right box: 20% bigger than apply_card_tweaks.py (bottom edge kept). Idempotent."""
import sys

PAIRS = [
    ("#cLvl { font-size: calc(20.5px * var(--ps)); gap: calc(13px * var(--ps)); top: calc(max(84px, 50% - 345px * var(--ps)) - 42px * var(--ps)); }",
     "#cLvl { font-size: calc(24.6px * var(--ps)); gap: calc(15.6px * var(--ps)); top: calc(max(84px, 50% - 345px * var(--ps)) - 47px * var(--ps)); }"),
    ("#cLvl .lv-arrow { width: calc(24px * var(--ps)); height: calc(24px * var(--ps)); }",
     "#cLvl .lv-arrow { width: calc(28.8px * var(--ps)); height: calc(28.8px * var(--ps)); }"),
    ("#cLvl .lv-arrow svg { width: calc(10px * var(--ps)); height: calc(10px * var(--ps)); }",
     "#cLvl .lv-arrow svg { width: calc(12px * var(--ps)); height: calc(12px * var(--ps)); }"),
]

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for old, new in PAIRS:
        if new in s:
            continue
        assert s.count(old) == 1, (p, old[:40])
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("ok", p)
