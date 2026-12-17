# Social Area: the terrace labels fly into their areas (Higgsfield, 3 s, Topaz 1080p) instead of the digital zoom.
# Each clip eases out of the exact last frame of social.mp4 (the terrace at rest) and, over its last frames, lines up with the
# area's picture (soc_*.webp) and dissolves into it, so the page can swap terrace -> clip -> picture with no jump.
# Writes socf_<name>.mp4 and its reverse socf_<name>_r.mp4 (for Back).
# usage: build_soc_clips.py <dir with <name>.mp4 Topaz upscales> name [name ...]   (names: relax pickle bbq play pool)
import sys, os, subprocess, numpy as np, cv2
W, H, FPS = 1920, 1080, 24
D = sys.argv[1]; NAMES = sys.argv[2:]; CRF = os.environ.get('CRF', '29'); N_IN, N_OUT = 4, 6

def frames(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
    fr = list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
    if fr[0][:, :2].mean() < 8 and fr[0][:, -4:].mean() < 8:          # Topaz padding (2 columns left, 4 right): cut off and scale back
        fr = [cv2.resize(f[:, 2:1916], (W, H), interpolation=cv2.INTER_LANCZOS4) for f in fr]
    return fr
def still(p):
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[:2] != (H, W) else im
def align(src, dst):
    k = 4; a = cv2.cvtColor(cv2.resize(src, (W // k, H // k)), cv2.COLOR_BGR2GRAY); b = cv2.cvtColor(cv2.resize(dst, (W // k, H // k)), cv2.COLOR_BGR2GRAY)
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(b, a, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error: pass
    M = M.copy(); M[:, 2] *= k
    return cv2.invertAffineTransform(M)
def to3(M): return np.vstack([M, [0, 0, 1]])
def ss(t): return t * t * (3 - 2 * t)
def enc(fr, out, rev=False):
    seq = fr[::-1] if rev else fr
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'slow',
                          '-crf', CRF, '-g', '12', '-keyint_min', '12', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in seq: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); assert p.wait() == 0

raw = subprocess.run(['ffmpeg', '-v', 'error', '-sseof', '-0.2', '-i', 'site/social.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
terr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[-1].astype(np.float32)   # the terrace as it rests on screen
for name in NAMES:
    fr = [f.astype(np.float32) for f in frames('%s/%s.mp4' % (D, name))]
    pic = still('site/soc_%s.webp' % name).astype(np.float32); n = len(fr)
    for i in range(N_IN):                          # terrace -> clip
        b = ss(i / N_IN)
        fr[i] = terr * (1 - b) + fr[i] * b
    for j in range(N_OUT):                         # clip -> picture, lined up
        i = n - N_OUT + j; a = ss((j + 1) / N_OUT)
        A = align(pic.astype(np.uint8), fr[i].astype(np.uint8))
        Cf = (1 - a) * np.eye(3) + a * np.linalg.inv(to3(A)); Cp = Cf @ to3(A)
        f2 = cv2.warpAffine(fr[i], Cf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        p2 = cv2.warpAffine(pic, Cp[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr[i] = f2 * (1 - a) + p2 * a
        if j == 0: print(name, 'end offset (px, scale):', np.round(A[:, 2], 1), np.round(np.sqrt(abs(np.linalg.det(A[:, :2]))), 3))
    fr = [np.clip(f, 0, 255).astype(np.uint8) for f in fr]
    enc(fr, 'site/socf_%s.mp4' % name); enc(fr, 'site/socf_%s_r.mp4' % name, rev=True)
    print('wrote site/socf_%s.mp4 and site/socf_%s_r.mp4 (%d frames)' % (name, name, n))
