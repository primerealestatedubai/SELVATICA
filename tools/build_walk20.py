# Level 20, unit 5 walkthrough: clips E01.. (plan > entrance hall > living room > dining > kitchen) joined into walk20_N.mp4 (1080p) and their reverses walk20_Nr.mp4,
# plus walk/manifest20.json. The first frame of every clip after the first is dropped (it repeats the previous end frame); the idle first frames of E01 are trimmed.
import subprocess, json, os, numpy as np
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
F=W+'/f20'; SITE=W+'/site2'; FPS=24; LIM=12.0*1024*1024; CRF='26'
CLIPS=[('E01',F+'/E1.mp4'),('E02',F+'/L1_1080.mp4'),('E03',F+'/D2_1080.mp4'),('E04',F+'/K2_1080.mp4')]   # E01 is 720p and is enlarged to 1080p
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
enc=['-an','-c:v','libx264','-preset','slow','-crf',CRF,'-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-r',str(FPS)]
os.makedirs(W+'/web20',exist_ok=True); parts=[]
for cid,src in CLIPS:
    s=1
    if cid=='E01':
        r=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True)
        g=np.frombuffer(r.stdout,np.uint8).reshape(-1,90,160).astype(float); s=max(0,int(np.argmax(np.abs(g-g[0]).mean((1,2))>2.0))-3)
    out='%s/web20/%s.mp4'%(W,cid)
    sh('ffmpeg','-y','-i',src,'-vf','scale=1920:1080:flags=lanczos,trim=start_frame=%d,setpts=PTS-STARTPTS'%s,*enc,out)
    rout='%s/web20/%s_r.mp4'%(W,cid)
    sh('ffmpeg','-y','-i',out,'-vf','reverse',*enc,rout)
    k=nbf(out); parts.append((cid,out,rout,k)); print(cid,'frames',k,os.path.getsize(out)//1024,'KB')
groups=[[]]; size=0
for p in parts:
    sz=os.path.getsize(p[1])
    if groups[-1] and size+sz>LIM: groups.append([]); size=0
    groups[-1].append(p); size+=sz
for f in os.listdir(SITE):
    if f.startswith('walk20'): os.remove(SITE+'/'+f)
segs=[]; items=[]
for gi,g in enumerate(groups):
    lst=W+'/web20/seg%d.txt'%gi; open(lst,'w').write(''.join("file '%s'\n"%p[1] for p in g))
    fn='walk20_%d.mp4'%(gi+1); rfn='walk20_%dr.mp4'%(gi+1)
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',SITE+'/'+fn)
    rl=W+'/web20/seg%dr.txt'%gi; open(rl,'w').write(''.join("file '%s'\n"%p[2] for p in reversed(g)))
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',rl,'-c','copy','-movflags','+faststart',SITE+'/'+rfn)
    n=nbf(SITE+'/'+fn); assert n==nbf(SITE+'/'+rfn)
    off=0.0
    for p in g: items.append({'id':p[0],'seg':gi,'a':round(off,4),'b':round(off+p[3]/FPS,4)}); off+=p[3]/FPS
    segs.append({'file':fn,'rfile':rfn,'frames':n,'dur':round(n/FPS,4)})
    print(fn,[p[0] for p in g],round(off,2),'s',os.path.getsize(SITE+'/'+fn)//1024,'KB',os.path.getsize(SITE+'/'+rfn)//1024,'KB')
json.dump({'segs':segs,'items':items},open(W+'/walk/manifest20.json','w'),indent=1); print('total s',round(sum(i['b']-i['a'] for i in items),2))
