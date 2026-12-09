# Level swap: the new sequence (flight stage20b_k15, plan20n.webp, walk20b_*, clips E01..E22) goes to LEVEL 30; LEVEL 20 gets back everything it had before (stage20_k15, plan20.webp, walk20_*, tb20_*).
# usage: apply_swap.py <template in (current artifact_tpl.html)> <template out>      also writes walk/manifest.json (level 30 = new) and keeps walk/manifest20.json (level 20 = old)
import json, re, sys, shutil
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
s = open(sys.argv[1]).read()
old = open(W + '/site2/artifact_tpl_v100_pre_l20new.html').read()
def sub1(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
def suball(a, b, n):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- video elements: v7 = old level 20 flight, v9 = new level 30 flight
sub1('<video id="v7" class="vid" src="stage20b_k15.mp4" muted playsinline preload="auto" aria-hidden="true"></video>',
     '<video id="v7" class="vid" src="stage20_k15.mp4" muted playsinline preload="auto" aria-hidden="true"></video>\n  <video id="v9" class="vid" src="stage20b_k15.mp4" muted playsinline preload="auto" aria-hidden="true"></video>')
sub1('v7 = document.getElementById("v7"), v3', 'v7 = document.getElementById("v7"), v9 = document.getElementById("v9"), v3')
sub1('(lv === 20 ? v7 : v5)', '(lv === 20 ? v7 : v9)')
suball('[v1, v2, v3, v5, v6, v7, v8', '[v1, v2, v3, v5, v6, v7, v9, v8', 3)
sub1('+v7.style.opacity > 0 ? v7 : mode === "floor"', '+v7.style.opacity > 0 ? v7 : +v9.style.opacity > 0 ? v9 : mode === "floor"')
sub1('(srcEl === v7 && v7.currentTime * F20K > F20_PLAIN)', '(srcEl === v7 && v7.currentTime * FC[20].K > FC[20].PLAIN) || (srcEl === v9 && v9.currentTime * FC[30].K > FC[30].PLAIN)')
sub1('function wBase() { return wLvl === 20 ? v7 : v5; }', 'function wBase() { return wLvl === 20 ? v7 : v9; }')
# ---- the joined-flight code, one config per level
a = s.index('  // ---- Level 20, unit 5: ONE joined clip'); b = s.index('  // ---- The apartment walkthrough.')
blk = s[a:b]
newR = re.search(r'var F20_R = \[([^\]]*)\];', blk).group(1)
oldR = re.search(r'var F20_R = \[([^\]]*)\];', old).group(1)
assert len(newR.split(',')) == 273 and len(oldR.split(',')) == 273
nb = blk
nb = nb.replace('// ---- Level 20, unit 5: ONE joined clip (stage20, 17 s, 720p)', '// ---- Level 20 (unit 5, stage20_k15) and level 30 (unit 8, stage20b_k15, the new floor plan): each ONE joined clip')
nb = nb.replace('  var F20_R = [' + newR + '];\n', '')
i = nb.index('  var F20K'); j = nb.index('  function fx20')
cfg = ('  var F20_T2 = 288 / 24;                            // where the lift starts in both clips (seconds of the original 17 s)\n'
       '  var FC = {                                        // per level: v = the clip, R = its speed per frame, K = the clip has two of every three frames kept (video time x K = seconds of the original), WHITE = the background has gone white, PLAIN = the picture\'s edges are plain, MASK = side fade until\n'
       '    20: { v: v7, R: [' + oldR + '], K: 1.5, WHITE: F20_T2 + 1.4, PLAIN: F20_T2 + 2.2, MASK: 3.0, DUR: 11.34 },\n'
       '    30: { v: v9, R: [' + newR + '], K: 1.5, WHITE: F20_T2 + 3.25, PLAIN: F20_T2 + 3.5, MASK: 3.0, DUR: 11.375 }\n'
       '  };\n'
       '  [20, 30].forEach(function (lv) { var f = FC[lv]; f.W = wallOf(f.R); f.T = f.W[f.W.length - 1]; f.s = new Scrubber(f.v); });\n')
nb = nb[:i] + cfg + nb[j:]
def r(x, y):
    global nb
    assert nb.count(x) == 1, (nb.count(x), x[:80]); nb = nb.replace(x, y)
r('function fx20(t) {', 'function fx20(t) {\n    var fc = FC[flightLvl], v = fc.v;')
r('t *= F20K; var p', 't *= fc.K; var p')
r('var m = t < F20_MASK ? lastFade : "none"; v7.style.webkitMaskImage = m; v7.style.maskImage = m;', 'var m = t < fc.MASK ? lastFade : "none"; v.style.webkitMaskImage = m; v.style.maskImage = m;')
r('setWhite(t > F20_WHITE);', 'setWhite(t > fc.WHITE);')
r('function goFloor20() {', 'function goFloor20(lv) {')
r('flightLvl = 20; stage.style.setProperty("--wbg", "#fefefe"); wUse(20); wLoad(20); mode = "play"; atTop = false; var my = ++token;',
  'flightLvl = lv; var fc = FC[lv], v = fc.v; stage.style.setProperty("--wbg", "#fefefe"); wUse(lv); wLoad(lv); mode = "play"; atTop = false; var my = ++token;')
r('v7.pause(); v7.playbackRate = F20_R[0];\n    seekTo(v7, 0).then(function () {', 'v.pause(); v.playbackRate = fc.R[0];\n    seekTo(v, 0).then(function () {')
r('fx20(0); v7.style.opacity = 1; var pr = v7.play();', 'fx20(0); v.style.opacity = 1; var pr = v.play();')
r('var t = v7.currentTime; v7.playbackRate = rateAt(F20_R, t); fx20(t);', 'var t = v.currentTime; v.playbackRate = rateAt(fc.R, t); fx20(t);')
r('if (t < (v7.duration || 11.34) - 0.04 && !v7.ended) { requestAnimationFrame(loop); return; }\n        v7.pause(); mode = "floor"; backBtn.classList.add("on"); wStart(); enterPlan(20);',
  'if (t < (v.duration || fc.DUR) - 0.04 && !v.ended) { requestAnimationFrame(loop); return; }\n        v.pause(); mode = "floor"; backBtn.classList.add("on"); wStart(); enterPlan(lv);')
r('    wLive = false; wCue(false);\n    mode = "play"; var my = ++token, uiBack = false; scrubbing = true; backBtn.classList.remove("on");\n    v7.pause(); var d = v7.duration || 11.34, t0 = performance.now(); s7.want = d - 0.03;',
  '    wLive = false; wCue(false);\n    mode = "play"; var my = ++token, uiBack = false; scrubbing = true; backBtn.classList.remove("on");\n    var fc = FC[flightLvl], v = fc.v, s7 = fc.s; v.pause(); var d = v.duration || fc.DUR, t0 = performance.now(); s7.want = d - 0.03;')
r('var u = Math.max(0, F20_T - (now - t0) / 1000), t = Math.min(posAt(F20_W, u), d - 0.03);\n      v7.style.opacity = 1; s7.seek(t); fx20(t);\n      if (t * F20K < 2.5',
  'var u = Math.max(0, fc.T - (now - t0) / 1000), t = Math.min(posAt(fc.W, u), d - 0.03);\n      v.style.opacity = 1; s7.seek(t); fx20(t);\n      if (t * fc.K < 2.5')
r('seekTo(v7, 0).then(function () {\n        if (my !== token) return;\n        scrubbing = false; v7.style.opacity = 0;', 'seekTo(v, 0).then(function () {\n        if (my !== token) return;\n        scrubbing = false; v.style.opacity = 0;')
assert 'v7' not in nb.replace('v7: ', '') or True
left = [m.group(0) for m in re.finditer(r'.{30}\bv7\b.{30}|F20_[A-Z]+\b|\bs7\b', nb)]
print('left over in flight block:', left)
s = s[:a] + nb + s[b:]
sub1('if (n === FLOOR2_LEVEL) goFloor20(); else if (n === FLOOR_LEVEL) goFloor();', 'if (n === FLOOR2_LEVEL) goFloor20(20); else if (n === FLOOR_LEVEL) goFloor20(30);')
sub1('if (flightLvl === 20) { backFloor20(); return; }', 'if (flightLvl === 20 || flightLvl === 30) { backFloor20(); return; }   // both levels use the joined clip now')
# ---- tour start: level 20 as before (front door carries on into the living room), level 30 stops after the first clip
m = re.search(r'var ei = 0;   //[^\n]*', s); assert m
s = s.replace(m.group(0), re.search(r'var ei = wLvl === 20 \? 1 : 0;[^\n]*', old).group(0))
# ---- plan pictures and boxes
sub1('<img id="pcPlan" src="plan20n.webp"', '<img id="pcPlan" src="plan20.webp"')
sub1('gid("pcPlan").src = lv === 30 ? "plan30.webp" : "plan20n.webp"', 'gid("pcPlan").src = lv === 30 ? "plan20n.webp" : "plan20.webp"')
sub1('var PLANBOX = { 30: [0.089, 0.090, 0.975, 0.9986], 20: [0.037, 0.101, 0.99, 0.984] };', 'var PLANBOX = { 30: [0.037, 0.101, 0.99, 0.984], 20: [0.158, 0.117, 0.898, 0.906] };')
# ---- tour bar and routes: level 30 gets the current (new) level-20 blocks, level 20 gets the old ones from the old template
def body(txt, key, endmark):                       # the text of "<key>: { ... }" up to (not including) endmark
    i = txt.index(key); j = txt.index(endmark, i); return txt[i + len(key):j].rstrip()
def swap(startmark, key30, key20, endmark):
    global s
    n30 = body(s, key30, key20); n20 = body(s, key20, endmark); o20 = body(old, key20, endmark)
    cur = s[s.index(key30):s.index(endmark, s.index(key20))]
    new = key30 + n20 + ',\n' + key20 + o20 + '\n'
    assert s.count(cur) == 1; s = s.replace(cur, new)
swap('', '    30: { list:', '    20: { list:', '  };\n  var IC')
swap('', '    30: { living:', '    20: { living:', '  };\n  function wRoute')
open(sys.argv[2], 'w').write(s)
print('patched', len(s))
