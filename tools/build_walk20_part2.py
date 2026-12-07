# Level 20, unit 5 walkthrough, part 2: adds clips E06.. after the four already built by build_walk20.py (walk20_1.mp4 / walk20_1r.mp4 are kept as they are).
# Timeline: E01 plan>entrance, E02 entrance>living, E03 living>dining/hallway, E04 dining>kitchen, E05 = E04 backwards (kitchen > hallway),
#           E06 hallway > master bedroom door > bedroom, E07 bedroom turns to the two doors, E08 two doors > closet, E09 = E08 backwards, E10 two doors > bathroom,
#           E11 = E10 backwards, E12 closer to the bed, hallway door showing, then E13, E14, E15 = E12, E07, E06 backwards: all the way back to the hallway view.
# The first frame of every new clip is dropped (it repeats the previous end frame); 720p sources are enlarged to 1080p; backwards items reuse the same footage.
import subprocess, json, os
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
F=W+'/f20'; SITE=W+'/site2'; FPS=24; LIM=12.0*1024*1024; CRF='26'
NEW=[('E06',F+'/B1e.mp4'),('E07',F+'/B2.mp4'),('E08',F+'/B3b.mp4'),('E10',F+'/B4.mp4'),('E12',F+'/B5.mp4')]
TIMELINE=[('E01',None),('E02',None),('E03',None),('E04',None),('E05','E04'),('E06',None),('E07',None),('E08',None),('E09','E08'),('E10',None),('E11','E10'),('E14','E07'),('E15','E06')]   # E12 (closer to the bed, 3 s) is built into the file but left out of the timeline for now
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
enc=['-an','-c:v','libx264','-preset','slow','-crf',CRF,'-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-r',str(FPS)]
old=json.load(open(W+'/walk/manifest20_part1.json')) if os.path.exists(W+'/walk/manifest20_part1.json') else json.load(open(W+'/walk/manifest20.json'))
json.dump(old,open(W+'/walk/manifest20_part1.json','w'),indent=1)
assert len(old['segs'])==1 and len(old['items'])==4
os.makedirs(W+'/web20b',exist_ok=True); parts=[]
for cid,src in NEW:
    out='%s/web20b/%s.mp4'%(W,cid); rout='%s/web20b/%s_r.mp4'%(W,cid)
    sh('ffmpeg','-y','-i',src,'-vf','scale=1920:1080:flags=lanczos,trim=start_frame=1,setpts=PTS-STARTPTS',*enc,out)
    sh('ffmpeg','-y','-i',out,'-vf','reverse',*enc,rout)
    k=nbf(out); parts.append((cid,out,rout,k)); print(cid,'frames',k,os.path.getsize(out)//1024,'KB')
groups=[[]]; size=0
for p in parts:
    sz=os.path.getsize(p[1])
    if groups[-1] and size+sz>LIM: groups.append([]); size=0
    groups[-1].append(p); size+=sz
for f in os.listdir(SITE):
    if f.startswith('walk20_') and not f.startswith('walk20_1'): os.remove(SITE+'/'+f)
segs=list(old['segs']); loc={it['id']:(it['seg'],it['a'],it['b']) for it in old['items']}
for gi,g in enumerate(groups):
    si=len(segs); lst=W+'/web20b/seg%d.txt'%si; open(lst,'w').write(''.join("file '%s'\n"%p[1] for p in g))
    fn='walk20_%d.mp4'%(si+1); rfn='walk20_%dr.mp4'%(si+1)
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',SITE+'/'+fn)
    rl=W+'/web20b/seg%dr.txt'%si; open(rl,'w').write(''.join("file '%s'\n"%p[2] for p in reversed(g)))
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',rl,'-c','copy','-movflags','+faststart',SITE+'/'+rfn)
    n=nbf(SITE+'/'+fn); assert n==nbf(SITE+'/'+rfn)
    off=0.0
    for p in g: loc[p[0]]=(si,round(off,4),round(off+p[3]/FPS,4)); off+=p[3]/FPS
    segs.append({'file':fn,'rfile':rfn,'frames':n,'dur':round(n/FPS,4)})
    print(fn,[p[0] for p in g],round(off,2),'s',os.path.getsize(SITE+'/'+fn)//1024,'KB',os.path.getsize(SITE+'/'+rfn)//1024,'KB')
items=[]
for cid,rev in TIMELINE:
    gi,a,b=loc[rev or cid]
    items.append({'id':cid,'seg':gi,'a':a,'b':round(b-1/FPS,4),'rev':True} if rev else {'id':cid,'seg':gi,'a':a,'b':b})
json.dump({'segs':segs,'items':items},open(W+'/walk/manifest20.json','w'),indent=1)
print('timeline seconds',round(sum(i['b']-i['a'] for i in items),1))
