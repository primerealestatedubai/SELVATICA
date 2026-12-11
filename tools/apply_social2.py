# Merges session 2's second round (reverse social clip, RATE_SOC 1.8, RATE_PCLIP 4) into the page template.  usage: apply_social2.py <live.html> <template.html>
import sys
live=open(sys.argv[1],encoding='utf8').read(); t=open(sys.argv[2],encoding='utf8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:70],t.count(a)); t=t.replace(a,b)
rep('<video id="vsoc" class="vid" src="social.mp4" muted playsinline preload="none" aria-hidden="true"></video>','<video id="vsoc" class="vid" src="social.mp4" muted playsinline preload="none" aria-hidden="true"></video>\n  <video id="vsocr" class="vid" src="social_r.mp4" muted playsinline preload="none" aria-hidden="true"></video>')
rep('vsoc = document.getElementById("vsoc"),','vsoc = document.getElementById("vsoc"), vsocr = document.getElementById("vsocr"),')
rep('[tower, v1, v2, vsoc].forEach','[tower, v1, v2, vsoc, vsocr].forEach')
rep('v8, vp, vsoc, planMain','v8, vp, vsoc, vsocr, planMain')
rep('(+vsoc.style.opacity > 0 ? vsoc :','(+vsocr.style.opacity > 0 ? vsocr : +vsoc.style.opacity > 0 ? vsoc :')
rep('[v1, v2, v3, v5, v6, v7, v8, vp, vsoc].concat(WA)','[v1, v2, v3, v5, v6, v7, v8, vp, vsoc, vsocr].concat(WA)')
rep('var RATE_PCLIP = 2;                              // playback speed of the pool clip (1 = natural, 8 s; 2 = 4 s)','var RATE_PCLIP = 4;                              // playback speed of the pool clip (1 = natural, 8 s; 4 = 2 s)')
# the social block: take it whole from the live page
a='  // Social Area (menu box)'; b='gid("lnSocial").addEventListener("click", goSocial);'
ti=t.index(a); tj=t.index(b)+len(b); li=live.index(a); lj=live.index(b)+len(b)
t=t[:ti]+live[li:lj]+t[tj:]
open(sys.argv[2],'w',encoding='utf8').write(t); print('ok')
