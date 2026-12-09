import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('var W_RMAX = 4; ','var W_FMAX = 3.5, W_GLIDE = 6;                 // a click on a room: the footage never plays faster than this (the decoder skips and stutters above it), and a longer way is covered by a fade to a place W_GLIDE seconds before the room\n  var wRampT = 0, W_RMAX = 4; ')
rep('''    var cap = wBack ? 4.5 : wFast ? Math.min(9, 5.5 + 0.35 * ad) : Math.min(W_RMAX, 2.2 + 0.6 * wTau);''','''    var cap = wBack ? 4.5 : wFast ? Math.min(W_FMAX, 5.5 + 0.35 * ad) : Math.min(W_RMAX, 2.2 + 0.6 * wTau);''')
rep('''    if (Math.abs(el.playbackRate - rate) > 0.03) el.playbackRate = rate;''','''    if (el.paused) wRampT = performance.now();         // a click on a room starts gently and speeds up (a video asked to start at full speed from a stop stalls, then jumps)
    if (wFast && !wBack) rate = Math.min(rate, 1.3 + 6 * (performance.now() - wRampT) / 1000);
    if (Math.abs(el.playbackRate - rate) > 0.03) el.playbackRate = rate;''')
rep('''    if (rt.tp === null) { go(); return; }''','''    if (rt.tp === null) { var d = rt.to - wTau; if (Math.abs(d) > W_GLIDE + 2.1) wTeleport(rt.to - (d > 0 ? 1 : -1) * W_GLIDE, d > 0 ? 1 : -1, go); else go(); return; }''')
open(p,'w').write(s)
