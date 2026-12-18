# Level 20 (80 m2, Residence 1805), third version of the quick clips (build_walk20_lk3.py): living room <> kitchen as in the second
# version below, plus living room <> dining room: E03 at the fast speed, easing to a stop on the dining room view (and its mirror).
# Second version: only the living room > dining room
# stretch (E03, walk20_1 frames 335..527) is fast, with motion blur; dining room > kitchen (E04, 528..718) runs at the speed the
# page drives the footage on a normal room click (about 3.5x), then eases to a stop like that does. The way back is the mirror
# image (kitchen > dining room at the normal speed, dining room > living room fast). First and last frames are exactly the
# walkthrough's. Motion blur: each output frame is a triangle-weighted blend of the source frames it sweeps over (360 degree shutter).
# usage: build_walk20_lk3.py <out dir> [fast x=10] [normal x=4] [fps=30] [crf=23]
import subprocess, sys
import numpy as np
W, H = 1920, 1080; A0, DIN, A1 = 335, 527, 718
OUT = sys.argv[1]
FAST = float(sys.argv[2]) * 24 if len(sys.argv) > 2 else 240.0     # source frames per second
NORM = float(sys.argv[3]) * 24 if len(sys.argv) > 3 else 96.0
FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 30
CRF = sys.argv[5] if len(sys.argv) > 5 else '23'
SRC = 'site/walk20_1.mp4'
V0, ACC = 30.0, 420.0                  # start speed and acceleration (frames/s, frames/s^2); the way back ends with this, mirrored
VEND, DEC = 17.0, 55.0                 # end speed (0.7x, as the page's ease-out) and deceleration
FAST_END = DIN - 70, DIN - 4          # the fast stretch fades into the normal speed over these source frames

def ss(t): return t * t * (3 - 2 * t)
def speed(s):                          # speed at source frame s on the way there (living room > kitchen)
    w = 1 - ss(np.clip((s - FAST_END[0]) / (FAST_END[1] - FAST_END[0]), 0, 1))
    v = NORM + (FAST - NORM) * w
    return np.minimum(v, np.minimum(V0 + np.sqrt(2 * ACC * np.maximum(s - A0, 0)), VEND + np.sqrt(2 * DEC * np.maximum(A1 - s, 0))))
DDEC = 230.0                           # deceleration onto the dining room view (frames/s^2): about a second from the fast speed
def speed_d(s):                        # living room > dining room: the same start, then eases to a stop on the dining room view
    v = np.minimum(FAST, V0 + np.sqrt(2 * ACC * np.maximum(s - A0, 0)))
    return np.minimum(v, VEND + np.sqrt(2 * DDEC * np.maximum(DIN - s, 0)))
def plan(rev, end=A1, sp=speed):       # the way back is the exact mirror in time of the way there
    s = np.linspace(A0, end, 20001); v = sp(s)
    t = np.concatenate([[0], np.cumsum(np.diff(s) / ((v[1:] + v[:-1]) / 2))])
    T = t[-1]; n = int(round(T * FPS)) + 1; tt = np.linspace(0, T, n)
    pos = np.interp(tt, t, s); pos[0], pos[-1] = A0, end
    return (pos[::-1].copy() if rev else pos), T
CLIPS = {}
for rev, name, end, sp in ((False, 'living_kitchen20.mp4', A1, speed), (True, 'kitchen_living20.mp4', A1, speed),
                           (False, 'living_dining20.mp4', DIN, speed_d), (True, 'dining_living20.mp4', DIN, speed_d)):
    pos, T = plan(rev, end, sp); CLIPS[OUT + '/' + name] = pos
    st = np.abs(np.gradient(pos))
    print(name, 'frames', len(pos), 'duration %.2f s' % T, 'peak %.1fx' % (st.max() * FPS / 24), 'dining room frame at %.2f s' % (np.argmin(np.abs(pos - DIN)) / FPS))

def weights(pos):                      # per output frame: {source frame: weight}, a triangle over the step either side
    n = len(pos); st = np.abs(np.gradient(pos)); out = []
    for k in range(n):
        if k == 0 or k == n - 1: out.append({int(round(pos[k])): 1.0}); continue
        h = max(st[k], 1e-6); lo, hi = int(np.floor(pos[k] - h)), int(np.ceil(pos[k] + h)); ws = {}
        for j in range(max(A0, lo), min(A1, hi) + 1):
            wgt = max(0.0, 1 - abs(j - pos[k]) / h)
            if wgt > 0: ws[j] = wgt
        if not ws: ws = {int(round(pos[k])): 1.0}
        tot = sum(ws.values()); out.append({j: x / tot for j, x in ws.items()})
    return out
for name, pos in CLIPS.items():
    ws = weights(pos); n = len(pos)
    need = {}
    for k, d in enumerate(ws): need.setdefault(max(d), []).append(k)
    res = [None] * n; left = n; buf = {}; i = 0; FB = W * H * 3
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    while left:
        raw = dec.stdout.read(FB)
        if len(raw) < FB: break
        if i >= A0: buf[i] = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        for k in need.get(i, []):
            d = ws[k]
            if len(d) == 1: res[k] = buf[next(iter(d))].copy()
            else:
                acc = np.zeros((H, W, 3), np.float32)
                for j, x in d.items(): acc += buf[j].astype(np.float32) * x
                res[k] = np.clip(acc + 0.5, 0, 255).astype(np.uint8)
            left -= 1
        keep = min([min(ws[k]) for k in range(n) if res[k] is None] or [10 ** 9])
        for j in [j for j in buf if j < keep]: del buf[j]
        i += 1
    dec.stdout.close(); dec.wait()
    assert left == 0, (name, left)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264',
                            '-preset', 'slow', '-crf', CRF, '-g', str(FPS // 2), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', name], stdin=subprocess.PIPE)
    for f in res: enc.stdin.write(np.ascontiguousarray(f).tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    print('wrote', name)
