# Level 20 kitchen, second view: the camera moves from the kitchen view towards the island and turns 180 degrees to look back at the living / dining area.
# Adds segment 3 (walk20_4.mp4 + walk20_4r.mp4) to walk/manifest20.json and two clips after E04: K1 (the turn, forward) and K2 (the turn played backwards, back to the kitchen view).
# usage: build_walk20_kitchen.py <Topaz 1080p mp4>
import subprocess, json, sys, shutil, os
import cv2, numpy as np
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
FPS = 24; CRF = '26'
enc = ['-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', CRF, '-g', '6', '-keyint_min', '6', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
fr = [cv2.resize(f[:, 2:1916], (1920, 1080), interpolation=cv2.INTER_LANCZOS4) for f in np.frombuffer(raw, np.uint8).reshape(-1, 1080, 1920, 3)]   # Topaz padding: 2 columns left, 4 right
fr = fr[1:]                                              # the first frame repeats the last frame of the kitchen clip
out = W + '/site2/walk20_4.mp4'
pr = subprocess.Popen(['ffmpeg', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p'] + enc + [out], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for f in fr: pr.stdin.write(f.tobytes())
pr.stdin.close(); assert pr.wait() == 0
t = out + '.tmp.mp4'; sh('ffmpeg', '-y', '-i', out, '-c', 'copy', '-movflags', '+faststart', t); shutil.move(t, out)
rv = W + '/site2/walk20_4r.mp4'; sh('ffmpeg', '-y', '-i', out, '-vf', 'reverse', *enc, rv)
t = rv + '.tmp.mp4'; sh('ffmpeg', '-y', '-i', rv, '-c', 'copy', '-movflags', '+faststart', t); shutil.move(t, rv)
n = len(fr); dur = round(n / FPS, 4)
m = json.load(open(W + '/walk/manifest20.json'))
if any(it['id'] == 'K1' for it in m['items']): sys.exit('K1 already in the manifest')
m['segs'].append({'file': 'walk20_4.mp4', 'rfile': 'walk20_4r.mp4', 'frames': n, 'dur': dur})
i = [it['id'] for it in m['items']].index('E04') + 1
m['items'][i:i] = [{'id': 'K1', 'seg': 3, 'a': 0.0, 'b': dur}, {'id': 'K2', 'seg': 3, 'a': 0.0, 'b': round(dur - 1 / FPS, 4), 'rev': True}]
json.dump(m, open(W + '/walk/manifest20.json', 'w'), indent=1)
print('frames', n, 'dur', dur, 'size', os.path.getsize(out), os.path.getsize(rv))
