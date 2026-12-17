# Level 20 (unit 5): the four hallway clips rebuilt on the user's new hallway-facing frame (wider glass-block wall, sink hidden).
#  seg0: walk20_1 = frames 0..335 (stream copy) + new E03 (living > hallway, frames 1..192) + new E04 (hallway > kitchen, frames 2..192) -> same 719 frames
#  seg1: walk20_2 = new E06 (hallway > master, 144 frames) + the untouched tail from t = 6.0                                       -> same 792 frames
#  seg2: walk20_3 = new E16 (hallway > bedroom 2, 192 frames)                                                                      -> same 192 frames
# Each new clip eases out of / into the exact picture the walkthrough rests on at its ends (6 frames, lined up), so the joins do not jump.
# usage: build_walk20f.py <dir with E03.mp4 E04.mp4 E06.mp4 E16.mp4 (Topaz 1080p)> <new hallway picture> <out dir>
import subprocess, sys, os, shutil
import cv2, numpy as np
SITE = 'site'; FPS = 24; W, H = 1920, 1080; N = 6
D, HALL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
enc = ['-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-g', '6', '-keyint_min', '6', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def nbf(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', p], capture_output=True, text=True); return int(o.stdout.strip())
def dec(p, vf=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p] + (['-vf', vf] if vf else []) + ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy())
def decc(p):                                  # Topaz sometimes pads (2 black columns left, 4 right): cut off and scale back
    fr = dec(p)
    if fr[0][:, :2].mean() < 8 and fr[0][:, -4:].mean() < 8: fr = [cv2.resize(f[:, 2:1916], (W, H), interpolation=cv2.INTER_LANCZOS4) for f in fr]
    return fr
def frame(p, n): return dec(p, "select='eq(n,%d)'" % n)[0]
def write(frames, out):
    pr = subprocess.Popen(['ffmpeg', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bitexact,format=yuv420p'] + enc + [out], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for f in frames: pr.stdin.write(np.ascontiguousarray(f).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
def faststart(p):
    t = p + '.tmp.mp4'; sh('ffmpeg', '-y', '-i', p, '-c', 'copy', '-movflags', '+faststart', t); shutil.move(t, p)
def reverse(src, dst):
    sh('ffmpeg', '-y', '-i', src, '-vf', 'reverse', *enc, dst); faststart(dst)
def concat(parts, out):
    lst = out + '.txt'
    with open(lst, 'w') as f:
        for p in parts: f.write("file '%s'\n" % os.path.abspath(p))
    sh('ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out)
def align(src, dst):                          # affine A with warp(src, A) ~ dst
    k = 4; a = cv2.cvtColor(cv2.resize(src, (W // k, H // k)), cv2.COLOR_BGR2GRAY); b = cv2.cvtColor(cv2.resize(dst, (W // k, H // k)), cv2.COLOR_BGR2GRAY)
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(b, a, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error: pass
    M = M.copy(); M[:, 2] *= k
    return cv2.invertAffineTransform(M)
def to3(M): return np.vstack([M, [0, 0, 1]])
def ss(t): return t * t * (3 - 2 * t)
def settle(fr, pic, at_end):                  # the first (or last) N frames move onto the exact picture and dissolve into it
    fr = [f.astype(np.float32) for f in fr]; pic = pic.astype(np.float32); n = len(fr)
    for j in range(N):
        i = n - N + j if at_end else N - 1 - j
        a = ss((j + 1) / N)
        A = align(pic.astype(np.uint8), np.clip(fr[i], 0, 255).astype(np.uint8))
        Cf = (1 - a) * np.eye(3) + a * np.linalg.inv(to3(A)); Cp = Cf @ to3(A)
        f2 = cv2.warpAffine(fr[i], Cf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        p2 = cv2.warpAffine(pic, Cp[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr[i] = f2 * (1 - a) + p2 * a
    return [np.clip(f, 0, 255).astype(np.uint8) for f in fr]

hall = cv2.resize(cv2.imread(HALL, cv2.IMREAD_COLOR), (W, H), interpolation=cv2.INTER_LANCZOS4)
which = sys.argv[4] if len(sys.argv) > 4 else 'all'
if which in ('all', 'seg0'):
    living = frame(SITE + '/walk20_1.mp4', 335); kitchen = frame(SITE + '/walk20_1.mp4', 718)
    e03 = settle(settle(decc(D + '/E03.mp4'), living, False), hall, True)
    e04 = settle(settle(decc(D + '/E04.mp4'), hall, False), kitchen, True)
    head = OUT + '/s0_head.mp4'; sh('ffmpeg', '-y', '-i', SITE + '/walk20_1.mp4', '-frames:v', '336', '-c', 'copy', head); assert nbf(head) == 336, nbf(head)
    tail = OUT + '/s0_tail.mp4'; write(e03[1:] + e04[2:], tail)
    out = OUT + '/walk20_1.mp4'; concat([head, tail], out); print('seg0 frames', nbf(out), 'E03', len(e03), 'E04', len(e04)); reverse(out, OUT + '/walk20_1r.mp4')
if which in ('all', 'seg1'):
    master = frame(SITE + '/walk20_2.mp4', 143)
    e06 = settle(settle(decc(D + '/E06.mp4'), hall, False), master, True)[1:]; assert len(e06) == 144, len(e06)
    head = OUT + '/s1_head.mp4'; write(e06, head); faststart(head)
    tail = OUT + '/s1_tail.mp4'; sh('ffmpeg', '-y', '-ss', '6.0', '-i', SITE + '/walk20_2.mp4', '-c', 'copy', tail)
    out = OUT + '/walk20_2.mp4'; concat([head, tail], out); print('seg1 frames', nbf(out), 'tail', nbf(tail)); reverse(out, OUT + '/walk20_2r.mp4')
if which in ('all', 'seg2'):
    bed2 = frame(SITE + '/walk20_3.mp4', 191)
    e16 = settle(settle(decc(D + '/E16.mp4'), hall, False), bed2, True)[1:]; assert len(e16) == 192, len(e16)
    out = OUT + '/walk20_3.mp4'; write(e16, out); faststart(out); reverse(out, OUT + '/walk20_3r.mp4'); print('seg2 frames', len(e16))
