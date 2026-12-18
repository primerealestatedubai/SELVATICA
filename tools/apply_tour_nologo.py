"""No logo inside the virtual tour (any unit): while the tour bar is up (#tbar.on) the Selvatica logo fades out; it is back on the plan.
Usage: python3 -B tools/apply_tour_nologo.py <page.html> [more pages...]   (idempotent)"""
import sys
R = [
 ('#ui.white #brandD { opacity: 1; }\n',
  '#ui.white #brandD { opacity: 1; }\n#ui.tour #brand, #ui.tour #brandD { opacity: 0 !important; pointer-events: none; }   /* no logo inside the virtual tour (apply_tour_nologo.py) */\n'),
 ('tourBuild(lv); tbar.classList.remove("on"); tbHint.classList.remove("on");',
  'tourBuild(lv); tbar.classList.remove("on"); gid("ui").classList.remove("tour"); tbHint.classList.remove("on");'),
 ('pscr.classList.remove("on"); tbar.classList.add("on"); tbHint.classList.add("on");',
  'pscr.classList.remove("on"); tbar.classList.add("on"); gid("ui").classList.add("tour"); tbHint.classList.add("on");'),
 ('    tour = false; tbar.classList.remove("on"); tbHint.classList.remove("on");',
  '    tour = false; tbar.classList.remove("on"); gid("ui").classList.remove("tour"); tbHint.classList.remove("on");'),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if '#ui.tour #brand' in s:
        print(p, "already applied"); continue
    for a, b in R:
        assert s.count(a) == 1, (p, a[:70], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "updated")
