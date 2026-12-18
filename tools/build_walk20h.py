# Level 20 (80 m2, Residence 1805): new living room > hallway pan (E03) generated from the user's living room picture (image 133),
# Topaz 1080p, 193 frames: frame 335 of walk20_1 becomes its first frame (the new living room view), and its end settles onto the
# hallway view (old frame 527), where the hallway > kitchen clip starts. The flights that land on the living room view are not
# regenerated: the end of the entrance > living room clip (E02) and of the 3D plan > living room flight (plan_living20) settle onto
# the new picture (a short warp and dissolve), and living_plan20 is that flight reversed. tb20_living.webp and res20.webp from the picture.
# The generated pan has an uneven cadence (every fourth frame hardly moves): it is retimed first (dejudder) so the camera moves
# evenly: progress per frame = median optical-flow length, smoothed over two cadence cycles, and each new frame is interpolated
# along the flow between its two neighbours. The first and last frames stay exactly as they are.
# usage: build_walk20h.py <E03.mp4 (Topaz 1080p)> <living room picture> [crf] [settle frames E02=12] [settle frames plan flight=10]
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

def dejudder(fr, win=8.0):
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    g = [cv2.cvtColor(cv2.resize(f, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for f in fr]
    n = len(fr); fab = [dis.calc(g[i], g[i + 1], None) for i in range(n - 1)]; fba = [dis.calc(g[i + 1], g[i], None) for i in range(n - 1)]
    step = np.array([np.median(np.hypot(f[..., 0], f[..., 1])) for f in fab]) + 1e-3
    c = np.concatenate([[0], np.cumsum(step)])
    x = np.arange(-int(3 * win), int(3 * win) + 1); k = np.exp(-0.5 * (x / win) ** 2); k /= k.sum()
    sm = np.convolve(np.pad(step, len(x) // 2, mode='edge'), k, mode='valid')
    T = np.concatenate([[0], np.cumsum(sm)]); T *= c[-1] / T[-1]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); out = [fr[0]]
    for j in range(1, n - 1):
        u = float(np.interp(T[j], c, np.arange(n))); i = min(int(u), n - 2); a = u - i
        if a < 1e-3: out.append(fr[i]); continue
        if a > 1 - 1e-3: out.append(fr[i + 1]); continue
        Fba = cv2.resize(fba[i], (W, H)) * 2; Fab = cv2.resize(fab[i], (W, H)) * 2
        A = cv2.remap(fr[i], xx + a * Fba[..., 0], yy + a * Fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        B = cv2.remap(fr[i + 1], xx + (1 - a) * Fab[..., 0], yy + (1 - a) * Fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        out.append(np.clip(A.astype(np.float32) * (1 - a) + B.astype(np.float32) * a + 0.5, 0, 255).astype(np.uint8))
    out.append(fr[-1]); return out
E03P, LIV = sys.argv[1], sys.argv[2]; CRF = sys.argv[3] if len(sys.argv) > 3 else '26'
NE02 = int(sys.argv[4]) if len(sys.argv) > 4 else 12; NPL = int(sys.argv[5]) if len(sys.argv) > 5 else 10
old = dec(SITE + '/walk20_1.mp4'); assert len(old) == 719, len(old)
e03 = dejudder(decc(E03P)); assert len(e03) == 193, len(e03); living = e03[0].copy()
e03 = settle(e03, old[527], True); e03[0] = living
e02 = settle(old[167:335], living, True, NE02); assert len(e02) == 168
seg = old[:167] + e02 + e03 + old[528:]; assert len(seg) == 719, len(seg)
assert np.abs(seg[335].astype(int) - living.astype(int)).mean() < 0.5
write(seg, SITE + '/walk20_1.mp4'); write(seg[::-1], SITE + '/walk20_1r.mp4')
pl = dec(SITE + '/plan_living20.mp4'); n0 = len(pl)
pl = settle(pl, living, True, NPL); pl[-1] = living
write(pl, SITE + '/plan_living20.mp4', 16); write(pl[::-1], SITE + '/living_plan20.mp4', 16)
img = cv2.imread(LIV, cv2.IMREAD_COLOR)
cv2.imwrite(SITE + '/tb20_living.webp', cv2.resize(img, (356, 200), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
cv2.imwrite(SITE + '/res20.webp', cv2.resize(img, (960, 540), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
print('walk20_1', len(seg), 'E03', len(e03), 'plan_living20', len(pl), 'of', n0)
