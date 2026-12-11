# Smoother end of a room click in the tour: the footage no longer drops to a 1.3x plateau and then stops dead; the speed eases out continuously all the way to the room, and the hidden other-direction file is parked only after the picture has been still for a moment.
p='site2/artifact_tpl.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep('var W_FMAX = 3.5, W_GLIDE = 6;','var W_FMAX = 3.5, W_GLIDE = 6, W_FMIN = 0.7, W_EASE = 1.7, W_PARK_DELAY = 450, wIdleAt = 0;')
rep('''    var rate = wFast && !wBack ? Math.max(1.3, Math.min(cap, 3 * ad)) : Math.max(0.15, Math.min(cap, 2.4 * ad));''',
'''    var ex = Math.min(1, ad / W_EASE), rate = wFast && !wBack ? W_FMIN + (cap - W_FMIN) * ex * ex * (3 - 2 * ex) : Math.max(0.15, Math.min(cap, 2.4 * ad));   // a room click: full speed, then one smooth ease-out over the last W_EASE seconds of footage down to W_FMIN (it used to fall to 1.3x within a quarter of a second, run on at that speed, and stop dead)''')
rep('''  function wMove(dir, ad) {
''','''  function wMove(dir, ad) {
    wIdleAt = 0;
''')
rep('''    if (wTau < wTotal - 0.02) wPark(wSrc(wItemAt(wTau, 1), 1, wTau));''','''    var nowI = performance.now(); if (!wIdleAt) wIdleAt = nowI; if (nowI - wIdleAt < W_PARK_DELAY) return;   // the other-direction file is seeked only once the picture has been still for a moment (a seek of a second 1080p file at the very moment of the stop can make the visible one hitch)
    if (wTau < wTotal - 0.02) wPark(wSrc(wItemAt(wTau, 1), 1, wTau));''')
open(p,'w',encoding='utf-8').write(s); print('ok')
