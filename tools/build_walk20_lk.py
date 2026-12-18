# Level 20 (80 m2, Residence 1805): Kitchen from the living room, and Living Room from the kitchen, play their own short clips,
# about 2.5x quicker than the walkthrough footage can be driven (the page caps that at 3.5x because the decoder stutters above it).
#  living_kitchen20.mp4 : walk20_1.mp4 frames 335 (the living room picture, end of E02) .. 718 (the kitchen, end of E04)
#  kitchen_living20.mp4 : the same way back, 718 .. 335
#  Both time-compressed with a gentle start and a smooth stop, light motion blur at speed; first and last frames are exactly
#  the walkthrough's, so the page hands over to the footage without a seam.
# usage: build_walk20_lk.py [seconds=2.0] [crf=24]
import subprocess, sys
import numpy as np
W, H = 1920, 1080; FPS = 30; A0, A1 = 335, 718
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0; CRF = sys.argv[2] if len(sys.argv) > 2 else '24'
SRC = 'site/walk20_1.mp4'
UP, DOWN = 0.3, 0.6                                   # seconds of speeding up / slowing down

def ss(t): return t * t * (3 - 2 * t)
n = int(round(DUR * FPS)) + 1
ts = np.linspace(0, DUR, 2001); v = np.ones_like(ts)
v = np.minimum(v, ss(np.clip(ts / UP, 0, 1))); v = np.minimum(v, ss(np.clip((DUR - ts) / DOWN, 0, 1)))
cum = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(ts))]); cum /= cum[-1]
prog = np.interp(np.arange(n) / FPS, ts, cum); prog[0], prog[-1] = 0, 1
step = np.abs(np.gradient(prog)) * (A1 - A0)          # source frames per output frame
print('frames', n, 'peak speed %.1fx' % (step.max() * FPS / 24))
CLIPS = {'site/living_kitchen20.mp4': A0 + (A1 - A0) * prog, 'site/kitchen_living20.mp4': A1 - (A1 - A0) * prog}

def windows(pos):                                     # each output frame: the source frames inside a half-step window around its position (a 180 degree shutter)
    out = []
    for k in range(n):
        p = int(round(pos[k]))
        if k == 0 or k == n - 1: out.append((p, p)); continue
        h = step[k] * 0.25; out.append((max(A0, int(round(pos[k] - h))), min(A1, int(round(pos[k] + h)))))
    return out
W_ = {name: windows(pos) for name, pos in CLIPS.items()}
res = {}
for name, ws in W_.items():                           # one decoding pass per clip, keeping only the frames still needed (memory)
    need = {}
    for k, (lo, hi) in enumerate(ws): need.setdefault(hi, []).append(k)
    out = [None] * n; left = n
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    buf = {}; i = 0; FB = W * H * 3; lowest = min(lo for lo, hi in ws)
    while left:
        raw = dec.stdout.read(FB)
        if len(raw) < FB: break
        if i >= lowest: buf[i] = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        for k in need.get(i, []):
            lo, hi = ws[k]
            fr = np.mean([buf[j].astype(np.float32) for j in range(lo, hi + 1)], axis=0) + 0.5 if hi > lo else buf[lo]
            out[k] = np.clip(fr, 0, 255).astype(np.uint8); left -= 1
        keep = min([ws[k][0] for k in range(n) if out[k] is None] or [10 ** 9])
        for j in [j for j in buf if j < keep]: del buf[j]
        i += 1
    dec.stdout.close(); dec.wait(); res[name] = out
for name, frames in res.items():
    assert all(f is not None for f in frames), name
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264',
                            '-preset', 'slow', '-crf', CRF, '-g', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', name], stdin=subprocess.PIPE)
    for f in frames: enc.stdin.write(np.ascontiguousarray(f).tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    print('wrote', name, n, 'frames at', FPS, 'fps =', round((n - 1) / FPS, 2), 's')
