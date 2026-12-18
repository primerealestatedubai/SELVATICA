# Level 20 (80 m2, Residence 1805): the tour now lands on the user's new living room picture.
#  plan_living20.mp4 / living_plan20.mp4 : new 3D plan > living room flight (PL), its start eased onto the old plan picture (the plan screen under it),
#                                          its end settled on the landing picture; 73 frames at 16 fps like before (the page plays it at 3x), and its reverse.
#  walk20_1.mp4 / walk20_1r.mp4          : old E01 (frames 0..166) + new E02 (entrance > living, 168 frames) + new E03 (living > hallway pan, 193 frames,
#                                          frame 335 = the landing picture) + old E04 (frames 528..718) -> same 719 frames, same item times.
#  tb20_living.webp, res20.webp           : from the new living room picture.
# usage: build_walk20g.py <dir with PL.mp4 E02.mp4 E03.mp4 (Topaz 1080p)> <new living picture> [crf]
import subprocess, sys, os
import cv2, numpy as np
FPS = 24; W, H = 1920, 1080; N = 6
D, LIV = sys.argv[1], sys.argv[2]; CRF = sys.argv[3] if len(sys.argv) > 3 else '26'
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

old = dec(SITE + '/walk20_1.mp4'); assert len(old) == 719, len(old)
e03 = decc(D + '/E03.mp4'); living = e03[0].copy()          # the landing picture: the first frame of the living > hallway pan
hall = old[527]                                              # where the old pan ended and the hallway > kitchen clip starts
e03 = settle(e03, hall, True); e03[0] = living; assert len(e03) == 193, len(e03)
e02 = settle(settle(decc(D + '/E02.mp4'), old[166], False), living, True)[1:]
if len(e02) > 168: e02 = e02[len(e02) - 168:]
assert len(e02) == 168, len(e02)
seg = old[:167] + e02 + e03 + old[528:]; assert len(seg) == 719, len(seg)
assert np.abs(seg[335].astype(int) - living.astype(int)).mean() < 0.5
write(seg, SITE + '/walk20_1.mp4'); write(seg[::-1], SITE + '/walk20_1r.mp4')

plan0 = dec(SITE + '/plan_living20.mp4')[0]                  # the old flight's first picture = the plan screen under the clip
pl = settle(onto(decc(D + '/PL.mp4'), plan0, 36), living, True, 8)
for j in range(4): a = ss((j + 1) / 5); pl[3 - j] = np.clip(pl[3 - j] * a + plan0 * (1 - a), 0, 255).astype(np.uint8)   # dissolve onto the exact old plan picture
pl[0] = plan0; pl[-1] = living
idx = np.round(np.linspace(0, len(pl) - 1, 73)).astype(int); pl = [pl[i] for i in idx]
write(pl, SITE + '/plan_living20.mp4', 16); write(pl[::-1], SITE + '/living_plan20.mp4', 16)

img = cv2.imread(LIV, cv2.IMREAD_COLOR)
cv2.imwrite(SITE + '/tb20_living.webp', cv2.resize(img, (356, 200), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
cv2.imwrite(SITE + '/res20.webp', cv2.resize(img, (960, 540), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])   # the Enter Virtual Tour card
print('walk20_1', len(seg), 'E02', len(e02), 'E03', len(e03), 'plan_living20', len(pl))
