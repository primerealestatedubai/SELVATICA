# Level 20: the three hallway clips rebuilt on the new hallway-facing start frame (no pendant light / plant).
#  seg0: walk20_1 keeps frames 0..521 (stream copy) + 5 old frames + the new kitchen clip (E04)   -> same 719 frames
#  seg1: walk20_2 = new master clip (first 6.0 s, E06) + the untouched tail from t = 6.0           -> same 792 frames
#  seg2: walk20_3 = new secondary-bedroom clip (E16)                                               -> same 192 frames
# usage: build_walk20e.py seg0 <topaz K mp4> | seg1 <topaz master mp4> | seg2 <topaz bedroom2 mp4>
import subprocess, sys, os, shutil
import cv2, numpy as np
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
SITE=W+'/site2'; OUT=W+'/web20e'; FPS=24
enc=['-an','-c:v','libx264','-preset','slow','-crf','26','-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-r',str(FPS)]
os.makedirs(OUT,exist_ok=True)
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
def dec(p,vf=None):
    cmd=['ffmpeg','-v','error','-i',p]+(['-vf',vf] if vf else [])+['-f','rawvideo','-pix_fmt','bgr24','-']
    raw=subprocess.run(cmd,capture_output=True).stdout
    return list(np.frombuffer(raw,np.uint8).reshape(-1,1080,1920,3).copy())
def decc(p):                                  # Topaz padding: 2 columns left, 4 right
    return [cv2.resize(f[:,2:1916],(1920,1080),interpolation=cv2.INTER_LANCZOS4) for f in dec(p)]
def write(frames,out):
    pr=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p']+enc+[out],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for f in frames: pr.stdin.write(f.tobytes())
    pr.stdin.close(); assert pr.wait()==0
def faststart(p):
    t=p+'.tmp.mp4'; sh('ffmpeg','-y','-i',p,'-c','copy','-movflags','+faststart',t); shutil.move(t,p)
def reverse(src,dst):
    sh('ffmpeg','-y','-i',src,'-vf','reverse',*enc,dst); faststart(dst)
def concat(parts,out):
    lst=out+'.txt'
    with open(lst,'w') as f:
        for p in parts: f.write("file '%s'\n"%p)
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',out)
which=sys.argv[1]; src=sys.argv[2]
if which=='seg0':
    head=OUT+'/s0_head.mp4'; sh('ffmpeg','-y','-i',SITE+'/walk20_1.mp4','-frames:v','522','-c','copy',head); assert nbf(head)==522,nbf(head)
    old=dec(SITE+'/walk20_1.mp4',"select='between(n,522,526)',setpts=N/FRAME_RATE/TB")
    new=decc(src)[1:]
    print('old',len(old),'new',len(new)); assert len(old)==5 and len(new)==192
    a=old[-1].astype(float); b=new[0].astype(float); print('seam mean abs diff last-old vs first-new',np.abs(a-b).mean())
    for k in range(5):                             # blend the 5 old frames toward the new clip's first frame so the join does not pop
        al=(k+1)/6; old[k]=cv2.addWeighted(old[k],1-al,new[0],al,0)
    tail=OUT+'/s0_tail.mp4'; write(old+new,tail); faststart(tail)
    out=OUT+'/walk20_1.mp4'; concat([head,tail],out); print('seg0 frames',nbf(out)); reverse(out,OUT+'/walk20_1r.mp4')
elif which=='seg1':
    new=decc(src)[1:]; assert len(new)==144,len(new)
    head=OUT+'/s1_head.mp4'; write(new,head); faststart(head)
    tail=OUT+'/s1_tail.mp4'; sh('ffmpeg','-y','-ss','6.0','-i',SITE+'/walk20_2.mp4','-c','copy',tail)
    out=OUT+'/walk20_2.mp4'; concat([head,tail],out); print('seg1 frames',nbf(out),'tail',nbf(tail))
    # does the new clip end where the old one ended?
    oldend=dec(SITE+'/walk20_2.mp4',"select='eq(n,143)'")[0].astype(float); print('end-frame mean abs diff (old vs new E06 end)',np.abs(oldend-new[-1].astype(float)).mean())
    reverse(out,OUT+'/walk20_2r.mp4')
elif which=='seg2':
    new=decc(src)[1:]; assert len(new)==192,len(new)
    out=OUT+'/walk20_3.mp4'; write(new,out); faststart(out); reverse(out,OUT+'/walk20_3r.mp4'); print('seg2 frames',len(new))
