# Social Area: the BBQ Area label flies in too (socf_bbq.mp4), like the other four. usage: apply_soc_bbq.py file.html [...]  (idempotent)
import sys
OLD = 'var SCLIP = ["socf_relax", "socf_pickle", null, "socf_play", "socf_pool"]'
NEW = 'var SCLIP = ["socf_relax", "socf_pickle", "socf_bbq", "socf_play", "socf_pool"]'
for path in sys.argv[1:]:
    s = open(path, encoding='utf-8').read()
    if NEW in s: print(path, 'already done'); continue
    assert s.count(OLD) == 1, path
    open(path, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); print(path, 'ok')
