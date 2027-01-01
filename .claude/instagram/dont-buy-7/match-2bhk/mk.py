import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R='/home/user/Ashik-interior/.claude/instagram/dont-buy-7/match-2bhk/'
K=cv2.imread('kfull.png')[:,round(210*1080/430):][:,:1146].astype(np.float32)
W=cv2.imread('e3w.png')
# remove bent light reflection on the floor
p=W[905:1055,1320:1450].copy();W=cv2.seamlessClone(p,W,np.full(p.shape[:2],255,np.uint8),(1500,980),cv2.NORMAL_CLONE)
# stretch the TV side so the copied vase at the far right falls outside
x=np.arange(1921,dtype=np.float32);t=np.clip((x-1146)/250,0,1);v=1-t*t*(3-2*t)*.1
mx=np.concatenate([[0],np.cumsum(v)[:-1]]).astype(np.float32);print('src at right edge',mx[1919])
yy=np.mgrid[0:1080,0:1921][0].astype(np.float32)
W=cv2.remap(W,np.tile(mx,(1080,1)),yy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
hl=np.clip((W.max(2,keepdims=True)-170)/60,0,1)
W=W*(np.array([1.11,1.03,.975],np.float32)*(1-hl)+np.array([.93,.98,1],np.float32)*hl)
W=np.minimum(W,255);W[...,0]=np.minimum(W[...,0],W[...,1]*.9)
a=np.clip((np.arange(1146)-745)/160,0,1);a=(a*a*(3-2*a))[None,:,None]
W[:,:1146]=K*(1-a)+W[:,:1146]*a
f=4.56*430/1080
M=np.float32([[f,0,957.6-2282],[0,f,-20]])
g=cv2.warpAffine(W,M,(2160,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
# same photo pixels as the live cover for the first columns
H=cv2.resize(cv2.imread(R+'home_kitchen.jpg'),None,fx=4.56,fy=4.56,interpolation=cv2.INTER_CUBIC)[20:1940,2282:2382].astype(np.float32)
b=np.linspace(1,0,100)[None,:,None];print('diff',np.abs(H-g[:,:100]).mean());g[:,:100]=H*b+g[:,:100]*(1-b)
cv2.imwrite('room_wide.png',g)
y=np.arange(1920);G=np.interp(y,[0,300,1550,1919],[.33,.42,.42,.35])[:,None,None]
g=(g*G)[...,::-1].copy()
LV=np.asarray(Image.open(R+'Cover-2BHK-LIVE.jpg').convert('RGB')).astype(np.float32)
q=LV[1490:1600,380:700];q=q[q.max(2)>q.max()*.85];print('label',np.median(q,0));ys=np.where((LV[1480:1620,420:650].max(2)>150).any(1))[0]+1480;print('label y',ys.min(),ys.max())
q=LV[600:900,160:230].reshape(-1,3);print('letter',np.median(q,0))
e1=cv2.GaussianBlur(LV[:,1050:1078].mean(1,keepdims=True),(1,0) if 0 else (1,301),0);e2=cv2.GaussianBlur(g[:,2:30].mean(1,keepdims=True),(1,301),0)
r=(e1/np.maximum(e2,1)).clip(.75,1.25);print('edge ratio',r[::300,0].round(2).tolist())
fd=np.clip(1-np.arange(2160)/700,0,1)**1.5
g*=1+(r-1)*fd[None,:,None]
CREAM=np.median(q,0).astype(np.float32);GOLD=(214,176,120)
F=ImageFont.truetype(R+'Playfair_Display.ttf',580);F.set_variation_by_axes([700])
S=ImageFont.truetype(R+'Mont.ttf',57);S.set_variation_by_axes([600])
m=Image.new('L',(2160,1920))
for t,c,lx,ty in [(0,'R',89,505),(0,'M',562,505),(0,'U',82,1035),(0,'D',605,1035),(1,'A',68,504),(1,'I',181,1035),(1,'O',605,1027)]:
    n=Image.new('L',(900,900));ImageDraw.Draw(n).text((100,0),c,font=F,fill=255);q=n.getbbox();m.paste(255,(t*1080+lx-q[0],ty-q[1]),n)
a=np.asarray(m).astype(np.float32)/255
g*=1-.3*np.clip(cv2.GaussianBlur(a,(0,0),60)[...,None]*1.6,0,1)
g+=cv2.GaussianBlur(a,(0,0),16)[...,None]*np.array([120,92,55],np.float32)*.6
g=g*(1-a[...,None])+CREAM*a[...,None]
o=Image.fromarray(np.clip(g,0,255).astype(np.uint8));d=ImageDraw.Draw(o)
d.rectangle((1080+440,505,1080+511,576),fill=GOLD)
for i,t in enumerate(['3BHK','TV UNIT']):
    wd=sum(S.getlength(c) for c in t)+9*(len(t)-1);X=i*1080+540-wd/2
    for c in t:d.text((X,1505),c,font=S,fill=(190,155,104));X+=S.getlength(c)+9
L=Image.open(R+'Cover-2BHK-LIVE.jpg').convert('RGB');P=[L]
for i,t in enumerate(['3BHK','TV']):
    c=o.crop((i*1080,0,i*1080+1080,1920));P.append(c);c.save(f'out/Cover-{t}-MATCH.jpg',quality=95,subsampling=0)
T=Image.new('RGB',(3*720+12,960),(18,16,14));N=Image.new('RGB',(3240,1920))
for i,c in enumerate(P):T.paste(c.crop((0,240,1080,1680)).resize((720,960),Image.LANCZOS),(i*726,0));N.paste(c,(i*1080,0))
T.save('out/MATCH-template.jpg',quality=92);N.crop((780,0,1380,1920)).save('join1.jpg');N.resize((1620,960)).save('join.jpg')
