import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
rd=lambda p:cv2.imread(p).astype(np.float32)
mv,b2,b3=rd('dl/Cover-Movers.jpg'),rd('dl/Cover-2BHK.jpg'),rd('dl/Cover-3BHK.jpg')
def lettermask(im,t=110): return (im.max(2)>t).astype(np.uint8)
def stats(im):
    m=cv2.dilate(lettermask(im,150),np.ones((61,61)))==0
    m[:320]=False;m[1600:]=False
    return im[m].mean(0),np.percentile(im[m].mean(1),[5,50,95])
print('2BHK',stats(b2));print('3BHK',stats(b3));print('mov',stats(mv))
# old background under the letters
m=cv2.dilate(lettermask(mv),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(95,95)))
s=.25;sm=cv2.resize(mv,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.uint8);mm=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_NEAREST)
bg=cv2.resize(cv2.inpaint(sm,mm,9,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32)
bg=np.where(m[...,None]>0,bg,mv)
w=cv2.GaussianBlur(m.astype(np.float32),(0,0),6)[...,None];bg=bg*w+mv*(1-w)
cream=np.percentile(mv.max(2)[mv.max(2)>200],60)
a=np.clip((mv.max(2)-bg.max(2))/(cream-bg.max(2)),0,1)
gold=np.zeros_like(a);  # gold square is opaque
x0,x1,y0,y1=495,566,505,576
a[y0-1:y1+2,x0-1:x1+2]=1
a[1490:1600]=0
a=a[...,None]*(m[...,None]>0)
# new photo
im=Image.open('../assets/img/home_tv.jpg').convert('RGB');W,H=im.size;im=im.crop((0,0,W,H))
cw=int(H*1080/1920);cx=205;im=im.crop((cx-cw//2,0,cx-cw//2+cw,H)).resize((1080,1920),Image.LANCZOS)
ph=np.asarray(im)[...,::-1].astype(np.float32)
ph=cv2.bilateralFilter(ph,9,18,9)
sm_=np.zeros((1920,1080),np.uint8);sm_[462:500,480:552]=1;sm_[1264:1296,548:594]=1
ph=cv2.inpaint(ph.astype(np.uint8),sm_,7,cv2.INPAINT_TELEA).astype(np.float32)
ref=(stats(b2)[0].mean()+stats(b3)[0].mean())/2
g=ph*.3
g=np.minimum(g,75+ (g-75)*.4)
for _ in range(4):
    cur=stats(g)[0].mean(); g*=min(1.3,ref/cur)
print('new',stats(g))
vy=np.linspace(-1,1,1920)[:,None,None]; g*=1-.18*np.clip(np.abs(vy)-.6,0,1)/.4
g*=1-.6*np.clip((np.arange(1920)[:,None,None]-1360)/170,0,1)
out=g*(1-a)+(mv-bg*(1-a))*1.0
out=np.where(a>0,out,g)
o=Image.fromarray(np.clip(out,0,255).astype(np.uint8)[...,::-1])
# label: same font, size, tracking and colour as 3BHK label
lab=b3[1500:1580].max(2)-cv2.GaussianBlur(b3[1500:1580].max(2),(0,0),25)
ys,xs=np.where(lab>60);print('3BHK label y',ys.min()+1500,ys.max()+1500,'x',xs.min(),xs.max())
f=ImageFont.truetype('Mont.ttf',57);f.set_variation_by_axes([600])
def cap(sz):
    f=ImageFont.truetype('Mont.ttf',sz);f.set_variation_by_axes([600]);b=f.getbbox('H');return f,b
for sz in range(40,80):
    f,b=cap(sz)
    if b[3]-b[1]>=ys.max()-ys.min()-1:break
def width(t,f,tr): return sum(f.getlength(c) for c in t)+tr*(len(t)-1)
tr=(xs.max()-xs.min()-width('3BHK',f,0))/3;print('size',sz,'track',tr)
col=tuple(int(v) for v in np.median(b3[1500:1580][lab>90],0)[::-1]);print(col)
d=ImageDraw.Draw(o);d.rectangle((494,504,567,577),fill=tuple(int(v) for v in np.median(mv[520:560,510:550].reshape(-1,3),0)[::-1]));t='TV UNIT';x=(1080-width(t,f,tr))/2;y=ys.min()+1500-b[1]
for c in t: d.text((x,y),c,font=f,fill=col);x+=f.getlength(c)+tr
o.save('out/Cover-TV-FormaStudio.jpg',quality=95,subsampling=0)
row=Image.new('RGB',(3*540+8,720),'white')
for i,p in enumerate(['dl/Cover-2BHK.jpg','dl/Cover-3BHK.jpg','out/Cover-TV-FormaStudio.jpg']):
    row.paste(Image.open(p).crop((0,240,1080,1680)).resize((540,720)),(i*544,0))
row.save('out/grid-row.jpg',quality=92)
