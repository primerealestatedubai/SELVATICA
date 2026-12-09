import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('var wRampT = 0,','var wIntro = false, wPend = "", wRampT = 0,')
rep('''        wTele = true; wTau = lp; wT = lp / wTotal; wAct && wAct.pause();''','''        wTele = true; wIntro = true; wPend = ""; wTau = lp; wT = lp / wTotal; wAct && wAct.pause();''')
rep('''vintro.style.opacity = 0; dirty = true; wTele = false; }); });''','''vintro.style.opacity = 0; dirty = true; wTele = false; wIntro = false; if (wPend) { var pr2 = wPend; wPend = ""; jumpRoom(pr2); } }); });''')
rep('''    if (wTele || !tour) return;
    var rt = wRoute(r);''','''    if (!tour) return;
    if (wIntro) { wPend = r; return; }               // a click while the plan is still flying into the living room: go there as soon as it has arrived
    if (wTele) return;
    var rt = wRoute(r);''')
open(p,'w').write(s)
