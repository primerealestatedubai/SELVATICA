# Merges session 2's Social Area edits into the page template (run on artifact_tpl.html / tools/page_template.html)
import sys,re
LIVE=sys.argv[1]; TPL=sys.argv[2]
live=open(LIVE,encoding='utf8').read(); t=open(TPL,encoding='utf8').read()
def rep(a,b,cnt=1):
    global t
    assert t.count(a)==cnt,(a[:60],t.count(a))
    t=t.replace(a,b)
rep('<video id="v8" class="vid" src="stage14.mp4"','<video id="v8" class="vid" src="stage14.mp4"')
vp_line=re.search(r'^.*<video id="vp".*$',t,re.M).group(0)
rep(vp_line,vp_line+'\n  <video id="vsoc" class="vid" src="social.mp4" muted playsinline preload="none" aria-hidden="true"></video>')
rep('vp = document.getElementById("vp"),','vp = document.getElementById("vp"), vsoc = document.getElementById("vsoc"),')
rep('[tower, v1, v2].forEach(function (el) { el.style.webkitMaskImage','[tower, v1, v2, vsoc].forEach(function (el) { el.style.webkitMaskImage')
rep('v7, v8, vp, planMain','v7, v8, vp, vsoc, planMain')
rep('if (g) selectUnit(+g.getAttribute("data-u"));','if (g) { selectUnit(+g.getAttribute("data-u")); exBtn.click(); }')
rep('else if (mode === "spot") backSpot(); else back();','else if (mode === "spot") backSpot(); else if (mode === "social") backSocial(); else back();',2)
rep('var s = mode === "roof" ? "roof"','var s = mode === "roof" || mode === "social" ? "roof"')
rep('var srcEl = atTop ? tower : (+vp.style.opacity','var srcEl = atTop ? tower : (+vsoc.style.opacity > 0 ? vsoc : +vp.style.opacity')
rep('[v1, v2, v3, v5, v6, v7, v8, vp].concat(WA).forEach(function (v) { if (+v.style.opacity > 0) frameFor(v); });','[v1, v2, v3, v5, v6, v7, v8, vp, vsoc].concat(WA).forEach(function (v) { if (+v.style.opacity > 0) frameFor(v); });')
rep('if (mode === "roof") return;','if (mode === "roof" || mode === "social" || mode === "socpl") return;')
i=live.index('  // Social Area (menu box)'); j=live.index('gid("lnSocial").addEventListener("click", goSocial);')+len('gid("lnSocial").addEventListener("click", goSocial);')
block=live[i:j]+'\n'
k=t.index('gid("lnAvail").addEventListener("click"'); e=t.index('\n',k)+1
t=t[:e]+block+t[e:]
open(TPL,'w',encoding='utf8').write(t)
print("ok")
