# Level 20 (80 m2, Residence 1805): a click on Kitchen from the living room plays its own short clip, about 2.5x quicker than
# the walkthrough footage can be driven (the page caps that at 3.5x because the decoder stutters above it).
#  living_kitchen20.mp4 : walk20_1.mp4 frames 335 (the living room picture, end of E02) .. 718 (the kitchen, end of E04),
#                         time-compressed with a gentle start and a smooth stop, light motion blur at speed; first and last
#                         frames are exactly the walkthrough's, so the page hands over to the footage without a seam.
# usage: build_walk20_lk.py [seconds=2.3] [crf=24]
import subprocess, sys
import numpy as np
W, H = 1920, 1080; FPS = 30; A0, A1 = 335, 718
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 2.3; CRF = sys.argv[2] if len(sys.argv) > 2 else '24'
SRC, OUT = 'site/walk20_1.mp4', 'site/living_kitchen20.mp4'
UP, DOWN = 0.3, 0.6                                   # seconds of speeding up / slowing down

def ss(t): return t * t * (3 - 2 * t)
n = int(round(DUR * FPS)) + 1
ts = np.linspace(0, DUR, 2001); v = np.ones_like(ts)
v = np.minimum(v, ss(np.clip(ts / UP, 0, 1))); v = np.minimum(v, ss(np.clip((DUR - ts) / DOWN, 0, 1)))
cum = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(ts))]); cum /= cum[-1]
pos = A0 + (A1 - A0) * np.interp(np.arange(n) / FPS, ts, cum); pos[0], pos[-1] = A0, A1
step = np.gradient(pos)                               # source frames per output frame
print('frames', n, 'peak speed %.1fx' % (step.max() * FPS / 24))

dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                        '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264',
                        '-preset', 'slow', '-crf', CRF, '-g', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
# each output frame: the source frames inside a half-step window around its position (a 180 degree shutter), averaged
wins = []
for k in range(n):
    if k == 0 or k == n - 1: wins.append((int(pos[k]), int(pos[k]))); continue
    h = max(0.0, step[k] * 0.25); lo, hi = int(round(pos[k] - h)), int(round(pos[k] + h)); wins.append((max(A0, lo), min(A1, hi)))
buf = {}; k = 0; i = 0; FB = W * H * 3
while k < n:
    raw = dec.stdout.read(FB)
    if len(raw) < FB: break
    if i >= A0: buf[i] = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    while k < n and i >= wins[k][1]:
        lo, hi = wins[k]; fr = np.mean([buf[j].astype(np.float32) for j in range(lo, hi + 1)], axis=0) if hi > lo else buf[lo].astype(np.float32)
        enc.stdin.write(np.clip(fr + 0.5, 0, 255).astype(np.uint8).tobytes()); k += 1
        for j in [j for j in buf if j < (wins[k][0] if k < n else 10 ** 9)]: del buf[j]
    i += 1
dec.stdout.close(); dec.wait(); enc.stdin.close(); assert enc.wait() == 0 and k == n, (k, n)
print('wrote', OUT, n, 'frames at', FPS, 'fps =', round((n - 1) / FPS, 2), 's')
