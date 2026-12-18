# Level 20 (80 m2, Residence 1805): new 3D plan > living room flight (PL) that lands on the new living room view (build_walk20h.py).
#  plan_living20.mp4 / living_plan20.mp4 : the flight (Topaz 1080p), its start eased onto the plan screen's picture (the old flight's first
#                                          frame), its end settled onto walk20_1 frame 335 (the living room view the walkthrough stands on);
#                                          retimed to an even cadence and interpolated to 73 frames at 16 fps like before (the page plays it at 3x), and the same frames reversed.
# usage: build_walk20i.py <PL.mp4 (Topaz 1080p)> [crf]
import subprocess, sys, os
import cv2, numpy as np
FPS = 24; W, H = 1920, 1080; N = 6
SITE = 'site'
def dec(p, vf=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p] + (['-vf', vf] if vf else []) + ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy())
def decc(p):                                  # Topaz sometimes pads (2 black columns left, 4 right): cut off and scale back
    fr = dec(p)
    if fr[0][:, :2].mean() < 8 and fr[0][:, -4:].mean() < 8: fr = [cv2.resize(f[:, 2:1916], (W, H), interpolation=cv2.INTER_LANCZOS4) for f in fr]
    return fr
def enc(out, fps=FPS):
    return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(fps), '-i', '-',
                             '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'slow',
                             '-crf', CRF, '-g', '6', '-keyint_min', '6', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
def write(frames, out, fps=FPS):
    p = enc(out, fps)
    for f in frames: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); assert p.wait() == 0
def align(src, dst):                          # affine A with warp(src, A) ~ dst
    k = 4; a = cv2.cvtColor(cv2.resize(src, (W // k, H // k)), cv2.COLOR_BGR2GRAY); b = cv2.cvtColor(cv2.resize(dst, (W // k, H // k)), cv2.COLOR_BGR2GRAY)
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(b, a, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error: pass
    M = M.copy(); M[:, 2] *= k
    return cv2.invertAffineTransform(M)
def to3(M): return np.vstack([M, [0, 0, 1]])
def ss(t): return t * t * (3 - 2 * t)
def settle(fr, pic, at_end, n_=N, border=cv2.BORDER_REFLECT):   # the first (or last) n frames move onto the exact picture and dissolve into it
    fr = list(fr); picf = pic.astype(np.float32); n = len(fr)
    for j in range(n_):
        i = n - n_ + j if at_end else n_ - 1 - j
        a = ss((j + 1) / n_)
        A = align(pic, fr[i])
        Cf = (1 - a) * np.eye(3) + a * np.linalg.inv(to3(A)); Cp = Cf @ to3(A)
        f2 = cv2.warpAffine(fr[i].astype(np.float32), Cf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=border, borderValue=(255, 255, 255))
        p2 = cv2.warpAffine(picf, Cp[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=border, borderValue=(255, 255, 255))
        fr[i] = np.clip(f2 * (1 - a) + p2 * a, 0, 255).astype(np.uint8)
    return fr
def onto(fr, pic, k):                         # the first k frames carry a fading correction warp, so the clip starts exactly where the old picture was
    A = align(fr[0], pic); out = []
    for i, f in enumerate(fr):
        if i >= k: out.append(f); continue
        w = 1 - ss(i / k); C = (1 - w) * np.eye(3) + w * to3(A)
        out.append(cv2.warpAffine(f, C[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255)))
    return out

def dejudder(fr, win=8.0, nout=None):
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    g = [cv2.cvtColor(cv2.resize(f, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for f in fr]
    n = len(fr); fab = [dis.calc(g[i], g[i + 1], None) for i in range(n - 1)]; fba = [dis.calc(g[i + 1], g[i], None) for i in range(n - 1)]
    step = np.array([np.median(np.hypot(f[..., 0], f[..., 1])) for f in fab]) + 1e-3
    c = np.concatenate([[0], np.cumsum(step)])
    x = np.arange(-int(3 * win), int(3 * win) + 1); k = np.exp(-0.5 * (x / win) ** 2); k /= k.sum()
    sm = np.convolve(np.pad(step, len(x) // 2, mode='edge'), k, mode='valid')
    T = np.concatenate([[0], np.cumsum(sm)]); T *= c[-1] / T[-1]
    m = nout or n; T = np.interp(np.linspace(0, n - 1, m), np.arange(n), T)   # m evenly spaced output frames (interpolated, not picked)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); out = [fr[0]]
    for j in range(1, m - 1):
        u = float(np.interp(T[j], c, np.arange(n))); i = min(int(u), n - 2); a = u - i
        if a < 1e-3: out.append(fr[i]); continue
        if a > 1 - 1e-3: out.append(fr[i + 1]); continue
        Fba = cv2.resize(fba[i], (W, H)) * 2; Fab = cv2.resize(fab[i], (W, H)) * 2
        A = cv2.remap(fr[i], xx + a * Fba[..., 0], yy + a * Fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        B = cv2.remap(fr[i + 1], xx + (1 - a) * Fab[..., 0], yy + (1 - a) * Fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        out.append(np.clip(A.astype(np.float32) * (1 - a) + B.astype(np.float32) * a + 0.5, 0, 255).astype(np.uint8))
    out.append(fr[-1]); return out
PLP = sys.argv[1]; CRF = sys.argv[2] if len(sys.argv) > 2 else '26'
c = cv2.VideoCapture(SITE + '/walk20_1.mp4'); c.set(cv2.CAP_PROP_POS_FRAMES, 335); ok, living = c.read(); assert ok
plan0 = dec(SITE + '/plan_living20.mp4')[0]                  # the flight's first picture = the plan screen under the clip
pl = settle(onto(dejudder(decc(PLP), 8.0, 73), plan0, 22), living, True, 5)   # retimed to an even cadence and to 73 interpolated frames first
for k in (1, 2, 3): a = ss(k / 4); pl[k] = np.clip(pl[k] * a + plan0 * (1.0 - a), 0, 255).astype(np.uint8)   # each early frame eases in from the exact plan picture
pl[0] = plan0; pl[-1] = living
assert len(pl) == 73, len(pl)
write(pl, SITE + '/plan_living20.mp4', 16); write(pl[::-1], SITE + '/living_plan20.mp4', 16)
print('plan_living20', len(pl))
