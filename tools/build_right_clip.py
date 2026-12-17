# Right view clip (front view -> right-side view), regenerated with the high-quality right-view picture as its last frame.
# The last few frames are lined up with that picture and dissolve into it, so the right view rests on the sharp picture.
# Writes site/right.mp4 and site/right_r.mp4 (backwards, for Left view). usage: build_right_clip.py <upscaled mp4> <right-view picture> [crf]
import sys, subprocess, numpy as np, cv2
W, H, FPS, N_OUT = 1920, 1080, 24, 8
src, pic_path = sys.argv[1], sys.argv[2]; CRF = sys.argv[3] if len(sys.argv) > 3 else '20'

def frames(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=%d:%d:flags=lanczos' % (W, H), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))

def align(a_img, b_img):                    # affine A with warp(a_img, A) ~ b_img
    k = 4; a = cv2.cvtColor(cv2.resize(a_img, (W // k, H // k)), cv2.COLOR_BGR2GRAY); b = cv2.cvtColor(cv2.resize(b_img, (W // k, H // k)), cv2.COLOR_BGR2GRAY)
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(b, a, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error: pass
    M = M.copy(); M[:, 2] *= k
    return cv2.invertAffineTransform(M)

def to3(M): return np.vstack([M, [0, 0, 1]])
def ss(t): return t * t * (3 - 2 * t)

def enc(fr, out):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'slow',
                          '-crf', CRF, '-tune', 'film', '-g', '6', '-keyint_min', '6', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()

fr = [f.astype(np.float32) for f in frames(src)]
pic = cv2.resize(cv2.imread(pic_path, cv2.IMREAD_COLOR), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); n = len(fr)
for j in range(N_OUT):
    i = n - N_OUT + j; a = ss((j + 1) / N_OUT)
    A = align(pic.astype(np.uint8), fr[i].astype(np.uint8))
    Cf = (1 - a) * np.eye(3) + a * np.linalg.inv(to3(A)); Cp = Cf @ to3(A)
    fr[i] = cv2.warpAffine(fr[i], Cf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * (1 - a) + cv2.warpAffine(pic, Cp[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * a
    print('frame', i, 'offset', np.round(A[:, 2], 1), 'scale', round(float(np.sqrt(abs(np.linalg.det(A[:, :2])))), 3))
fr = [np.clip(f, 0, 255).astype(np.uint8) for f in fr]
enc(fr, 'site/right.mp4'); enc(fr[::-1], 'site/right_r.mp4'); print('wrote site/right.mp4 and site/right_r.mp4')
