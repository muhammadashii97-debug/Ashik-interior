# New Year 2027 story, Forma Studio + FASS, room with Forma furniture and FASS curtains. usage: ny5.py still | at T.. | A B (frames)
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
R='/tmp/claude-0/s/842192937780/scratchpad/';W,H,S=1080,1920,2
BG=np.array([21,17,14],np.float32);CREAM=np.array([240,231,214],np.float32);GOLD=np.array([222,180,112],np.float32)
ss=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
e=lambda x:float(ss(x))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);Y=np.arange(H,dtype=np.float32)
# room, full width, melts into the black at top and bottom
SC=.59;RX=14;RY=776
ph=np.asarray(Image.open('room_c.png').convert('RGB').resize((round(1920*SC),round(1440*SC)),Image.LANCZOS)).astype(np.float32)[:,round(RX*SC):][:,:W]
RH=ph.shape[0];rm=np.zeros((H,W,3),np.float32);rm[RY:RY+RH]=ph[:H-RY]
P_=lambda x,y:((x-RX)*SC,y*SC+RY)
rm=255*(rm/255)**1.06*.97;lum=rm.max(2)
k=np.clip(cv2.GaussianBlur(lum,(0,0),14)/255,0,1)
RA=(ss((yy-RY-8)/255*(1+.25*k))**1.1*ss((1540-yy)/150))[...,None]
amb=np.exp(-((yy-1130)/330)**2)
pl=np.zeros((H,W),np.uint8);cv2.fillPoly(pl,[np.array([P_(142,90),P_(288,190),P_(285,722),P_(150,758)],np.int32)],255)
SHEER=cv2.GaussianBlur(pl.astype(np.float32)/255,(0,0),2.5)[...,None]          # thin curtain: glows with the fireworks outside
cx_,cy_=P_(914,880);cand=np.exp(-(((xx-cx_)/90)**2+((yy-cy_)/60)**2))[...,None]
# ---- curtains that open
CU=np.asarray(Image.open('curt.png').convert('RGB')).astype(np.float32)
CU=CU*np.array([1.04,.86,.66],np.float32)*(.62+.38*np.exp(-((yy-560)/620)**2)[...,None])*(.72+.28*np.exp(-((xx-540)/420)**2)[...,None])
def curtains(im,t):
    p=(t-.45)/2.1
    if p>=1.12:return im
    lag=ss(np.arange(H)/H)*.10
    q=ss(np.clip(p-lag,0,1))                         # bottom follows a little later
    edge=(540-560*q)+np.sin(Y/H*3.0+t*3.2)*9*np.sin(np.pi*q)
    sc=1-.66*ss(q*1.15)
    d=edge[:,None]-xx                                 # distance from the leading edge, left panel
    d2=xx-(W-1-edge)[:,None]
    mx=np.where(xx<540,539.5-d/sc[:,None],540.5+d2/sc[:,None]).astype(np.float32)
    c=cv2.remap(CU,mx,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    c*=(1-.28*np.sin(np.pi*np.clip(q,0,1)))[:,None,None]*(.55+.45*ss(t/.45+.35))
    D=np.where(xx<540,d,d2)
    m=np.clip(D+.5,0,1)[...,None]
    sh=np.exp(-np.clip(-D,0,None)/46)*.75*min(1,q.max()*6+.2)
    im=im*(1-sh[...,None]*(1-m))
    hem=np.exp(-np.clip(D,0,None)/16)[...,None]*30*min(1,float(q.max())*5)
    return im*(1-m)+(c+hem*np.array([1,.8,.5],np.float32))*m
# ---- text
def layer():return Image.new('L',(W*S,H*S),0)
def ct(L,y,s,f,tr=0,cx=540):
    dd=ImageDraw.Draw(L);x=cx*S-(sum(f.getlength(c) for c in s)+tr*(len(s)-1))/2
    if not tr:dd.text((cx*S-f.getlength(s)/2,y*S),s,font=f,fill=255);return
    for c in s:dd.text((x,y*S),c,font=f,fill=255);x+=f.getlength(c)+tr
def F(p,s,w=None):
    f=ImageFont.truetype(p,round(s*S))
    if w:f.set_variation_by_axes([w])
    return f
FX=R+'xmas/fonts/';sm=lambda L:np.asarray(L.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
T1=layer();ct(T1,306,'Happy New Year',F(FX+'CG-Italic.ttf',122))
P=F('pf_l.ttf',350,700);T2=layer();dd=ImageDraw.Draw(T2);b=dd.textbbox((0,0),'2027',font=P);nw=b[2]-b[0];ny=462*S
dd.text(((W*S-nw)/2-b[0],ny-b[1]),'2027',font=P,fill=255);nb=(ny+b[3]-b[1])/S
T3=layer();f3=F(FX+'CG-Medium.ttf',45);ct(T3,nb+30,'May your home be full of light,',f3);ct(T3,nb+80,'laughter and new beginnings.',f3)
T4=layer();ct(T4,1488,'With warm wishes from',F(FX+'CG-Italic.ttf',36))
t1,t2,t3,t4=map(sm,(T1,T2,T3,T4));print('num',ny/S,nb,nw/S)
# ---- logos (original artwork)
LY,LH=1556,238
fl=np.asarray(Image.open(R+'assets/img/logo.png').convert('RGB')).astype(np.float32);lb=fl[5,5]
def forma():
    c=fl[253:756,257:822];a=np.clip(np.abs(c-lb).max(2)/90,0,1);h=round(LH*.83);w=round(565*h/503)
    col=np.where((c[...,2]<120)[...,None],np.array([184,144,91],np.float32),np.array([238,230,214],np.float32))
    return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),cv2.resize(col,(w,h),interpolation=cv2.INTER_AREA)
fa=np.asarray(Image.open('/root/.claude/uploads/57bb971f-5656-5cd9-b094-5b0fb1d48b18/97e4dbe6-image.png').convert('RGBA')).astype(np.float32)
LA=np.zeros((H,W),np.float32);LC=np.zeros((H,W,3),np.float32)+GOLD
cxF,cxS=336,744
A,C=forma();h,w=A.shape;x0=cxF-round(w*.502);LA[LY:LY+h,x0:x0+w]=A;LC[LY:LY+h,x0:x0+w]=C
fx_=np.flatnonzero(A[int(h*.9):].max(0)>.5);fw_=(fx_[-1]-fx_[0]+1)*S;fc=x0+(fx_[0]+fx_[-1]+1)/2      # STUDIO is set to the width of FORMA
Nf=F(R+'nm/Mont.ttf',25,600);tr=(fw_-sum(Nf.getlength(c) for c in 'STUDIO'))/5
N=layer();ct(N,LY+LH-25,'STUDIO',Nf,tr,fc);n=sm(N);LA=np.maximum(LA,n);LC=np.where((n>0)[...,None],np.array([206,163,104],np.float32),LC)
a=np.where(fa[...,3]>110,fa[...,3]/255,0);w=round(981*LH/1280);A=cv2.resize(a.astype(np.float32),(w,LH),interpolation=cv2.INTER_AREA);x0=cxS-w//2;LA[LY:LY+LH,x0:x0+w]=A;LC[LY:LY+LH,x0:x0+w]=np.array([240,191,96],np.float32)
DV=np.exp(-((xx-540)/.9)**2)*ss((yy-LY)/60)*ss((LY+LH-yy)/60)*.55
sh12=np.clip(cv2.GaussianBlur(np.clip(t1+t2,0,1),(0,0),24)*1.5,0,1);sh3=np.clip(cv2.GaussianBlur(t3,(0,0),18)*2.2,0,1)
u=np.clip((yy-ny/S)/(nb-ny/S),0,1)[...,None]
num=np.array([255,247,230],np.float32)*(1-u)+np.array([218,178,114],np.float32)*u
tg=cv2.GaussianBlur(t2,(0,0),16)
PAL={'gold':((255,122,30),(255,205,120)),'champ':((255,160,80),(255,230,190)),'red':((255,58,44),(255,190,130)),'blue':((70,130,255),(205,225,255)),'green':((70,225,120),(225,255,205)),'violet':((180,84,255),(240,205,255))}
def mk(i,ty):
    g=np.random.default_rng(50+i);n=260 if ty=='w' else 330;z=g.uniform(-1,1,n);t=g.uniform(0,2*np.pi,n);q=np.sqrt(1-z*z)
    sp=g.normal(1,.05 if ty=='p' else .11,n)
    return np.stack([q*np.cos(t),z],1)*sp[:,None],g.random(n),g.uniform(.65,1.15,n)
MK={}
def splat(buf,x,y,c):
    m=(x>1)&(x<W-2)&(y>1)&(y<H-2);x,y,c=x[m],y[m],c[m];xi=x.astype(int);yi=y.astype(int);fx,fy=x-xi,y-yi
    for dx,dy,w in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
        k=(yi+dy)*W+xi+dx
        for q in range(3):buf[...,q]+=np.bincount(k,c[:,q]*w,W*H).reshape(H,W)
def fire(t,bur=None):
    L=np.zeros((H,W,3),np.float64);smoke=np.zeros((H//8,W//8,3),np.float32);flash=0
    sy,sx=np.mgrid[0:H//8,0:W//8].astype(np.float32)*8
    for i,(t0,cx,cy,rad,pc,ty) in enumerate(bur or BUR):
        v=t-t0;c0,c1=[np.array(c,float)/255 for c in PAL[pc]];life=3.0 if ty=='w' else 2.1
        if -.6<v<0:
            k=(v+.6)/.6;j=np.arange(60);kk=np.clip(k-j*.004,0,1);g=np.random.default_rng(int(t*30)+i)
            y=960+(cy-960)*(1-(1-kk)**2);x=cx+np.sin(kk*5+i)*7+g.normal(0,1,60)*(j/40)
            splat(L,x,y,(np.exp(-j/18)*1.1)[:,None]*np.array([1,.72,.4]))
        if 0<=v<life:
            if (i,ty) not in MK:MK[(i,ty)]=mk(i,ty)
            D,rn,lf=MK[(i,ty)];kd=2.9 if ty=='w' else 2.5;gv=30 if ty=='w' else 20
            TL=(.85 if ty=='w' else .26)*min(1,.25+v);N=64 if ty=='w' else 26
            ag=np.linspace(0,1,N)**1.3*TL;s=np.clip(v-ag,0,None)[None]      # n x N
            ex=rad*(1-np.exp(-kd*s));x=cx+ex*D[:,:1];y=cy+ex*D[:,1:]+gv*s*s+ag[None]**2*26
            fade=np.clip(1-v/(life*lf),0,1)[:,None]**1.1
            fl=.55+.45*np.sin(v*31+rn[:,None]*60+ag[None]*(70 if ty=='w' else 10))
            tail=np.exp(-ag/(TL*.42))[None]*(1/(N/26))*np.where(s>0,1,0)
            I=fade*tail*fl*(1.5 if ty=='w' else 1.5)
            mix=np.clip(ag/TL*2.2+v*.35,0,1)[None,:,None];C=(c1*(1-mix)+c0*mix)*I[...,None]
            splat(L,x.ravel(),y.ravel(),np.broadcast_to(C,x.shape+(3,)).reshape(-1,3))
            hd=(fade[:,0]*(1.7 if v<1.1 else 1.9*(np.sin(v*37+rn*90)>.35)))[:,None]*(c1*.75+.25)   # heads, twinkle at the end
            splat(L,x[:,0],y[:,0],hd)
            env=np.exp(-v*1.5);r2=((sx-cx)**2+(sy-cy)**2)
            smoke+=(np.exp(-r2/(2*(rad*.62)**2))*env*.085)[...,None]*(c0*.6+c1*.4).astype(np.float32)
            if v<.1:smoke+=(np.exp(-r2/(2*30**2))*(1-v/.1)*1.6)[...,None]*c1.astype(np.float32)
            flash+=np.exp(-v*5)*.5
    L=L.astype(np.float32);core=cv2.GaussianBlur(L,(0,0),.85)*2.1
    s=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA)*4
    gl=cv2.resize(cv2.GaussianBlur(s,(0,0),1.6)*.55+cv2.GaussianBlur(s,(0,0),7)*.35+cv2.GaussianBlur(s,(0,0),24)*.22,(W,H),interpolation=cv2.INTER_LINEAR)
    return core+gl+cv2.resize(smoke,(W,H),interpolation=cv2.INTER_CUBIC),flash
BUR=[(.9,300,165,190,'gold','w'),(1.5,790,175,180,'red','p'),(2.2,545,140,185,'champ','w'),(2.9,215,185,170,'blue','p'),(3.5,840,150,190,'gold','w'),(4.2,480,165,175,'violet','p'),(4.8,210,150,180,'champ','w'),(5.4,800,185,175,'green','p'),(6.0,530,140,190,'gold','w'),(6.7,240,180,170,'red','p'),(7.3,850,155,185,'champ','w'),(8.0,420,150,190,'gold','w'),(8.6,760,180,175,'blue','p'),(9.2,230,150,180,'champ','w'),(9.8,600,140,190,'gold','w'),(10.4,270,175,170,'red','p'),(10.8,830,155,185,'champ','w'),(11.25,530,150,185,'gold','w')]

TV=cv2.getPerspectiveTransform(np.float32([[1080,0],[0,0],[0,430],[1080,430]]),np.float32([P_(1376,356),P_(1661,240),P_(1661,700),P_(1376,653)]))
grn=np.random.default_rng(1).normal(0,1.1,(H,W,1)).astype(np.float32)
def render(t,still=False,bur=None):
    f,_=fire(t,bur);f=f.astype(np.float32)
    a1,a2,a3,a4=(1,1,1,1) if still else (e((t-2.2)/.8),e((t-2.5)/.9),e((t-3.2)/.8),e((t-4.0)/.9))
    dim=(1-.8*sh12*max(a1*.6,a2))*(1-.85*sh3*a3)*np.clip((900-yy)/160,0,1)
    im=BG+(1-np.exp(-f*2.3*dim[...,None]))*(255-BG)
    col=f[20:460:4,::4].mean((0,1))
    room=rm*(1+np.minimum(col*3,.14))*(1+cand*(.02*np.sin(t*9.1)+.016*np.sin(t*14.7+1))*5)
    room+=SHEER*(1-np.exp(-col*9))*np.array([105,95,90],np.float32)
    refl=cv2.warpPerspective(cv2.GaussianBlur(f[:430],(0,0),2.2),TV,(W,H),flags=cv2.INTER_AREA)
    room+=(1-np.exp(-refl*1.5))*np.array([125,116,104],np.float32)
    im+=amb[...,None]*np.array([30,17,7],np.float32)*(1-RA);im=im*(1-RA)+room*RA
    dk=(.55*sh3*a3)[...,None];im=im*(1-dk)+BG*dk
    im+=(tg*a2)[...,None]*np.array([72,49,22],np.float32)*.9
    sh=0 if still else np.exp(-((xx/W+yy/H*.35-((t-4.4)/1.5)*1.7+.15)/.07)**2)*(4.3<t<6.3)
    for m,c,a in((t1,CREAM,a1),(t2,num,a2),(t3,CREAM,a3),(t4,CREAM*.86,a4),(DV,GOLD,a4),(LA,LC,a4)):
        m=(m*a)[...,None]
        if not still and(c is num or c is LC):c=c+(255-c)*(sh*.75)[...,None]
        im=im*(1-m)+c*m
    if not still:im=curtains(im,t)
    return np.clip(im+grn,0,255).astype(np.uint8)
STILL=[(-.35,262,160,190,'gold','w'),(0,835,170,180,'red','p'),(-.15,560,120,165,'champ','w')]
OUT='Forma-FASS-NewYear-2027-v2'
if sys.argv[1]=='still':Image.fromarray(render(.72,True,STILL)).save(OUT+'.jpg',quality=95,subsampling=0)
elif sys.argv[1]=='at':
    for v in sys.argv[2:]:Image.fromarray(render(float(v))).save(f'at{v}.jpg',quality=92)
else:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'g{a:04d}.mp4'],stdin=subprocess.PIPE)
    for k_ in range(a,b):p.stdin.write(render(k_/30).tobytes())
    p.stdin.close();p.wait()
