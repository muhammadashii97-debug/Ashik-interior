import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
R='/tmp/claude-0/s/842192937780/scratchpad/';W,H,S=1080,1920,2
BG=np.array([21,17,14],np.float32);CREAM=np.array([240,231,214],np.float32);GOLD=np.array([214,172,108],np.float32)
e=lambda x:float(np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# room photo, full width, soft edges into black
SC=.72;RY=930;X0=int(355*SC);src=Image.open(R+'nm/room2.png').convert('RGB').resize((round(1920*SC),round(1080*SC)),Image.LANCZOS)
ph=np.asarray(src).astype(np.float32)[:,X0:X0+W];RH=ph.shape[0];print('room',ph.shape,RY,RY+RH)
rm=np.zeros((H,W,3),np.float32);rm[RY:RY+RH]=ph
ss=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
# the ceiling melts up into the night, the floor melts down; lights hold a little longer than dark areas
up=(yy-RY-6)/430;dn=(RY+RH-6-yy)/300
k=np.clip(cv2.GaussianBlur(rm.max(2),(0,0),14)/255,0,1)
a=ss(up*(1+.25*k))**1.05*ss(dn)
RA=a[...,None]
amb=np.exp(-((yy-1230)/330)**2)*(.75+.25*np.exp(-((xx-560)/520)**2))
lum=rm.max(2)
led=np.clip((lum-150)/90,0,1)*(rm[...,0]>rm[...,2]*1.25);led=cv2.GaussianBlur(led,(0,0),1.2)*1
ledg=cv2.GaussianBlur(led,(0,0),38)
# text
def layer():return Image.new('L',(W*S,H*S),0)
def ct(L,y,s,f,tr=0):
    dd=ImageDraw.Draw(L)
    if not tr:dd.text(((W*S-f.getlength(s))/2,y*S),s,font=f,fill=255);return
    x=(W*S-sum(f.getlength(c) for c in s)-tr*(len(s)-1))/2
    for c in s:dd.text((x,y*S),c,font=f,fill=255);x+=f.getlength(c)+tr
def F(p,s,w=None):
    f=ImageFont.truetype(p,round(s*S))
    if w:f.set_variation_by_axes([w])
    return f
X=R+'xmas/fonts/';sm=lambda L:np.asarray(L.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
T1=layer();ct(T1,412,'Happy New Year',F(X+'CG-Italic.ttf',126))
P=F('pf_l.ttf',360,700);T2=layer();dd=ImageDraw.Draw(T2);b=dd.textbbox((0,0),'2027',font=P);nw=b[2]-b[0];sq=44*S
nx=(W*S-nw-sq-10*S)/2;ny=574*S;dd.text((nx-b[0],ny-b[1]),'2027',font=P,fill=255)
SQ=layer();ImageDraw.Draw(SQ).rectangle([nx+nw+10*S,ny,nx+nw+10*S+sq,ny+sq],fill=255);nb=(ny+b[3]-b[1])/S
T3=layer();ct(T3,nb+40,'May your home be full of light,',F(X+'CG-Medium.ttf',46));ct(T3,nb+93,'laughter and new beginnings.',F(X+'CG-Medium.ttf',46))
T4=layer();ct(T4,1652,'FORMA STUDIO',F(R+'nm/Mont.ttf',36,600),12*S);T5=layer();ct(T5,1712,'COIMBATORE',F(X+'Mont-Regular.ttf',20),8*S)
t1,t2,sqm,t3,t4,t5=map(sm,(T1,T2,SQ,T3,T4,T5));print('num bottom',nb)
sh12=np.clip(cv2.GaussianBlur(np.clip(t1+t2,0,1),(0,0),24)*1.5,0,1);sh3=np.clip(cv2.GaussianBlur(t3,(0,0),18)*2.2,0,1)
u=np.clip((yy-ny/S)/(nb-ny/S),0,1)[...,None]
num=np.array([252,244,226],np.float32)*(1-u)+np.array([214,178,120],np.float32)*u   # soft champagne metal
tg=cv2.GaussianBlur(t2,(0,0),16)
# fireworks: light collected like a long exposure
PAL={'gold':((255,122,30),(255,205,120)),'champ':((255,160,80),(255,230,190)),'red':((255,58,44),(255,190,130)),'blue':((70,130,255),(205,225,255)),'green':((70,225,120),(225,255,205)),'violet':((180,84,255),(240,205,255))}
# t0,cx,cy,radius,colour,type
BUR=[(.8,270,215,235,'gold','w'),(1.5,830,235,215,'red','p'),(2.2,560,150,205,'champ','w'),(3.0,215,240,205,'blue','p'),(3.7,850,190,235,'gold','w'),(4.5,480,215,215,'violet','p'),(5.2,190,190,205,'champ','w'),(5.8,800,240,215,'green','p'),(6.5,520,170,235,'gold','w'),(7.2,240,235,205,'red','p'),(7.7,860,200,215,'champ','w'),(8.4,300,195,235,'gold','w'),(8.7,790,230,215,'blue','p'),(9.05,545,150,195,'champ','p')]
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
TV=cv2.getPerspectiveTransform(np.float32([[1080,0],[0,0],[0,470],[1080,470]]),np.float32([[719,1109],[935,1037],[935,1309],[719,1275]]))
grn=np.random.default_rng(1).normal(0,1.1,(H,W,1)).astype(np.float32)
def render(t,still=False,bur=None):
    f,fl=fire(t,bur);A1,A2,A3=(1,1,1) if still else (e((t-1.0)/.8),e((t-1.35)/.9),e((t-2.1)/.8))
    dim=(1-.8*sh12*max(A1*.6,A2))*(1-.8*sh3*A3)*np.clip((1080-yy)/160,0,1)
    refl=cv2.warpPerspective(cv2.GaussianBlur(f[:470],(0,0),2.2),TV,(W,H),flags=cv2.INTER_AREA)
    im=BG+(1-np.exp(-f*2.3*dim[...,None]))*(255-BG)
    lo,hi=(1,1) if still else (e((t-.1)/.6),e((t-.55)/1.0))      # LED strips first, then the room
    room=rm*(.10+.97*hi)+(led*lo*(1-hi)*.85)[...,None]*rm+(ledg*lo*(1-hi*.9))[...,None]*np.array([120,72,30],np.float32)
    room*=1+.07*min(fl,1);room+=(1-np.exp(-refl*1.5))*np.array([120,112,100],np.float32)
    im+=(amb*(lo*.35+hi*.65))[...,None]*np.array([34,19,7],np.float32);im=im*(1-RA)+room*RA
    im+=(tg*A2)[...,None]*np.array([70,48,22],np.float32)*.9
    for m,c,o in((t1,CREAM,A1),(t2,num,A2),(sqm,GOLD,A2),(t3,CREAM,A3),(t4,GOLD,A3),(t5,CREAM*.8,A3)):
        m=(m*o)[...,None];im=im*(1-m)+c*m
    return np.clip(im+grn,0,255).astype(np.uint8)
STILL=[(-.35,262,205,225,'gold','w'),(0,835,222,205,'red','p'),(-.15,560,135,190,'champ','w')]
if sys.argv[1]=='still':Image.fromarray(render(.72,True,STILL)).save('Forma-NewYear-2027-Blend.jpg',quality=95,subsampling=0)
elif sys.argv[1]=='at':Image.fromarray(render(float(sys.argv[2]))).save('at.jpg',quality=92)
else:
    a,b=int(sys.argv[2]),int(sys.argv[3])
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'c{a:04d}.mp4'],stdin=subprocess.PIPE)
    for k in range(a,b):p.stdin.write(render(k/30).tobytes())
    p.stdin.close();p.wait()
