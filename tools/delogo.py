import cv2, numpy as np, sys, subprocess
src, dst, cx, cy, w, h = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
dbg = sys.argv[7] if len(sys.argv) > 7 else None
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
ok, f0 = cap.read()
H, W = f0.shape[:2]
g0 = cv2.cvtColor(f0, cv2.COLOR_BGR2GRAY)
m = 10  # context margin in template
tpl = g0[cy-h//2-m:cy+h//2+m, cx-w//2-m:cx+w//2+m].astype(np.float32)
scales = np.linspace(0.55, 1.35, 33)
p = ffm = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
    '-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',dst], stdin=subprocess.PIPE)
x, y, s = cx, cy, 1.0
frame, i, log = f0, 0, []
while True:
    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
    best = (-1, x, y, s)
    for sc in scales:
        if abs(sc - s) > 0.08: continue
        t = cv2.resize(tpl, None, fx=sc, fy=sc)
        th, tw = t.shape
        R = int(60 * max(sc, .6))
        x0, y0 = max(0, int(x - tw/2 - R)), max(0, int(y - th/2 - R))
        x1, y1 = min(W, int(x + tw/2 + R)), min(H, int(y + th/2 + R))
        roi = g[y0:y1, x0:x1]
        if roi.shape[0] < th or roi.shape[1] < tw: continue
        res = cv2.matchTemplate(roi, t, cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(res)
        if mv > best[0]: best = (mv, x0 + ml[0] + tw/2, y0 + ml[1] + th/2, sc)
    if best[0] > 0.35:
        _, nx, ny, ns = best
        x, y, s = 0.5*x + 0.5*nx, 0.5*y + 0.5*ny, 0.6*s + 0.4*ns
    log.append((i, round(best[0], 2), int(x), int(y), round(s, 2)))
    K=float(__import__("os").environ.get("K","1.5")); bw, bh = int(w * s * K) + 6, int(h * s * K) + 6
    mask = np.zeros((H, W), np.uint8)
    cv2.ellipse(mask, (int(x), int(y)), (bw//2, bh//2), 0, 0, 360, 255, -1)
    pad = 60
    X0, Y0, X1, Y1 = max(0, int(x)-bw-pad), max(0, int(y)-bh-pad), min(W, int(x)+bw+pad), min(H, int(y)+bh+pad)
    sub = frame[Y0:Y1, X0:X1]
    fill = cv2.inpaint(sub, mask[Y0:Y1, X0:X1], 7, cv2.INPAINT_TELEA)
    fill = cv2.GaussianBlur(fill, (0, 0), 3)
    a = cv2.GaussianBlur(mask[Y0:Y1, X0:X1], (0, 0), 4).astype(np.float32)[..., None] / 255
    out = frame.copy()
    out[Y0:Y1, X0:X1] = (fill * a + sub * (1 - a)).astype(np.uint8)
    if dbg and i % 24 == 0:
        d = frame.copy(); cv2.ellipse(d, (int(x), int(y)), (bw//2, bh//2), 0, 0, 360, (0,255,255), 2)
        cv2.imwrite(f'{dbg}_{i:03d}.jpg', np.hstack([d, out]))
    p.stdin.write(out.tobytes())
    ok, frame = cap.read(); i += 1
    if not ok: break
p.stdin.close(); p.wait()
print('frames', i, 'lowscore', sum(1 for l in log if l[1] < 0.35))
for l in log[::24]: print(l)
