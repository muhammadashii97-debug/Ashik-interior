"""Forma LUXE grade: same per-clip normalisation as grade.py, but a high-key, soft, creamy, muted look
(luxury interior-film style): lifted blacks, bright airy mids, gentle contrast, low saturation, cream highlights."""
import sys, json, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/842192937780/scratchpad/tools')
import grade as g
g.TARGET.update(neutral_a=1.0, neutral_b=5.5, black=8.0, white=98.0, mid=70.0)
_orig = g.transform
def transform(labv, m, look=True, wb_strength=0.9, mid_strength=0.8):
    out = _orig(labv, m, look=False, wb_strength=wb_strength, mid_strength=mid_strength)
    L, a, b = out[...,0], out[...,1], out[...,2]
    x = np.clip(L/100, 0, 1)
    s = x + 0.04*np.sin(2*np.pi*(x-0.5))                  # very gentle contrast
    s = np.where(s > 0.90, 0.90 + (s-0.90)*0.55, s)          # soft highlight roll-off (no clipping)
    s = 0.05 + s*0.945                                       # lifted, milky blacks
    L = 100*np.clip(s, 0, 1)
    C = np.hypot(a, b) + 1e-6
    k = 0.80*(1 + 0.18*(1 - g.smooth(C, 0, 45)))             # muted colour
    a = a*k; b = b*k
    blue = (b < -2).astype(np.float32)*g.smooth(-b, 2, 12)
    a = a*(1-0.55*blue); b = b*(1-0.45*blue)                 # calm the blues (navy wall) without turning lilac
    hl = g.smooth(L, 55, 95); sh = 1 - g.smooth(L, 15, 50)
    a += 0.8*hl + 0.6*sh; b += 3.2*hl + 1.8*sh               # cream highlights, warm soft shadows
    return np.stack([L, a, b], -1)
g.transform = transform
if __name__ == '__main__':
    src, cube = sys.argv[1], sys.argv[2]
    m = g.measure(g.sample_frames(src)); g.write_cube(cube, m); print(json.dumps({k: round(v,1) for k,v in m.items()}))
