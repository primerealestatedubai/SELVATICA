# Level 20, unit 5 walkthrough, part 3: adds E16 (hallway > secondary bedroom, 1080p upscale) and E17 (= E16 backwards, out to the hallway) after the clips in manifest20.json.
# walk20_1 and walk20_2 (and their reverses) are kept as they are. The first frame of E16 is dropped (it repeats the hallway frame the walkthrough ends on).
import subprocess, json, os
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
SRC=W+'/f20/S1_1080.mp4'; SITE=W+'/site2'; FPS=24; CRF='26'
def sh(*a): subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def nbf(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',p],capture_output=True,text=True); return int(o.stdout.strip())
enc=['-an','-c:v','libx264','-preset','slow','-crf',CRF,'-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-r',str(FPS)]
if not os.path.exists(W+'/walk/manifest20_part2.json'): json.dump(json.load(open(W+'/walk/manifest20.json')),open(W+'/walk/manifest20_part2.json','w'),indent=1)
m=json.load(open(W+'/walk/manifest20_part2.json')); assert len(m['segs'])==2
os.makedirs(W+'/web20c',exist_ok=True); out=W+'/web20c/E16.mp4'; rout=W+'/web20c/E16_r.mp4'
sh('ffmpeg','-y','-i',SRC,'-vf','scale=1920:1080:flags=lanczos,trim=start_frame=1,setpts=PTS-STARTPTS',*enc,out)
sh('ffmpeg','-y','-i',out,'-vf','reverse',*enc,rout)
n=nbf(out); fn='walk20_3.mp4'; rfn='walk20_3r.mp4'
shutil=__import__('shutil'); shutil.copy(out,SITE+'/'+fn); shutil.copy(rout,SITE+'/'+rfn)
# plain mp4 copies need fast start for the page: remux
for f in (fn,rfn):
    sh('ffmpeg','-y','-i',SITE+'/'+f,'-c','copy','-movflags','+faststart',W+'/web20c/tmp_'+f); shutil.move(W+'/web20c/tmp_'+f,SITE+'/'+f)
assert n==nbf(SITE+'/'+fn)==nbf(SITE+'/'+rfn)
si=2; m['segs'].append({'file':fn,'rfile':rfn,'frames':n,'dur':round(n/FPS,4)})
m['items'].append({'id':'E16','seg':si,'a':0.0,'b':round(n/FPS,4)})
m['items'].append({'id':'E17','seg':si,'a':0.0,'b':round(n/FPS-1/FPS,4),'rev':True})
json.dump(m,open(W+'/walk/manifest20.json','w'),indent=1)
print('frames',n,os.path.getsize(SITE+'/'+fn)//1024,'KB',os.path.getsize(SITE+'/'+rfn)//1024,'KB','timeline s',round(sum(i['b']-i['a'] for i in m['items']),1))
