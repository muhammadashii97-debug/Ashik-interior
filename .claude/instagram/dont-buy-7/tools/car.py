import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
rd=lambda i:cv2.imread(f'dl/C{i}.jpg').astype(np.float32)
def comps(im,y0,y1,x0,x1,t):
    m=(im[y0:y1,x0:x1].max(2)>t).any(0);xs=np.where(m)[0]+x0;out=[];s=p=xs[0]
    for x in xs[1:]:
        if x-p>4: out.append((s,p));s=x
        p=x
    out.append((s,p));return out
def save(a,n): Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8)[...,::-1]).save(f'out/carousel/Forma-Carousel-{n}.jpg',quality=95,subsampling=0)
import os;os.makedirs('out/carousel',exist_ok=True)
s7=rd(7)
# badge row
Y0,Y1=1198,1230
def digits(im): return comps(im,1203,1226,300,790,140)
d7=digits(s7);print('s7',d7[-4:])
c7=(d7[-3][0]+d7[-3][1])//2
def split(p):
    t=np.linspace(0,1,p.shape[0])[:,None,None];return p[:2].mean(0,keepdims=True)*(1-t)+p[-2:].mean(0,keepdims=True)*t
hw=12;P=s7[Y0:Y1,c7-hw:c7+hw];D=P-split(P)
k=np.arange(2*hw);e=np.minimum(1,np.minimum(k,k[::-1])/3)[None,:,None]
for i in range(1,8):
    im=rd(i);dg=digits(im);inner=[c for c in dg if c[1]-c[0]>3];c8=[c for c in dg if 8<c[1]-c[0]<20][-1];cx=(c8[0]+c8[1]+1)//2
    p=im[Y0:Y1,cx-hw:cx+hw].copy();im[Y0:Y1,cx-hw:cx+hw]=(split(p)+D)*e+p*(1-e);print(i,cx,dg[-4:]);save(im,i)
save(rd(9),8)
# cover slide
c=rd(0)
# smooth background: fit low-order surface on empty pixels
yy,xx=np.mgrid[0:1350,0:1080].astype(np.float32);u=(xx-540)/540;v=(yy-675)/675
A=np.stack([u**i*v**j for i in range(7) for j in range(7-i)],-1)
det=np.abs(c.max(2)-cv2.medianBlur(c.max(2).astype(np.uint8),5))
ok=(cv2.dilate((c.max(2)>48).astype(np.uint8),np.ones((41,41)))==0)
idx=np.where(ok[::6,::6].ravel())[0];AA=A[::6,::6].reshape(-1,A.shape[-1])[idx];CC=c[::6,::6].reshape(-1,3)[idx]
co=np.linalg.lstsq(AA,CC,rcond=None)[0];bg=(A.reshape(-1,A.shape[-1])@co).reshape(1350,1080,3)
print('bg err',np.abs(bg-c)[ok].mean(),np.abs(bg-c)[ok].max())
o=c.copy()
def wipe(y0,y1,x0=0,x1=1080):
    w=np.zeros((1350,1080),np.float32);w[y0:y1,x0:x1]=1;w=cv2.GaussianBlur(w,(0,0),3)[...,None];return w
# row two: keep three cells, centre them
R0,R1=672,912
row=c[R0:R1].copy()-bg[R0:R1]
cells=comps(c,700,850,40,1040,34);print('cells',cells)
o[R0:R1]=bg[R0:R1]
pitch=(cells[1][0]-cells[0][0]) if len(cells)>=4 else 234
sh=117;lim=775
seg=row[:,:lim];o[R0:R1,sh:sh+lim]=bg[R0:R1,sh:sh+lim]+seg
# titles
def redraw(y0,y1,text,fp,wt,col,track=0,capref=None):
    global o
    b=np.where((c[y0:y1].max(2)>150).any(1))[0];ty,by=b.min()+y0,b.max()+y0;xs=np.where((c[y0:y1].max(2)>150).any(0))[0]
    o[y0-6:y1+6]=bg[y0-6:y1+6];return ty,by,xs.min(),xs.max()
t1=redraw(150,250,'',0,0,0);t2=redraw(276,310,'',0,0,0);t3=redraw(320,356,'',0,0,0);print(t1,t2,t3)
im=Image.fromarray(np.clip(o+.5,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im)
def fit(fp,wt,text,width):
    for s in np.arange(20,200,.5):
        f=ImageFont.truetype(fp,float(s));f.set_variation_by_axes([wt])
        if f.getlength(text)>=width:return f,s
f,s=fit('Playfair_Display.ttf',700,'ALL 8 PRICES',t1[3]-t1[2]+2);print('title size',s)
cr=tuple(int(x) for x in np.median(c[150:250][c[150:250].max(2)>225],0)[::-1])
bb=f.getbbox('A');f=ImageFont.truetype('Playfair_lnum.ttf',131);f.set_variation_by_axes([700]);L=dict(font=f);d.text((540-f.getlength('ALL 7 PRICES')/2,t1[0]-3-f.getbbox('ALL')[1]+3),'ALL 7 PRICES',fill=cr,**L)
g,s=fit('Mont.ttf',600,'Kitchen · Wardrobe · TV · Study · Crockery',t2[3]-t2[2]+1);print('sub size',s)
c2=tuple(int(x) for x in np.median(c[276:310][c[276:310].max(2)>215],0)[::-1])
d.text((540-g.getlength('Kitchen · Wardrobe · TV · Study · Crockery')/2,t2[0]-g.getbbox('Kitchen')[1]),'Kitchen · Wardrobe · TV · Study · Crockery',font=g,fill=c2)
d.text((540-g.getlength('Full 2BHK · Full 3BHK')/2,t3[0]-g.getbbox('F')[1]),'Full 2BHK · Full 3BHK',font=g,fill=c2)
im.save('out/carousel/Forma-Carousel-0.jpg',quality=95,subsampling=0)
