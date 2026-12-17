# Level 30 (110 m2 unit) walkthrough, first file (walk20b_1 / walk20b_1r): the three clips that touch the living room are
# replaced with new ones that use the user's two new living room pictures (Higgsfield, Topaz 1080p):
#   E01 plan > living room (new picture 1), E02 living room > balcony view (new picture 2), E03 balcony view > kitchen.
# E04 (kitchen > pan left) and E05 (pan right > hallway) are kept from the earlier build (scratch n20/U4, U5).
# Every join is an exact picture: each new clip eases in from its start picture over the first frames and, over its last
# frames, is lined up with its end picture and dissolves into it. Each clip after the first drops its first frame (it is the
# last frame of the one before), so the clip lengths stay 169 / 144 / 192 / 168 / 144 frames and the manifest is unchanged.
# usage: build_walk30_living.py <dir with E01_up.mp4 E02_up.mp4 E03_up.mp4 living1.webp living2.webp> <n20 dir> [crf]
import sys, subprocess, numpy as np, cv2
W, H, FPS = 1920, 1080, 24
D, N20 = sys.argv[1], sys.argv[2]; CRF = sys.argv[3] if len(sys.argv) > 3 else '26'
N_IN, N_OUT = 6, 8

def frames(p, pad=False):                 # pad: the Topaz upscales carry black padding (2 columns left, 4 right): cut it off and scale back to 1920 x 1080
    vf = ('crop=1914:1080:2:0,' if pad else '') + 'scale=%d:%d:flags=lanczos' % (W, H)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))

def still(p):
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[:2] != (H, W) else im

def align(src, dst):                     # affine A (2x3) with warp(src, A) ~ dst, found on a small grey copy
    k = 4; a = cv2.cvtColor(cv2.resize(src, (W // k, H // k)), cv2.COLOR_BGR2GRAY); b = cv2.cvtColor(cv2.resize(dst, (W // k, H // k)), cv2.COLOR_BGR2GRAY)
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(b, a, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error: pass
    M = M.copy(); M[:, 2] *= k
    return cv2.invertAffineTransform(M)

def to3(M): return np.vstack([M, [0, 0, 1]])
def ss(t): return t * t * (3 - 2 * t)

def blend(fr, start, end, name):
    fr = [f.astype(np.float32) for f in fr]; n = len(fr); s = start.astype(np.float32); e = end.astype(np.float32)
    for i in range(N_IN):
        b = ss(i / N_IN)
        fr[i] = s * (1 - b) + fr[i] * b
    for j in range(N_OUT):
        i = n - N_OUT + j; a = ss((j + 1) / N_OUT)
        A = align(end, fr[i].astype(np.uint8))
        Cf = (1 - a) * np.eye(3) + a * np.linalg.inv(to3(A)); Cp = Cf @ to3(A)
        f2 = cv2.warpAffine(fr[i], Cf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        p2 = cv2.warpAffine(e, Cp[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr[i] = f2 * (1 - a) + p2 * a
        if j == 0: print(name, 'end offset (px, scale):', np.round(A[:, 2], 1), np.round(np.sqrt(abs(np.linalg.det(A[:, :2]))), 3))
    return [np.clip(f, 0, 255).astype(np.uint8) for f in fr]

def clips():                              # the five clips of the file, each as its frames (first frame dropped after clip 1)
    old4 = frames(N20 + '/U4_kitchen_panleft.mp4'); kitchen = old4[0]
    plan = frames(N20 + '/U1_plan_living.mp4')[0]
    l1, l2 = still(D + '/living1.webp'), still(D + '/living2.webp')
    yield blend(frames(D + '/E01_up.mp4', True), plan, l1, 'E01')
    yield blend(frames(D + '/E02_up.mp4', True), l1, l2, 'E02')[1:]
    yield blend(frames(D + '/E03_up.mp4', True), l2, kitchen, 'E03')[1:]
    yield old4[1:]
    yield frames(N20 + '/U5_panright_hall.mp4')[1:]

def enc(out):
    return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                             '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'slow',
                             '-crf', CRF, '-g', '6', '-keyint_min', '6', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)

allc = list(clips()); lens = [len(c) for c in allc]; print('clip frames', lens, 'total', sum(lens))
p = enc('site/walk20b_1.mp4')
for c in allc:
    for f in c: p.stdin.write(f.tobytes())
p.stdin.close(); assert p.wait() == 0
p = enc('site/walk20b_1r.mp4')
for c in allc[::-1]:
    for f in c[::-1]: p.stdin.write(f.tobytes())
p.stdin.close(); assert p.wait() == 0
for src, out in [(D + '/living1.webp', 'site/tb20n_living.webp'), (D + '/living2.webp', 'site/tb20n_dining.webp')]:
    cv2.imwrite(out, cv2.resize(still(src), (356, 200), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
cv2.imwrite('site/res30.webp', cv2.resize(still(D + '/living1.webp'), (960, 540), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])   # the Enter Virtual Tour card
print('wrote site/walk20b_1.mp4, site/walk20b_1r.mp4, tb20n_living.webp, tb20n_dining.webp, res30.webp')
