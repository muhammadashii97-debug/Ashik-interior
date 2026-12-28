"""LIVED IN beat cut: per-frame compositor. 1 beat = 14 frames @30 fps."""
import sys, subprocess, numpy as np, cv2
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
S='/tmp/claude-0/s/842192937780/scratchpad'; M=S+'/beat/m/'; W,H=1080,1920; BF=14; NB=54; cv2.setNumThreads(1)
DJI={'K1','K2','K2b','K3','K4','K5','K6','K7','K8','K11','K12'}; F60=60000/1001
WARM={'K1':(1.0,6.0),'K2':(1.0,6.0),'K2b':(1.0,6.0),'K3':(1.0,4.2),'K4':(.6,5),'K7':(2.2,5),'K8':(1.6,5),'K6':(0,1.6),'K11':(-1.2,1.5),'K5':(0,1.5),'K10':(0,1.5),'K9':(.4,2),'B1':(.3,1.8),'B3':(.4,2.4),'L1':(.4,1.6),'H07':(.3,2.5),'H04':(0,1),'H05':(0,1)}
PH={'H04':'H04-storage-bed-open.png','H05':'H05-storage-bed-angle2.png','H07':'H07-wardrobe-inside.png'}
# start, end (beats), src, [(u, src_time)...], zoom a->b, y-position a->b (0 top .. 1 bottom), entry transition
SH=[(0,2,'K12',[(0,.05),(1,.95)],1.06,1.0,.5,.5,None),
 (2,4,'K11',[(0,1.5),(1,3.0)],1.0,1.06,.5,.5,'whipL'),
 (4,8,'K1',[(0,1.62),(.25,1.95),(1,2.98)],1.0,1.05,.55,.5,None),
 (8,12,'K3',[(0,.82),(.24,1.62),(.4,1.8),(1,2.5)],1.0,1.10,.5,.5,'zoom'),
 (12,14,'K2',[(0,.95),(.55,1.95),(1,2.35)],1.04,1.10,.62,.66,'whipU'),
 (14,16,'K6',[(0,.36),(.5,1.2),(1,1.55)],1.0,1.07,.6,.7,None),
 (16,20,'TRIP',None,1,1,0,0,'whipL'),
 (20,22,'K10',[(0,1.75),(1,3.05)],1.08,1.0,.3,.3,'zoom'),
 (22,24,'K5',[(0,.55),(1,2.45)],1.0,1.05,.45,.45,None),
 (24,25,'L4',[(0,0.0),(1,.45)],1.0,1.05,.4,.4,'whipL'),
 (25,26,'L3',[(0,.35),(1,.85)],1.02,1.06,.4,.4,None),
 (26,28,'L2',[(0,.3),(1,1.2)],1.0,1.08,.4,.4,None),
 (28,30,'L1',[(0,1.8),(1,2.9)],1.0,1.05,.5,.5,'whipL'),
 (30,32,'B1',[(0,.3),(1,2.0)],1.0,1.08,.5,.5,None),
 (32,34,'H04',None,1.0,1.10,.55,.6,'zoom'),
 (34,35,'H05',None,1.04,1.10,.5,.5,None),
 (35,36,'B3',[(0,.3),(1,.8)],1.0,1.04,.4,.4,None),
 (36,38,'H07',None,1.0,1.10,.45,.5,'slide'),
 (38,40,'K11',[(0,4.7),(1,6.3)],1.0,1.05,.5,.5,'whipL'),
 (40,40.5,'K3',[(0,1.05),(1,1.5)],1.1,1.14,.5,.5,None),(40.5,41,'K6',[(0,.65),(1,1.1)],1.05,1.08,.7,.7,None),
 (41,41.5,'K2',[(0,1.2),(1,1.7)],1.1,1.14,.62,.62,None),(41.5,42,'K9',[(0,.0),(1,.3)],1.15,1.2,.62,.62,None),
 (42,42.5,'K4',[(0,2.95),(1,3.5)],1.12,1.16,.42,.42,None),(42.5,43,'L3',[(0,.5),(1,.75)],1.06,1.1,.4,.4,None),
 (43,43.5,'H04',None,1.05,1.1,.55,.55,None),(43.5,44,'K3',[(0,2.2),(1,2.5)],1.25,1.32,.52,.52,None),
 (44,48,'K2b',[(0,0.0),(.92,1.92),(1,1.95)],1.0,1.05,.5,.5,'whipU'),
 (48,54,'K2b',[(0,1.95),(1,1.95)],1.05,1.22,.5,.45,None)]
_c={}
def master(c):
    if c in _c: return _c[c]
    if c in PH:
        im=cv2.imread(M+PH[c]); k=W/im.shape[1]; k=max(k,H/im.shape[0]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4); fr=[im]; fps=1
    else:
        ts=[t for s in SH if s[2]==c for _,t in s[3]]; 
        if c in('K7','K8','K4'): ts+={'K7':[0,1.45],'K8':[1.3,2.9],'K4':[2.8,4.2]}[c]
        a,b=max(0,min(ts)-.06),max(ts)+.1; p=M+c+'.mp4'
        w,h,r=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',p]).decode().strip().split(',')
        w,h=int(w),int(h); n,d=map(int,r.split('/')); fps=n/d; i0=int(a*fps)
        raw=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-vf',f'select=between(n\\,{i0}\\,{int(b*fps)}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'])
        fr=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3); _c[c]=(fr,fps,i0); return _c[c]
    _c[c]=(fr,fps,0); return _c[c]
def at(c,t,dt):   # source frame at time t with shutter blending when sped up
    fr,fps,i0=master(c); L=len(fr)
    if c in PH: return fr[0]
    x=t*fps-i0; sp=abs(dt)*fps; n=int(np.clip(round(sp*.6),1,5)); 
    ids=[int(np.clip(round(x+k),0,L-1)) for k in range(n)]
    if n==1:
        f=x-np.floor(x); return fr[ids[0]]
    return np.mean([fr[i].astype(np.float32) for i in ids],0).astype(np.uint8)
def interp(kf,u):
    us=[k[0] for k in kf]; ts=[k[1] for k in kf]
    from scipy.interpolate import PchipInterpolator
    return float(PchipInterpolator(us,ts)(u))
def cam(im,z,y,dx=0,dy=0,ow=W,oh=H):
    h,w=im.shape[:2]; k=max(ow/w,oh/h)*z; sx=(w*k-ow)/2; sy=(h*k-oh)*y
    return cv2.warpAffine(im,np.float32([[k,0,-sx+dx],[0,k,-sy+dy]]),(ow,oh),flags=cv2.INTER_CUBIC if k>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)
GAM={'K1':1.42,'K2':1.34,'K2b':1.42,'K3':1.24,'K4':1.16,'K7':1.15,'K8':1.2,'K5':1.08,'K11':1.08,'H07':1.12,'B3':1.12,'L2':1.05}
_g={c:np.clip(255*(np.arange(256)/255)**g*1.015,0,255).astype(np.uint8) for c,g in GAM.items()}
def warm(im,c):
    if c in _g: im=cv2.LUT(im,_g[c])
    if c not in WARM: return im
    a,b=WARM[c]; l=im.astype(np.float32); # cheap linear approx of a/b shift, protects darks
    lum=l.mean(2,keepdims=True)/255; g=np.array([-b*1.55,-a*.75,a*1.5+b*.25],np.float32); return np.clip(l+g*np.sqrt(lum),0,255).astype(np.uint8)
def dblur(im,n,vert):
    n=int(n)|1; return im if n<3 else cv2.blur(im,(1,n) if vert else (n,1))
ease=lambda u:1-(1-u)**3
def upright(c,t,dt): return cv2.rotate(at(c,t,dt),cv2.ROTATE_90_COUNTERCLOCKWISE)
def trip(f):
    pv=raw(5,16*BF-1); out=(cam(pv[0],pv[1],pv[2]).astype(np.float32)*.55).astype(np.uint8); out=cv2.GaussianBlur(out,(0,0),10); g=10; bh=(H-g)//2; sp=.5/30
    for i,(c,t0,rate,st,x0) in enumerate([('K7',.0,.40,0,690),('K8',1.42,.62,BF,470)]):
        k=f-st
        if k<0: continue
        t=min(t0+k/30*rate*(1.6 if k<14 else 1)+(0 if k<14 else 14/30*rate*.6),{'K7':1.42,'K8':2.85}[c])
        im=upright(c,t,sp)[60:1040,x0:x0+1110]; b=cam(warm(im,c),1.0+.05*min(1,k/50),.5,oh=bh)
        u=ease(min(1,k/6)); dx=int((1-u)*W*(1 if i%2==0 else -1))
        if k<6: b=dblur(b,90*(1-u)+1,False)
        y=i*(bh+g); xs=max(0,dx); xe=min(W,W+dx); out[y:y+bh,xs:xe]=b[:,xs-dx:xe-dx]
        if xe-xs==W and i==1: out[bh:bh+g]=(235,240,245)
    return out
FNT=lambda n,s: ImageFont.truetype(n,s)
def fonts():
    import glob; fs=glob.glob(S+'/fonts/*.ttf')+glob.glob(S+'/xmas/fonts/*.ttf'); return fs
MONT=S+'/xmas/fonts/Mont-Semi.ttf'; CGI=S+'/xmas/fonts/CG-Italic.ttf'; CGM=S+'/xmas/fonts/CG-Medium.ttf'
yy=np.arange(H,dtype=np.float32)[:,None,None]; VIG=np.exp(-((yy-880)/420)**2)*1.0+.25; BAND=np.exp(-((yy-1450)/170)**2)
def font(sz,wt):
    f=ImageFont.truetype(MONT,sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
def text(im,s,y,sz,wt,track,al,dy=0,col=(255,255,255),fp=None,shadow=.95):
    if al<=0: return im
    f=ImageFont.truetype(fp,sz) if fp else font(sz,wt); ws=[f.getlength(c) for c in s]; tw=sum(ws)+track*(len(s)-1); x=(W-tw)/2
    m=Image.new('L',(W,sz*2)); d=ImageDraw.Draw(m)
    for c,w in zip(s,ws): d.text((x,sz*.3),c,font=f,fill=255); x+=w+track
    y0=int(y-sz*.8+dy); m=np.asarray(m,np.float32)/255; reg=im[y0:y0+sz*2].astype(np.float32)
    sh=np.clip(cv2.GaussianBlur(m,(0,0),sz*.30)*2.4,0,1)*shadow*al; reg*=1-sh[...,None]
    a=(m*al)[...,None]; reg=reg*(1-a)+np.array(col[::-1],np.float32)*a; im[y0:y0+sz*2]=np.clip(reg,0,255); return im
TX=[(8,12,'PANTRY'),(12,14,'APPLIANCES'),(14,16,'DRAWERS'),(20,22,'LOFT'),(24,28,'TV WALL'),(28,30,'BOOKSHELF'),(30,32,'BEDROOM'),(32,35,'BED STORAGE'),(36,38,'WARDROBE'),(16.4,20,'PLATES & GLASSES')]
def raw(si,f):   # frame f (may run past the ends for transitions)
    a,b,c,kf,z0,z1,y0,y1,_=SH[si]; n=(b-a)*BF; k=f-a*BF; u=np.clip(k/max(1,n-1),0,1)
    if c=='TRIP': return trip(int(k))
    if kf: t=interp(kf,u); dt=(interp(kf,min(1,u+1/n))-interp(kf,max(0,u-1/n)))/2
    else: t=dt=0
    uz=ease(u) if c in PH else u; return warm(at(c,t,dt),c),z0+(z1-z0)*uz,y0+(y1-y0)*uz
def frame(f):
    beat=f/BF; si=[i for i,s in enumerate(SH) if s[0]<=beat+1e-6][-1]; a,b,c,*_r=SH[si]; tr=SH[si][8]; ntr=SH[si+1][8] if si+1<len(SH) else None
    k=f-round(a*BF); left=round(b*BF)-f
    r=raw(si,f); zz=1; dx=dy=0; bl=0; vert=False; rad=0
    drop=8<=beat<24 or 32<=beat<44
    if drop and c!='TRIP': zz*=1+.028*np.exp(-(f%BF)/3.0)
    if tr in('whipL','whipU') and k<5: p=(1-k/5)**2; vert=tr=='whipU'; bl=260*p; (dx,dy)=((W*.2*p,0) if not vert else (0,H*.12*p))
    if ntr in('whipL','whipU') and left<=4: p=((5-left)/5)**2; vert=ntr=='whipU'; bl=260*p; (dx,dy)=((-W*.2*p,0) if not vert else (0,-H*.12*p))
    if tr=='zoom' and k<6: p=(1-k/6)**2; zz*=1+.35*p; rad=.10*p
    if ntr=='zoom' and left<=4: p=((5-left)/5)**2; zz*=1+.55*p; rad=.12*p
    if c=='TRIP':
        im=r
        if zz!=1 or dx or dy: im=cam(im,zz,.5,dx,dy)
    else: im=cam(r[0],r[1]*zz,r[2],dx,dy)
    if tr=='slide' and k<9:     # wardrobe door slides open
        p=ease((k+1)/9); prev=raw(si-1,f); pv=cam(prev[0],prev[1],prev[2]); x=int(W*(1-p)); im=im.copy(); 
        if x>0: im[:,:x]=pv[:,W-x:]; im[:,x:x+8]=(im[:,x:x+8]*.4).astype(np.uint8)
    if bl>2: im=dblur(im,bl,vert)
    if rad>.004: im=np.mean([cam(im,1+rad*j/6,.5).astype(np.float32) for j in range(7)],0).astype(np.uint8)
    im=im.astype(np.float32)
    for fb in(8,20,32):         # flash on the drops
        q=f-fb*BF
        if 0<=q<6: im+= (255-im)*(.75 if fb!=20 else .35)*(1-q/6)**2
    im=np.clip(im,0,255).astype(np.uint8)
    # hook lines
    def pop(b0,b1,s,y,sz,wt,tk,fp=None):
        nonlocal im
        p=(f-b0*BF); q=b1*BF-f
        if p>=0 and q>0: e=min(1,(p+1)/4); im=text(im,s,y,sz,wt,tk,min(e,q/3),dy=int(26*(1-ease(e))),fp=fp)
    if beat<8: im=(im*(1-.30*VIG*min(1,(8*BF-f)/6))).astype(np.uint8)

    pop(-1,3.8,'Looks simple.',900,160,500,0,CGM)
    pop(4.4,7.7,'Now open it.',900,160,500,0,CGM)
    for b0,b1,s in TX: pop(b0+.15,b1,s,1450,62,600,14)
    if beat>=46.5:
        p=np.clip((f-46.5*BF)/(2.5*BF),0,1); im=(im*(1-.62*p)).astype(np.uint8)
    pop(48,99,'Lived In',800,230,500,0,CGI)
    if beat>=49:
        e=min(1,(f-49*BF)/8); w=int(130*ease(e)); im[1010:1013,W//2-w:W//2+w]=(90,144,184)
        im=text(im,'FORMA STUDIO',1095,58,600,16,min(1,(f-49*BF)/8)); im=text(im,'formastudio.site',1190,44,400,3,min(1,max(0,(f-50*BF)/8)),col=(232,205,160))
    return im
def job(r): 
    o=f'{S}/beat/seg/{r[0]:04d}.mkv'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','8','-preset','veryfast','-g','14',o],stdin=subprocess.PIPE)
    for f in range(*r): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); return o
if __name__=='__main__':
    if sys.argv[1]=='still':
        for f in sys.argv[2:]: cv2.imwrite(f'{S}/beat/st_{int(f):04d}.jpg',cv2.resize(frame(int(f)),(360,640),interpolation=cv2.INTER_AREA))
    else:
        import os; os.makedirs(S+'/beat/seg',exist_ok=True); N=NB*BF; step=42
        with Pool(3,maxtasksperchild=1) as p: segs=p.map(job,[(a,min(N,a+step)) for a in range(0,N,step)],chunksize=1)
        open(S+'/beat/segs.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
