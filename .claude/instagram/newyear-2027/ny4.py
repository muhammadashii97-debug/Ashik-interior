# New Year 2027 story, Forma Studio + FASS Home Furnishing. usage: ny4.py still | at T | A B (frames)
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
R='/tmp/claude-0/s/842192937780/scratchpad/';W,H,S=1080,1920,2;DUR=12
BG=np.array([21,17,14],np.float32);CREAM=np.array([240,231,214],np.float32);GOLD=np.array([222,180,112],np.float32)
ss=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
e=lambda x:float(ss(x))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# ---- room: one clean glass (bars removed), window shortened so sofa and table sit higher
src=np.asarray(Image.open('room_n.png').convert('RGB')).astype(np.float32).copy()
g0=np.random.default_rng(3)
for a,b in((386,421),(660,695)):
    L=cv2.GaussianBlur(src[:,a-14:a-4].mean(1,keepdims=True),(1,9),0);Q=cv2.GaussianBlur(src[:,b+4:b+14].mean(1,keepdims=True),(1,9),0)
    u=np.linspace(0,1,b-a)[None,:,None];src[138:1142,a:b]=(L*(1-u)+Q*u)[138:1142]
u=np.linspace(0,1,40)[:,None,None];src[322:362,266:814]=src[312:318,266:814].mean(0,keepdims=True)*(1-u)+src[366:372,266:814].mean(0,keepdims=True)*u
glass=src[372:520,290:380].mean((0,1))
v=ss((yy[84:150,262:818]-84)/5)*np.clip((818-xx[84:150,262:818])/6,0,1)*np.clip((xx[84:150,262:818]-262)/6,0,1)
src[84:150,262:818]=src[84:150,262:818]*(1-v[...,None])+glass*v[...,None]                 # no top rail
L_=cv2.GaussianBlur(src.max(2),(0,0),1);top=np.zeros(1080)
for c in range(262,818):
    y=1160
    while y>1060 and L_[y,c]>58:y-=1
    top[c]=y
top=np.maximum(top,1134);top[262:330]=np.maximum(top[262:330],1142);top[262:818]=cv2.medianBlur(top[262:818].astype(np.float32)[None],5)[0]
v=np.clip(top[None,:]-yy[:,:]+.5,0,1)*(yy>1060)*(xx>=272)*(xx<808);src=src*(1-v[...,None])+glass*v[...,None]
Z=1.08;A0,A1,A2=40,420,1040;k=.6
y1=(A1-A0)*Z;y2=y1+(A2-A1)*Z*k
Y=np.arange(H,dtype=np.float32);sy=np.where(Y<y1,A0+Y/Z,np.where(Y<y2,A1+(Y-y1)/(Z*k),A2+(Y-y2)/Z)).astype(np.float32)
sx=(540+(np.arange(W)-539.5)/Z).astype(np.float32)
room=cv2.remap(src,np.tile(sx,(H,1)),np.tile(sy[:,None],(1,W)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
lum=room.max(2)
X=lambda x:540+(x-540)*Z
win=((xx>X(266))&(xx<X(814))&(yy>(88-A0)*Z)&(yy<y2+(1150-A2)*Z)).astype(np.float32)*(1-ss((lum-26)/22))
win=cv2.GaussianBlur(cv2.morphologyEx(win,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),1.3)
WM=win[...,None]
room=255*(room/255)**1.12*.9
GL=np.array([15,12,10],np.float32)+ss((yy-420)/520)[...,None]*np.array([17,10,5],np.float32);room=room*(1-WM)+GL*WM
fade=ss((1552-yy)/140)*(1-.25*ss((170-yy)/170));FD=fade[...,None]
TAB=((((xx-540)/(286*Z))**2+((yy-(y2+(1436-A2)*Z))/(72*Z))**2)<1).astype(np.float32);TAB=cv2.GaussianBlur(TAB,(0,0),3)*np.clip(1-(lum-40)/80,0,1)
cand=np.exp(-(((xx-540)/150)**2+((yy-(y2+(1385-A2)*Z))/120)**2))[...,None]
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
T1=layer();ct(T1,372,'Happy New Year',F(FX+'CG-Italic.ttf',92))
P=F('pf_l.ttf',246,700);T2=layer();dd=ImageDraw.Draw(T2);b=dd.textbbox((0,0),'2027',font=P);nw=b[2]-b[0];ny=494*S
dd.text(((W*S-nw)/2-b[0],ny-b[1]),'2027',font=P,fill=255);nb=(ny+b[3]-b[1])/S
T3=layer();f3=F(FX+'CG-Medium.ttf',42);ct(T3,nb+34,'May your home be full of light,',f3);ct(T3,nb+82,'laughter and new beginnings.',f3)
T4=layer();ct(T4,1492,'With warm wishes from',F(FX+'CG-Italic.ttf',36))
t1,t2,t3,t4=map(sm,(T1,T2,T3,T4));print('num',ny/S,nb,nw/S)
# ---- logos (original artwork)
LY,LH=1558,238
fl=np.asarray(Image.open(R+'assets/img/logo.png').convert('RGB')).astype(np.float32);lb=fl[5,5]
def forma():                                          # mark and FORMA from the logo, name line set larger so it reads on a phone
    c=fl[253:756,257:822];a=np.clip(np.abs(c-lb).max(2)/90,0,1);h=round(LH*.845);w=round(565*h/503)
    col=np.where((c[...,2]<120)[...,None],np.array([184,144,91],np.float32),np.array([238,230,214],np.float32))
    A=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);C=cv2.resize(col,(w,h),interpolation=cv2.INTER_AREA);return A,C
fa=np.asarray(Image.open('/root/.claude/uploads/57bb971f-5656-5cd9-b094-5b0fb1d48b18/97e4dbe6-image.png').convert('RGBA')).astype(np.float32)
LA=np.zeros((H,W),np.float32);LC=np.zeros((H,W,3),np.float32)+GOLD
cxF,cxS=336,744
A,C=forma();h,w=A.shape;x0=cxF-round(w*.502);LA[LY:LY+h,x0:x0+w]=A;LC[LY:LY+h,x0:x0+w]=C
N=layer();ct(N,LY+LH-20,'STUDIO · COIMBATORE',F(R+'nm/Mont.ttf',17.5,600),3.2*S,cxF);n=sm(N);LA=np.maximum(LA,n);LC=np.where((n>0)[...,None],np.array([200,158,101],np.float32),LC)
a=np.where(fa[...,3]>110,fa[...,3]/255,0);w=round(981*LH/1280);A=cv2.resize(a.astype(np.float32),(w,LH),interpolation=cv2.INTER_AREA);x0=cxS-w//2;LA[LY:LY+LH,x0:x0+w]=A;LC[LY:LY+LH,x0:x0+w]=np.array([240,191,96],np.float32)
DV=np.exp(-((xx-540)/.9)**2)*ss((yy-LY)/60)*ss((LY+LH-yy)/60)*.55
sh12=np.clip(cv2.GaussianBlur(np.clip(t1+t2,0,1),(0,0),20)*1.5,0,1);sh3=np.clip(cv2.GaussianBlur(t3,(0,0),16)*2.2,0,1)
u=np.clip((yy-ny/S)/(nb-ny/S),0,1)[...,None]
num=np.array([255,247,230],np.float32)*(1-u)+np.array([222,182,118],np.float32)*u
tg=cv2.GaussianBlur(t2,(0,0),15)
# ---- fireworks outside the glass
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
BUR=[(.9,420,205,165,'gold','w'),(1.55,660,190,150,'red','p'),(2.2,540,235,175,'champ','w'),(2.9,390,180,145,'blue','p'),(3.5,690,215,165,'gold','w'),(4.2,500,180,150,'violet','p'),(4.8,400,235,160,'champ','w'),(5.4,670,190,150,'green','p'),(6.0,530,200,175,'gold','w'),(6.7,390,205,145,'red','p'),(7.3,690,195,160,'champ','w'),(8.0,480,185,165,'gold','w'),(8.6,660,225,150,'blue','p'),(9.2,400,200,160,'champ','w'),(9.8,590,180,170,'gold','w'),(10.4,420,225,145,'red','p'),(10.8,690,200,160,'champ','w'),(11.25,530,190,160,'gold','w')]

grn=np.random.default_rng(1).normal(0,1.1,(H,W,1)).astype(np.float32)
SX=np.linspace(0,1,W)
def render(t,still=False,bur=None):
    f,_=fire(t,bur);A1,A2,A3,A4=(1,1,1,1) if still else (e((t-2.3)/.8),e((t-2.6)/.9),e((t-3.3)/.8),e((t-4.1)/.9))
    dim=(1-.82*sh12*max(A1*.6,A2))*(1-.85*sh3*A3)*(1-.55*ss((yy-430)/260)*max(A2,.4))
    f=f.astype(np.float32);col=f[80:800:4,250:830:4].mean((0,1))                     # light the fireworks throw into the room
    breathe=1+.018*np.sin(t*9.1)+.014*np.sin(t*14.7+1)
    r=room*(1+cand*(breathe-1)*6)
    near=(.25+.75*np.exp(-np.abs(xx-540)/330))[...,None]
    r=r*(1+np.minimum(col*3.0,.26)*near*(1-WM))
    rf=cv2.flip(f[90:700],0);rf=cv2.resize(cv2.GaussianBlur(rf,(0,0),4),(W,190));tb=np.zeros((H,W,3),np.float32);yt=int(y2+(1360-1040)*Z);tb[yt:yt+190]=rf
    r+=(1-np.exp(-tb*1.1))*TAB[...,None]*np.array([150,135,115],np.float32)
    o=(1-np.exp(-f*2.3*dim[...,None]));r=r+o*(255-r)*WM+cv2.GaussianBlur(o,(0,0),12)*(1-WM)*np.array([30,24,18],np.float32)
    im=BG*(1-FD)+r*FD
    im+=(tg*A2)[...,None]*np.array([74,50,22],np.float32)*.9
    dk=(.45*np.clip(sh12*A2+sh3*A3,0,1))[...,None];im=im*(1-dk)+BG*dk
    sh=0 if still else np.exp(-((xx/W+yy/H*.35-((t-4.4)/1.5)*1.7+.15)/.07)**2)*(4.3<t<6.3)   # one soft shine across 2027 and the logos
    for m,c,a in((t1,CREAM,A1),(t2,num,A2),(t3,CREAM,A3),(t4,CREAM*.86,A4),(DV,GOLD,A4),(LA,LC,A4)):
        m=(m*a)[...,None]
        if not still and(c is num or c is LC):c=c+(255-c)*(sh*.75)[...,None]
        im=im*(1-m)+c*m
    if not still:im=curtains(im,t)
    return np.clip(im+grn,0,255).astype(np.uint8)
STILL=[(-.45,415,190,170,'gold','w'),(0,668,185,155,'red','p'),(-.2,545,140,150,'champ','w')]
if sys.argv[1]=='still':Image.fromarray(render(.72,True,STILL)).save('Forma-FASS-NewYear-2027.jpg',quality=95,subsampling=0)
elif sys.argv[1]=='at':
    for v in sys.argv[2:]:Image.fromarray(render(float(v))).save(f'at{v}.jpg',quality=92)
else:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'f{a:04d}.mp4'],stdin=subprocess.PIPE)
    for k_ in range(a,b):p.stdin.write(render(k_/30).tobytes())
    p.stdin.close();p.wait()
