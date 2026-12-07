# Rebuild only the first walkthrough clip (E01, plan > entrance) from its Topaz 1080p upscale and re-join walk20_1.mp4 / walk20_1r.mp4 (E02..E04 are reused from web20/).
import subprocess, numpy as np
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'; F=W+'/f20'; SITE=W+'/site2'; CRF='26'
enc=['-an','-c:v','libx264','-preset','slow','-crf',CRF,'-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-r','24']
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
r=subprocess.run(['ffmpeg','-v','error','-i',F+'/E1.mp4','-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True)
g=np.frombuffer(r.stdout,np.uint8).reshape(-1,90,160).astype(float); s=max(0,int(np.argmax(np.abs(g-g[0]).mean((1,2))>2.0))-3)
sh('ffmpeg','-y','-i',F+'/L20_4_up.mp4','-vf','scale=1920:1080:flags=lanczos,trim=start_frame=%d,setpts=PTS-STARTPTS'%s,*enc,W+'/web20/E01.mp4')
sh('ffmpeg','-y','-i',W+'/web20/E01.mp4','-vf','reverse',*enc,W+'/web20/E01_r.mp4')
print('E01 frames',nbf(W+'/web20/E01.mp4'),'trim',s)
sh('ffmpeg','-y','-f','concat','-safe','0','-i',W+'/web20/seg0.txt','-c','copy','-movflags','+faststart',SITE+'/walk20_1.mp4')
sh('ffmpeg','-y','-f','concat','-safe','0','-i',W+'/web20/seg0r.txt','-c','copy','-movflags','+faststart',SITE+'/walk20_1r.mp4')
print(nbf(SITE+'/walk20_1.mp4'),nbf(SITE+'/walk20_1r.mp4'))
