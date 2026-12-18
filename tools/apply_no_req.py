"""Remove the Request Information button everywhere (walkthroughs, plans, all screens) and the
inventory's penthouse 'Request Information' CTA. Idempotent."""
import sys
R = [
    ("#ui:not(.hide) ~ #req { opacity: 0 !important; pointer-events: none !important; }   /* the front screen (whole building) has no Request Information button */\n",
     "#ui:not(.hide) ~ #req { opacity: 0 !important; pointer-events: none !important; }   /* the front screen (whole building) has no Request Information button */\n#req { display: none !important; }   /* Request Information removed from every screen (apply_no_req.py) */\n"),
    ('$("ivGoT").textContent = u.n >= 33 ? "Request Information" : "Explore Residence";',
     '$("ivGoT").textContent = "Explore Residence"; $("ivGo").style.display = u.n >= 33 ? "none" : "";'),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for old, new in R:
        if new in s: continue
        assert s.count(old) == 1, (p, old[:60]); s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s); print("ok", p)
