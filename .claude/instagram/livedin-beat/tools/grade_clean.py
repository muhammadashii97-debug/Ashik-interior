"""Clean grade v3: true whites, warm wood, crisp contrast, real navy."""
import sys, json, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/842192937780/scratchpad/beat/tools')
import grade as g
g.TARGET.update(neutral_a=0.8, neutral_b=3.2, black=3.0, white=98.5, mid=68.0)
orig=g.transform
def tr(labv,m):
    o=orig(labv,m,look=False,wb_strength=0.95,mid_strength=0.75)
    L,a,b=o[...,0],o[...,1].copy(),o[...,2].copy()
    x=np.clip(L/100,0,1)
    s=x+0.055*np.sin(2*np.pi*(x-0.5))
    s=np.where(s>0.92,0.92+(s-0.92)*0.7,s); s=np.clip(s,0,1)
    C=np.hypot(a,b)
    k=1.10*(1+0.30*g.smooth(C,5,18)*(1-g.smooth(C,30,55)))   # enrich wood tones, leave whites clean
    # tame neon turquoise sleeve + pinks
    teal=(a<-8)*(b<4)*g.smooth(C,14,30); k=k*(1-0.35*teal)
    a*=k; b*=k
    hl=g.smooth(s*100,55,92); b+=1.6*hl; a+=0.3*hl
    return np.stack([100*s,a,b],-1)
g.transform=lambda labv,m,**k: tr(labv,m)
src,cube=sys.argv[1:3]
if src.endswith('.jpg'):
    import cv2; im=cv2.imread(src); fr=[cv2.resize(im,(270,int(270*im.shape[0]/im.shape[1])))]
else: fr=g.sample_frames(src)
m=g.measure(fr); g.write_cube(cube,m); print(src.split('/')[-1],json.dumps({k:round(v,1) for k,v in m.items()}))
