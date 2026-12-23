"""Stabilise a clip to a reference frame (homography chain) and crop a fixed window of the reference."""
import sys, json, subprocess, cv2, numpy as np
sys.path.insert(0, sys.path[0])
from propagate import read_frames, homog
cfg = json.load(open(sys.argv[1]))
frames, fps = read_frames(cfg['src'])
a = int(round(cfg.get('ss', 0)*fps)); b = int(round(cfg.get('to', len(frames)/fps)*fps)); frames = frames[a:b]
ri = int(round(cfg['ref']*fps)) - a
g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
H, W = g[0].shape
excl = np.full((H, W), 255, np.uint8)
for x0, y0, x1, y1 in cfg.get('ignore', []): excl[y0:y1, x0:x1] = 0
Hs = [None]*len(frames); Hs[ri] = np.eye(3)
for step in (1, -1):
    i = ri
    while 0 <= i+step < len(frames):
        j = i+step
        Hd, n = homog(g[i], excl, g[j], None)
        if Hd is None or n < 25: Hd = np.eye(3); print('hold', j, n)
        Hs[j] = Hd @ Hs[i]; i = j
x0, y0, x1, y1 = cfg['crop']; ow, oh = cfg['size']
out = []
for f, Hm in zip(frames, Hs):
    st = cv2.warpPerspective(f, np.linalg.inv(Hm), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    c = cv2.resize(st[y0:y1, x0:x1], (ow, oh), interpolation=cv2.INTER_LANCZOS4)
    out.append(c)
p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{ow}x{oh}','-r',str(fps),'-i','-',
    '-vf', 'unsharp=5:5:0.5,scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','slow',
    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an','-movflags','+faststart',cfg['out']], stdin=subprocess.PIPE)
for o in out: p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); print(cfg['out'], len(out))
