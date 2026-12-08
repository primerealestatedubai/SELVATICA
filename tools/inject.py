import json
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
t=open(W+'/site2/artifact_tpl.html').read()
m=json.load(open(W+'/walk/manifest.json'))
assert t.count('/*WALKDATA*/null')==1
m20=json.load(open(W+'/walk/manifest20.json'))
assert t.count('/*WALKDATA20*/null')==1
open(W+'/site2/artifact.html','w').write(t.replace('/*WALKDATA*/null',json.dumps(m,separators=(',',':'))).replace('/*WALKDATA20*/null',json.dumps(m20,separators=(',',':'))))
print('injected',len(m['items']),'items')
