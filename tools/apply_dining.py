# Tour room buttons (jumps with wFast): (1) the landing is firm instead of a ~1.5 s creep (rate floor 1.3x, proportional gain 3), (2) the fast-forward speed depends on the distance
# (6.5x for a short hop such as living > dining, up to 9x for a long one) so the decoder keeps up and the picture is less choppy, (3) the re-seek check tolerates the frames a busy page
# or a slow decoder lets slip at high playback speed (it used to force a pause + seek when the picture was only 0.35 s off, which shows as a hitch).
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep("} else if (Math.abs(el.currentTime - s.t) > 0.35) { el.pause(); wSeek(el, s.t); return; }",
    "} else if (Math.abs(el.currentTime - s.t) > 0.35 + 0.12 * el.playbackRate) { el.pause(); wSeek(el, s.t); return; }")
rep("var cap = wBack ? 4.5 : wFast ? 9 : Math.min(W_RMAX, 2.2 + 0.6 * wTau);",
    "var cap = wBack ? 4.5 : wFast ? Math.min(9, 5.5 + 0.35 * ad) : Math.min(W_RMAX, 2.2 + 0.6 * wTau);")
rep("var rate = Math.max(0.15, Math.min(cap, 2.4 * ad));",
    "var rate = wFast && !wBack ? Math.max(1.3, Math.min(cap, 3 * ad)) : Math.max(0.15, Math.min(cap, 2.4 * ad));")
rep("if (wFast && Math.abs(wT * wTotal - wTau) < 0.15) wFast = false;", "if (wFast && Math.abs(wT * wTotal - wTau) < 0.035) wFast = false;      // (it used to switch off 0.15 s early, which made the last stretch creep at 0.2x)")
open(p, 'w').write(s); print('ok')
