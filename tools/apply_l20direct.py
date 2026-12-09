# Level 20 tour: start straight in the living room (no front-door clip), and Back to overview fades straight back to the plan (no front-door stop).
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
rep("var s = wSrc(wItemAt(pos, dir), dir, pos), src = wAct, c = wsnap;", "var s = wSrc(wItemAt(pos, dir), dir, pos), src = wAct || wBase(), c = wsnap;   // (from the plan itself, nothing is playing yet: the flight's last picture is the still)")
rep("""    var ei = wLvl === 20 ? 1 : 0;                    // level 20: the first clip is the front door, the second carries on into the living room, which is where the tour stops (matching the picture in the box)
    wFast = false; wT = (wItems[ei].t0 + wItems[ei].d) / wTotal;""",
"""    wFast = false;
    if (wLvl === 20) {                               // level 20: no front-door clips, the plan fades straight into the living room (where the first clips would have ended, matching the picture in the box)
      var lp = wE("E02");
      wTeleport(lp, 1, function () { if (Math.abs(wTau - lp) > 0.12) wT = lp / wTotal; });   // (if the footage has not arrived yet, it plays there as before)
    } else wT = (wItems[0].t0 + wItems[0].d) / wTotal;""")
rep("    if (wTau > E1 + 0.3) wTeleport(E1, -1, rewind); else rewind();",
    "    if (wLvl === 20) { if (wTau > 0.3) wTeleport(0, 1, rewind); else rewind(); }       // level 20: straight from where the visitor is to the plan, the front door is not visited\n    else if (wTau > E1 + 0.3) wTeleport(E1, -1, rewind); else rewind();")
open(p, 'w').write(s); print('ok')
