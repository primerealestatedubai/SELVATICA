# Level 20, unit 5 walkthrough: one clip (plan -> entrance hall) as walk20.mp4 and its reverse walk20r.mp4, plus walk/manifest20.json
import subprocess, json, numpy as np
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
SRC=W+'/f20/E1.mp4'; SITE=W+'/site2'; FPS=24
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
r=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True)
g=np.frombuffer(r.stdout,np.uint8).reshape(-1,90,160).astype(float)
d=np.abs(g-g[0]).mean((1,2)); s=max(0,int(np.argmax(d>2.0))-3); n=len(g)
enc=['-an','-c:v','libx264','-preset','slow','-crf','24','-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p']
sh('ffmpeg','-y','-i',SRC,'-vf','scale=1280:720:flags=lanczos,trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS'%(s,n),'-r',str(FPS),*enc,SITE+'/walk20.mp4')
sh('ffmpeg','-y','-i',SITE+'/walk20.mp4','-vf','reverse','-r',str(FPS),*enc,SITE+'/walk20r.mp4')
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
k=nbf(SITE+'/walk20.mp4'); assert k==nbf(SITE+'/walk20r.mp4')
man={'segs':[{'file':'walk20.mp4','rfile':'walk20r.mp4','frames':k,'dur':round(k/FPS,4)}],'items':[{'id':'E01','seg':0,'a':0.0,'b':round(k/FPS,4)}]}
json.dump(man,open(W+'/walk/manifest20.json','w'),indent=1); print('trim start',s,'of',n,'->',k,'frames',round(k/FPS,2),'s')
