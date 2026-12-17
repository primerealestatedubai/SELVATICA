# Top floor clips: plan -> Solarium / Pool / Firepit (Higgsfield, 4 s, Topaz 1080p).
# The first frames ease from the exact plan picture into the clip, and the last half second lines the clip up with the
# area's picture and dissolves into it, so the page can swap plan -> video -> picture with no jump. Writes the clip and
# its reverse (for Back). usage: build_top_clips.py <scratch dir with sol_up.mp4 pool_up.mp4 fire_up.mp4> [crf]
import sys, subprocess, numpy as np, cv2
W, H, FPS = 1920, 1080, 24
D = sys.argv[1]; CRF = sys.argv[2] if len(sys.argv) > 2 else '26'
CLIPS = [('sol_up.mp4', 'top_solarium'), ('pool_up.mp4', 'top_pool'), ('fire_up.mp4', 'top_firepit')]
N_IN, N_OUT = 6, 6

def frames(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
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
    return cv2.invertAffineTransform(M)     # ECC gives dst->src sampling; invert to map src -> dst

def to3(M): return np.vstack([M, [0, 0, 1]])
def ss(t): return t * t * (3 - 2 * t)

def enc(fr, out, rev=False):
    seq = fr[::-1] if rev else fr
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'slow',
                          '-crf', CRF, '-g', '12', '-keyint_min', '12', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in seq: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()

plan = still('site/plan_top.webp')
for src, name in CLIPS:
    fr = [f.astype(np.float32) for f in frames(D + '/' + src)]
    pic = still('site/%s.webp' % name).astype(np.float32); n = len(fr)
    for i in range(N_IN):                          # plan -> clip
        b = ss((i + 1) / (N_IN + 1)) if i else 0.0
        fr[i] = plan * (1 - b) + fr[i] * b
    for j in range(N_OUT):                         # clip -> picture, lined up
        i = n - N_OUT + j; a = ss((j + 1) / N_OUT)
        A = align(pic.astype(np.uint8), fr[i].astype(np.uint8))      # picture -> this frame
        Cf = (1 - a) * np.eye(3) + a * np.linalg.inv(to3(A))           # correction applied to the frame
        Cp = Cf @ to3(A)                                              # same correction, applied after A, for the picture
        f2 = cv2.warpAffine(fr[i], Cf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        p2 = cv2.warpAffine(pic, Cp[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr[i] = f2 * (1 - a) + p2 * a
        if j == 0: print(name, 'end offset (px, scale):', np.round(A[:, 2], 1), np.round(np.sqrt(abs(np.linalg.det(A[:, :2]))), 3))
    fr = [np.clip(f, 0, 255).astype(np.uint8) for f in fr]
    enc(fr, 'site/%s.mp4' % name); enc(fr, 'site/%s_r.mp4' % name, rev=True)
    print('wrote site/%s.mp4 and site/%s_r.mp4' % (name, name))
