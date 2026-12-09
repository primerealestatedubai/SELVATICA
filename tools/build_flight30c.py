# Level 30 flight (unit 8): clip 1 (stage1.mp4, whole tower to the top of the tower, unchanged) is followed by ONE joined file, stage30_k15.mp4:
#   bridge (top of the tower > mid-height facade, new, Topaz 1080p) + glass pass (U8, facade > living room) + lift (U9, living room > the big plan on white),
#   the first frame of the glass pass and of the lift dropped (they repeat the one before), the last frames of the bridge blended toward the glass pass' first frame,
#   then two of every three frames kept (n % 3 != 1) like stage20b_k15.mp4. Also writes the speed table (FLIGHT_R, same method as tools/rate_table.py) and the timing constants.
# v2: bridge (clip 1 end > close-up of the 5 floors below the roof) + NEW glass pass G (close-up > living room) + lift U9. usage: build_flight30c.py <bridge 1080p mp4> <glass 1080p mp4> [crf]
import subprocess, sys, json
import cv2, numpy as np
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
FPS = 24
def read(p, crop=False):                                  # decoded by ffmpeg (cv2's colour conversion tinted the white background green)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    out = list(np.frombuffer(raw, np.uint8).reshape(-1, 1080, 1920, 3).copy())
    if crop:                                              # Topaz padding: 2 black columns left, 4 right
        out = [cv2.resize(f[:, 2:1916], (1920, 1080), interpolation=cv2.INTER_LANCZOS4) for f in out]
    return out
B = read(sys.argv[1], True); U8 = read(sys.argv[2], True); U9 = read(W + '/n20/U9_lift.mp4', True)
def seam(A, nxt, K):                                      # blend the last K frames of A toward nxt's first frame
    for k in range(K):
        a = (k + 1) / (K + 1); i = len(A) - K + k; A[i] = cv2.addWeighted(A[i], 1 - a, nxt[0], a, 0)
seam(B, U8, 6); seam(U8, U9, 6)
frames = B + U8[1:] + U9[1:]
lift0 = len(B) + len(U8) - 1                              # index of the lift's first frame (U9[1]) before thinning
keep = [n for n in range(len(frames)) if n % 3 != 1]
lift_k = sum(1 for n in keep if n < lift0)                # ... and after thinning
out = W + '/b2/stage30_c.mp4'
pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'slow',
                       '-crf', sys.argv[3] if len(sys.argv) > 3 else '24', '-g', '6', '-keyint_min', '6', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for n in keep: pr.stdin.write(frames[n].tobytes())
pr.stdin.close(); assert pr.wait() == 0
print('frames', len(frames), 'kept', len(keep), 'lift starts at kept frame', lift_k)
# ---- speed table: motion per frame of clip 1 (first 72 frames) and of the joined file, then a rate per frame so the picture moves steadily (gentle start, soft landing)
def prof(path, w=320, h=180):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{w}x{h}', '-'], capture_output=True)
    g = np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w); o = [0.0]
    for i in range(1, len(g)):
        f = cv2.calcOpticalFlowFarneback(g[i - 1], g[i], None, 0.5, 3, 15, 3, 5, 1.1, 0); mag = np.hypot(f[..., 0], f[..., 1])
        o.append(float(np.median(mag) * 0.5 + np.mean(mag) * 0.5))
    return np.array(o)
m1 = np.load(W + '/walk/motion_clip1.npy')[:72]; m5 = prof(out); np.save(W + '/b2/motion_stage30_c.npy', m5)
m = np.concatenate([m1, m5]).astype(float); n = len(m)
ms = np.maximum(np.convolve(np.pad(m, (3, 3), mode='edge'), np.ones(7) / 7, 'valid'), 0.25)
cum = np.cumsum(ms); u = (cum - ms / 2) / cum[-1]
def f(u):
    a = np.clip(u / 0.10, 0, 1); b = np.clip((1 - u) / 0.18, 0, 1)
    return (0.55 + 0.45 * (a * a * (3 - 2 * a))) * (0.38 + 0.62 * (b * b * (3 - 2 * b)))
RMIN, RMAX = 1.6, 12.0
def total(V):
    r = np.clip(V * f(u) / ms, RMIN, RMAX); return (1 / 24 / r).sum(), r
T = 3.9; lo, hi = 0.05, 400
for _ in range(60):
    mid = (lo + hi) / 2; t, _r = total(mid)
    if t > T: lo = mid
    else: hi = mid
t, r = total(hi)
r = np.exp(np.convolve(np.pad(np.log(r), (4, 4), mode='edge'), np.ones(9) / 9, 'valid')); r = np.clip(r, RMIN, RMAX)
wall = (1 / 24 / r).cumsum()
print('total wall %.2f s, rate min %.1f max %.1f, clip1 part %.2f s' % (wall[-1], r.min(), r.max(), wall[71]))
Tj = lift_k / FPS
json.dump({'r1': [round(float(x), 2) for x in r[:72]], 'r5': [round(float(x), 2) for x in r[72:]], 'lift_t': Tj, 'white_at': Tj + 3.25 / 1.5, 'plain_at': Tj + 3.5 / 1.5, 'frames': len(keep)}, open(W + '/b2/rates30_c.json', 'w'))
