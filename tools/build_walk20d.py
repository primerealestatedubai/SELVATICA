# Level 20 walkthrough rebuilt on the new clip sequence: plan > living room > balcony view > (session-2 clip) kitchen view > pan left (living room) > pan right (hallway); then the hallway > master bedroom clip leads the second segment, hallway > bedroom 2 is the third.
# Each clip after the first drops its first frame (it repeats the last frame of the one before). The last frames of clip 2 are blended toward the first frame of clip 3 (their pictures differ a little) so the join does not pop.
import subprocess, json, os, sys, shutil
import cv2, numpy as np
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
N=W+'/n20'; SITE=W+'/site2'; FPS=24; CRF=os.environ.get('CRF','26')
enc=['-an','-c:v','libx264','-preset','slow','-crf',CRF,'-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-r',str(FPS)]
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
def read(p):                                           # decoded by ffmpeg (not cv2, whose colour conversion added a green tint to the white background)
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return list(np.frombuffer(raw,np.uint8).reshape(-1,1080,1920,3).copy())
def readc(p):                                         # the Topaz upscales of some clips carry black padding (2 columns left, 4 right): cut it off and scale back to 1920 x 1080
    return [cv2.resize(f[:,2:1916],(1920,1080),interpolation=cv2.INTER_LANCZOS4) for f in read(p)]
def write(frames,out):
    h,w=frames[0].shape[:2]
    pr=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p']+enc+[out],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for f in frames: pr.stdin.write(f.tobytes())
    pr.stdin.close(); assert pr.wait()==0
def faststart(p):
    t=p+'.tmp.mp4'; sh('ffmpeg','-y','-i',p,'-c','copy','-movflags','+faststart',t); shutil.move(t,p)
def reverse(src,dst):
    sh('ffmpeg','-y','-i',src,'-vf','reverse',*enc,dst); faststart(dst)
def tmp(n): return W+'/web20d/'+n
os.makedirs(W+'/web20d',exist_ok=True)
which=sys.argv[1]
if which=='seg0':
    clips=[(readc if i in (1,2) else read)(N+'/U%d_%s.mp4'%(i,n)) for i,n in [(1,'plan_living'),(2,'living_balcony'),(3,'session2'),(4,'kitchen_panleft'),(5,'panright_hall')]]
    c2,c3=clips[1],clips[2]
    K=6                                              # blend the last K frames of clip 2 toward clip 3's first frame
    for k in range(K):
        a=(k+1)/(K+1); i=len(c2)-K+k
        c2[i]=cv2.addWeighted(c2[i],1-a,c3[0],a,0)
    frames=list(clips[0])+[f for c in clips[1:] for f in c[1:]]
    out=tmp('walk20_1.mp4'); write(frames,out); faststart(out); reverse(out,tmp('walk20_1r.mp4'))
    lens=[len(clips[0])]+[len(c)-1 for c in clips[1:]]
    print('seg0 frames',len(frames),lens)
    json.dump(lens,open(W+'/web20d/seg0_lens.json','w'))
elif which=='seg1':
    fr=readc(N+'/U6_master.mp4')[1:]; head=tmp('E06new.mp4'); write(fr,head); faststart(head)
    tail=tmp('old_tail.mp4'); sh('ffmpeg','-y','-ss','6.0','-i',SITE+'/walk20_2.mp4','-c','copy',tail)
    with open(tmp('seg1.txt'),'w') as f: f.write("file '%s'\nfile '%s'\n"%(head,tail))
    out=tmp('walk20_2.mp4'); sh('ffmpeg','-y','-f','concat','-safe','0','-i',tmp('seg1.txt'),'-c','copy','-movflags','+faststart',out)
    print('seg1 frames',nbf(out),'head',len(fr),'tail',nbf(tail)); reverse(out,tmp('walk20_2r.mp4'))
elif which=='seg2':
    fr=readc(N+'/U7_bedroom2.mp4')[1:]; out=tmp('walk20_3.mp4'); write(fr,out); faststart(out); reverse(out,tmp('walk20_3r.mp4')); print('seg2 frames',len(fr))
