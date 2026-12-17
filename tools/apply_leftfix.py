"""Left boxes keep one size while hovering the tower.

centerFilters() sizes the Project Explorer + Residence Finder pair to the level card's height. The penthouse
card (levels 33 and 34) is shorter than the typical card, so crossing from level 32 to 33 shrank the left boxes.
Now only a typical level's card (levels 1 to 32) sets the reference height; until one has been shown the
typical card's design height (742 px) is used.

Usage: python3 tools/apply_leftfix.py FILE [FILE ...]   (idempotent)
"""
import sys

EDITS = [
    ('if (!gid("cBody").hidden && c.offsetHeight > 300) centerFilters.ref = c.offsetHeight;',
     'if (!gid("cBody").hidden && c.offsetHeight > 300 && shownBand && levelInfo(shownBand).n < PH_FROM) centerFilters.ref = c.offsetHeight;   // only a typical level\'s card is the reference: the shorter penthouse card (33, 34) must not shrink the left boxes', 1),
    ('centerFilters.ref || 695', 'centerFilters.ref || 742', 2),
]

for path in sys.argv[1:]:
    h = open(path, encoding="utf-8").read()
    if "levelInfo(shownBand).n < PH_FROM) centerFilters.ref" in h:
        print(path, "unchanged"); continue
    for old, new, n in EDITS:
        c = h.count(old)
        if c != n:
            sys.exit("%s: expected %d of %r, found %d" % (path, n, old[:60], c))
    for old, new, n in EDITS:
        h = h.replace(old, new)
    open(path, "w", encoding="utf-8").write(h)
    print(path, "updated")
