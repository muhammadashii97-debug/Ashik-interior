"""Forma LIVED IN grade: per-clip normalisation (white balance + exposure) + one shared premium look,
baked into a per-clip 3D LUT (.cube) so every frame of a clip gets the identical transform (no flicker)."""
import sys, json, subprocess, cv2, numpy as np

TARGET = dict(neutral_a=0.8, neutral_b=4.0, black=4.0, white=96.0, mid=58.0)

def sample_frames(path, n=9):
    d = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path]))
    fr = []
    for k in range(n):
        t = d*(k+0.5)/n
        raw = subprocess.check_output(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',path,'-frames:v','1','-vf',
              'scale=in_color_matrix=bt709:in_range=tv:out_range=pc,scale=270:-2','-f','rawvideo','-pix_fmt','bgr24','-'])
        info = subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',path]).decode().split(',')
        w, h = int(info[0]), int(info[1]); h2 = int(round(270*h/w/2))*2
        fr.append(np.frombuffer(raw, np.uint8).reshape(h2, 270, 3))
    return fr

def lab(bgr01):  # float BGR 0..1 -> Lab (L 0..100)
    return cv2.cvtColor(bgr01.astype(np.float32), cv2.COLOR_BGR2LAB)
def bgr(labv):
    return np.clip(cv2.cvtColor(labv.astype(np.float32), cv2.COLOR_LAB2BGR), 0, 1)

def measure(frames):
    L = np.concatenate([lab(f.astype(np.float32)/255).reshape(-1,3) for f in frames])
    C = np.hypot(L[:,1], L[:,2])
    neu = (C < 18) & (L[:,0] > 35) & (L[:,0] < 95)
    if neu.sum() < 500: neu = (C < 30) & (L[:,0] > 25)
    return dict(a=float(np.median(L[neu,1])), b=float(np.median(L[neu,2])),
                p1=float(np.percentile(L[:,0], 1)), p50=float(np.percentile(L[:,0], 50)), p99=float(np.percentile(L[:,0], 99.3)))

def smooth(x, e0, e1):
    t = np.clip((x-e0)/(e1-e0), 0, 1); return t*t*(3-2*t)

def transform(labv, m, look=True, wb_strength=0.85, mid_strength=0.6):
    L, a, b = labv[...,0].copy(), labv[...,1].copy(), labv[...,2].copy()
    # --- normalise: white balance (shift neutrals to warm-neutral target, less on saturated colours)
    C = np.hypot(a, b); w = 1 - 0.85*smooth(C, 10, 40)
    a += (TARGET['neutral_a'] - m['a'])*wb_strength*w
    b += (TARGET['neutral_b'] - m['b'])*wb_strength*w
    # --- normalise: levels (black/white points), then move the mid-tone part-way to target
    lo, hi = m['p1'], max(m['p99'], m['p1']+30)
    gain = (TARGET['white']-TARGET['black'])/(hi-lo); gain = float(np.clip(gain, 0.85, 1.35))
    L = TARGET['black'] + (L-lo)*gain
    mid_now = TARGET['black'] + (m['p50']-lo)*gain
    mid_goal = mid_now + (TARGET['mid']-mid_now)*mid_strength
    g = np.log(np.clip(mid_goal/100, 0.05, 0.95))/np.log(np.clip(mid_now/100, 0.05, 0.95))
    L = 100*np.power(np.clip(L/100, 0, 1), g)
    if look:
        # --- premium look: filmic S-curve with highlight roll-off
        x = L/100
        s = x + 0.065*np.sin(2*np.pi*(x-0.5))   # S-curve: deeper shadows, brighter upper mids
        s = np.where(s > 0.86, 0.86 + (s-0.86)*0.62, s)          # roll off highlights
        s = np.where(s < 0.04, 0.04*np.power(np.clip(s/0.04,0,1), 1.25), s)  # rich blacks
        L = 100*np.clip(s, 0, 1)
        # vibrance: lift muted colours more than saturated ones; small global saturation
        C = np.hypot(a, b) + 1e-6
        k = 1.08*(1 + 0.35*(1 - smooth(C, 0, 50)))
        a *= k; b *= k
        # split tone: clean slightly cool shadows, warm highlights (interior-magazine look)
        sh = 1 - smooth(L, 15, 45); hl = smooth(L, 55, 92)
        a += -0.6*sh + 1.2*hl; b += -2.0*sh + 3.5*hl
    return np.stack([L, a, b], -1)

def write_cube(path, m, n=33):
    r = np.linspace(0, 1, n)
    B, G, R = np.meshgrid(r, r, r, indexing='ij')         # R fastest in file order
    rgb = np.stack([R, G, B], -1).reshape(-1, 1, 3)
    out = bgr(transform(lab(rgb[..., ::-1]), m))[..., ::-1].reshape(-1, 3)
    with open(path, 'w') as f:
        f.write(f'TITLE "Forma LIVED IN"\nLUT_3D_SIZE {n}\n')
        for v in out: f.write(f'{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')

if __name__ == '__main__':
    src, cube = sys.argv[1], sys.argv[2]
    m = measure(sample_frames(src))
    if len(sys.argv) > 3: m.update(json.loads(sys.argv[3]))
    write_cube(cube, m); print(json.dumps({k: round(v, 1) for k, v in m.items()}))
