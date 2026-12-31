import sys,math,random,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/tmp/claude-0/s/842192937780/scratchpad/'
W,H=1080,1920;S=2
CREAM=(255,244,224);GOLD=(236,192,112)
def grad(stops):
    y=np.linspace(0,1,H);a=np.zeros((H,W,3),np.float32)
    for c in range(3):a[...,c]=np.interp(y,[s[0] for s in stops],[s[1][c] for s in stops])[:,None]
    return a
sky=grad([(0,(18,14,54)),(.35,(46,24,92)),(.62,(112,40,104)),(.82,(196,86,84)),(1,(60,24,52))])
rng=np.random.default_rng(4)
st=np.zeros((H,W),np.float32)
for _ in range(170):st[rng.integers(0,1050),rng.integers(0,W)]=rng.uniform(.3,1)*255
st=cv2.GaussianBlur(st,(0,0),1.1)*3.2;sky+=np.clip(st,0,170)[...,None]
# ---------- home (drawn at 2x) ----------
X0,X1,Y0,Y1=130,950,1188,1560;MID=(Y0+Y1)//2
VX=[(X0,470),(470,X1)],[(X0,600),(600,X1)]
rooms=[(X0,470,Y0,MID),(470,X1,Y0,MID),(X0,600,MID,Y1),(600,X1,MID,Y1)]
walls=[(236,150,120),(96,150,170),(240,190,110),(120,165,125)]
im=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(im)
def r(x0,y0,x1,y1,c,rad=0):d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],rad*S,fill=c)
def el(x0,y0,x1,y1,c):d.ellipse([x0*S,y0*S,x1*S,y1*S],fill=c)
def pl(p,c):d.polygon([(x*S,y*S) for x,y in p],fill=c)
def ln(p,c,w):d.line([(x*S,y*S) for x,y in p],fill=c,width=round(w*S))
WD,WD2,DK=(120,70,42),(156,98,60),(52,34,40)
# skyline behind, ground
for (x0,x1,y0,y1),c in zip(rooms,walls):
    r(x0,y0,x1,y1,c);r(x0,y1-14,x1,y1,(150,96,62))
# room 0 bedroom
y=MID-14
r(166,y-62,300,y-30,(94,52,70),8);r(162,y-34,330,y-8,(255,240,225),7);r(214,y-38,332,y-10,(214,72,96),7);r(172,y-46,212,y-30,(255,255,255),6)
r(164,y-9,172,y,DK);r(320,y-9,328,y,DK)
r(352,y-34,384,y,WD);ln([(368,y-34),(368,y-56)],DK,3);pl([(354,y-56),(382,y-56),(376,y-78),(360,y-78)],(255,232,170))
r(404,y-122,456,y,WD2,3);ln([(430,y-118),(430,y-4)],WD,2);el(424,y-62,428,y-56,GOLD);el(432,y-62,436,y-56,GOLD)
r(200,y-132,262,y-86,(255,236,206),3);r(206,y-126,256,y-92,(120,90,150));el(222,y-122,240,y-104,(255,214,120))
# room 1 study + wardrobe
r(500,y-128,640,y,WD2,3)
for i in range(1,4):ln([(500+35*i,y-126),(500+35*i,y-3)],WD,2)
r(507,y-120,533,y-60,(255,226,160));r(577,y-120,603,y-60,(255,226,160))
for i,c in enumerate([(214,72,96),(70,110,160),(240,240,240),(236,170,60)]):r(510+i*5.6,y-112,514+i*5.6,y-78,c)
for i,c in enumerate([(70,60,90),(230,230,235),(190,90,80),(90,140,120)]):r(580+i*5.6,y-112,584+i*5.6,y-74,c)
r(690,y-50,846,y-42,WD);r(696,y-42,702,y,WD);r(800,y-42,840,y,WD2,2);ln([(803,y-28),(837,y-28)],WD,2);ln([(803,y-14),(837,y-14)],WD,2)
r(742,y-82,792,y-53,(40,40,56),3);r(746,y-78,788,y-57,(150,210,240));r(764,y-53,770,y-50,DK)
r(744,y-34,784,y-24,(232,110,80),4);ln([(764,y-24),(764,y-4)],DK,3);ln([(750,y-2),(778,y-2)],DK,3)
r(690,y-126,820,y-120,WD);
for i,c in enumerate([(236,170,60),(214,72,96),(255,255,255),(70,110,160),(90,140,120)]):r(700+i*9,y-150,707+i*9,y-126,c)
el(790,y-146,812,y-124,(80,150,90))
r(880,y-22,910,y,(255,240,220),3);el(868,y-72,900,y-30,(70,140,84));el(890,y-84,922,y-30,(92,164,100))
# room 2 living
y=Y1-14
r(170,y-54,378,y-10,(255,246,232),12);r(158,y-42,188,y-8,(244,228,206),10);r(362,y-42,392,y-8,(244,228,206),10);r(186,y-32,364,y-12,(255,250,240),7)
r(204,y-54,236,y-26,(232,110,80),6);r(316,y-54,348,y-26,(70,130,150),6);r(170,y-9,178,y,DK);r(372,y-9,380,y,DK)
r(222,y-142,330,y-78,(255,250,238),3);r(228,y-136,324,y-84,(66,96,150));pl([(228,y-84),(262,y-118),(290,y-84)],(240,170,100));pl([(268,y-84),(298,y-110),(324,y-84)],(214,72,96));el(300,y-132,314,y-118,(255,226,150))
ln([(148,y),(148,y-104)],DK,3);pl([(134,y-100),(172,y-100),(164,y-128),(142,y-128)],(255,236,176))
r(410,y-20,470,y-14,WD,3);ln([(420,y-14),(420,y)],WD,4);ln([(460,y-14),(460,y)],WD,4);r(432,y-34,446,y-20,(214,72,96),2);el(428,y-48,450,y-30,(92,164,100))
r(490,y-128,592,y-38,(236,214,190),2);r(498,y-112,586,y-58,(26,24,36),3);r(502,y-108,582,y-62,(60,60,110));el(520,y-100,546,y-74,(255,190,90));r(488,y-30,594,y-6,WD2,3);ln([(541,y-28),(541,y-8)],WD,2)
# room 3 kitchen
r(612,y-142,836,y-100,(250,238,220),2)
for i in range(1,5):ln([(612+45*i,y-140),(612+45*i,y-102)],(206,186,160),2)
r(612,y-98,836,y-95,(255,240,180));r(612,y-50,836,y-43,(246,244,240));r(612,y-43,836,y,(64,110,104),2)
for i in range(1,5):ln([(612+45*i,y-40),(612+45*i,y-4)],(44,82,78),2)
r(664,y-56,712,y-50,DK,2);r(676,y-72,702,y-56,(214,72,96),4);r(780,y-70,794,y-50,(255,250,240),3);el(772,y-92,802,y-64,(92,164,100))
r(850,y-142,904,y,(225,228,232),4);ln([(850,y-84),(904,y-84)],(170,176,184),2);r(856,y-114,860,y-94,(130,136,146));r(856,y-74,860,y-44,(130,136,146))
r(916,y-30,938,y,(232,110,80),3);el(908,y-78,944,y-26,(70,140,84))
# structure
FR=(250,240,226)
for a in[(X0-10,Y0-12,X1+10,Y0),(X0-10,Y0-12,X0,Y1),(X1,Y0-12,X1+10,Y1),(X0,MID-5,X1,MID+5),(465,Y0,475,MID),(595,MID,605,Y1),(X0-10,Y1-2,X1+10,Y1+10)]:r(*a,FR)
r(X0-34,Y0-26,X1+34,Y0-12,(250,240,226),3)
home=np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)
ha=home[...,3:]/255;hc=home[...,:3]
# lamps: warm light per room
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
lamps=[(368,MID-85),(765,MID-150),(150,Y1-128),(724,Y1-112)]
light=[]
for (x0,x1,y0,y1),(lx,ly) in zip(rooms,lamps):
    m=((xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)).astype(np.float32)
    light.append(m*(.80+.42*np.exp(-((xx-lx)**2+(yy-ly)**2)/(2*150**2))))
frame=ha[...,0]*(1-sum((l>0).astype(np.float32) for l in light))
# ground
gr=np.clip((yy-(Y1+6))/3,0,1)*1.0;gc=np.stack([np.interp(yy,[Y1,H],[70,30]),np.interp(yy,[Y1,H],[34,14]),np.interp(yy,[Y1,H],[66,40])],-1)
# ---------- text ----------
def layer():return Image.new('L',(W*S,H*S),0)
def ct(L,y,s,f,tr=0):
    dd=ImageDraw.Draw(L);wd=sum(f.getlength(c) for c in s)+tr*(len(s)-1)
    if tr==0:wd=f.getlength(s);dd.text(((W*S-wd)/2,y*S),s,font=f,fill=255);return wd
    x=(W*S-wd)/2
    for c in s:dd.text((x,y*S),c,font=f,fill=255);x+=f.getlength(c)+tr
F=lambda p,s:ImageFont.truetype(p,round(s*S))
CI,CM,MR=[R+'xmas/fonts/'+n for n in('CG-Italic.ttf','CG-Medium.ttf','Mont-Regular.ttf')]
sm=lambda L:np.asarray(L.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
T1=layer();ct(T1,470,'Happy New Year',F(CI,132))
P=F('pf_l.ttf',372)
try:P.set_variation_by_axes([700])
except Exception as x:print(x)
T2=layer();dd=ImageDraw.Draw(T2);bb=dd.textbbox((0,0),'2027',font=P);nw=bb[2]-bb[0];sq=44*S
nx=(W*S-nw-sq-10*S)/2;ny=640*S;dd.text((nx-bb[0],ny-bb[1]),'2027',font=P,fill=255)
SQ=layer();ImageDraw.Draw(SQ).rectangle([nx+nw+10*S,ny,nx+nw+10*S+sq,ny+sq],fill=255);numb=(ny+bb[3]-bb[1])/S
T3=layer();ct(T3,numb+44,'May your home be full of light,',F(CM,46));ct(T3,numb+98,'laughter and new beginnings.',F(CM,46))
T4=layer();MB=F(R+'nm/Mont.ttf',36);MB.set_variation_by_axes([600]);ct(T4,1598,'FORMA STUDIO',MB,12*S);T5=layer();ct(T5,1660,'COIMBATORE',F(MR,20),8*S)
t1,t2,sqm,t3,t4,t5=map(sm,(T1,T2,SQ,T3,T4,T5));print('num bottom',numb,'width',nw/S)
shade=cv2.GaussianBlur(np.clip(t1+t2+t3,0,1),(0,0),26)*1.5
# ---------- fireworks ----------
PAL=[[(255,178,50),(255,226,140)],[(255,50,100),(255,140,165)],[(30,200,235),(150,240,255)],[(170,80,255),(215,165,255)],[(70,225,100),(180,255,170)],[(255,110,30),(255,190,110)]]
BUR=[(.9,250,265,215,0),(1.5,835,280,270,1),(2.3,540,200,230,2),(3.0,110,980,150,3),(3.5,970,960,150,5),(4.2,330,250,280,4),(4.9,800,265,225,0),(5.6,560,170,240,1),(6.2,190,270,215,2),(6.8,900,240,250,3),(7.5,420,240,240,0),(8.1,740,220,250,5),(8.4,200,240,220,1),(8.9,540,190,235,2),(9.1,900,245,215,3),(9.2,100,975,150,4),(9.3,980,970,150,0)]
def dirs(i):
    g=np.random.default_rng(100+i);n=120;z=g.uniform(-1,1,n);a=g.uniform(0,2*np.pi,n);q=np.sqrt(1-z*z)
    return np.stack([q*np.cos(a),z],1)*g.uniform(.86,1,n)[:,None],g.random(n)
DD=[dirs(i) for i in range(len(BUR))]
def fire(t,bur=None):
    L=np.zeros((H,W,3),np.uint8);sh=4
    for i,(t0,cx,cy,rad,pi) in enumerate(bur or BUR):
        u=t-t0;c0,c1=PAL[pi]
        if -.55<u<0:
            k=(u+.55)/.55;y=1150+(cy-1150)*(1-(1-k)**2);
            for j in range(9):
                kk=max(0,k-j*.018);yj=1150+(cy-1150)*(1-(1-kk)**2);b=(1-j/9)*.8
                cv2.circle(L,(int((cx+math.sin(kk*9)*3)*16),int(yj*16)),int((2.6-j*.2)*16),tuple(v*b for v in c1),-1,cv2.LINE_AA,sh)
        if 0<=u<2.4:
            D,rn=DD[i%len(DD)]
            pos=lambda v:np.stack([cx+rad*(1-np.exp(-2.6*v))*D[:,0],cy+rad*(1-np.exp(-2.6*v))*D[:,1]+34*v*v],1)
            br=np.clip(1-(u/2.4),0,1)**.9;segs=9;tl=.30*min(1,.35+u)
            Q=[pos(max(0,u-tl*j/segs)) for j in range(segs+1)]
            for j in range(segs-1,-1,-1):
                f=(1-j/segs)**1.5*br;a,b=Q[j+1],Q[j];col=[c0[q]*(j/segs)**.5+c1[q]*(1-(j/segs)**.5) for q in range(3)]
                th=3 if j<3 else 2
                for n in range(len(D)):
                    cv2.line(L,tuple((a[n]*16).astype(int).tolist()),tuple((b[n]*16).astype(int).tolist()),tuple(v*f for v in col),th,cv2.LINE_AA,sh)
            tw=(np.sin(u*28+rn*40)>.1) if u>1.1 else np.ones(len(D),bool)
            for n in np.where(tw)[0]:cv2.circle(L,tuple((Q[0][n]*16).astype(int).tolist()),int(3.4*16*br**.4),tuple(v*min(1,br*1.25) for v in c1),-1,cv2.LINE_AA,sh)
            if u<.12:cv2.circle(L,(cx*16,cy*16),int((15-u*90)*16),(255,250,235),-1,cv2.LINE_AA,sh)
    L=L.astype(np.float32);s=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA)
    g=cv2.resize(cv2.GaussianBlur(s,(0,0),5)*1.3+cv2.GaussianBlur(s,(0,0),22)*1.7,(W,H),interpolation=cv2.INTER_LINEAR)
    return L+g
e=lambda x:float(np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)))
def render(t,still=False,bur=None):
    f=fire(t,bur);on=[1]*4 if still else [e((t-a)/.35) for a in(.15,.55,.35,.8)]
    a1,a2,a3=(1,1,1) if still else (e((t-.5)/.7),e((t-.9)/.8),e((t-1.6)/.8))
    im=sky.copy();im+=f*(1-.72*np.clip(shade,0,1)*max(a1,a2)*np.ones(1))[...,None]*1.0
    im*=1-(.42*np.clip(shade,0,1)*max(a1,a2))[...,None]
    lit=sum(l*(.22+.78*o) for l,o in zip(light,on))+frame*.86
    glow=cv2.GaussianBlur(cv2.resize(sum((l>0).astype(np.float32)*o for l,o in zip(light,on)),(W//4,H//4)),(0,0),26);glow=cv2.resize(glow,(W,H))
    im+=glow[...,None]*np.array([120,74,30],np.float32)
    im=im*(1-gr[...,None])+gc*gr[...,None]+(gr*np.clip(1-(yy-Y1)/170,0,1)*np.exp(-((xx-540)/360)**2)*sum(on)/4)[...,None]*np.array([110,62,40],np.float32)
    im=im*(1-ha)+np.minimum(hc*lit[...,None],255)*ha
    for m,c,a in((t1,CREAM,a1),(t2,CREAM,a2),(sqm,GOLD,a2),(t3,(255,248,238),a3),(t4,GOLD,a3 if not still else 1),(t5,(240,214,200),a3)):
        m=(m*a)[...,None]
        if m is not None:im=im*(1-m)+np.array(c,np.float32)*m
    return np.clip(im,0,255).astype(np.uint8)
STILL=[(0,235,262,235,0),(-.12,842,250,235,1),(.12,545,165,215,2),(-.2,92,1010,150,4),(-.3,985,985,150,5)]
if sys.argv[1]=='still':
    im=render(.72,True,STILL);Image.fromarray(im).save('Forma-NewYear-2027-Story.jpg',quality=95,subsampling=0)
else:
    a,b=int(sys.argv[2]),int(sys.argv[3])
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'part{a:04d}.mp4'],stdin=subprocess.PIPE)
    for k in range(a,b):p.stdin.write(render(k/30).tobytes())
    p.stdin.close();p.wait()
