# usage: split.py photo.jpg name [xshift -1..1]   -> one photo across 3 covers + template
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
src,name=sys.argv[1:3]; sx=float(sys.argv[3]) if len(sys.argv)>3 else 0
W,H=3240,1920
im=Image.open(src).convert('RGB');w,h=im.size;cw=min(w,h*W/H);ch=cw*H/W
x=(w-cw)/2*(1+sx);y=(h-ch)/2
im=im.crop((round(x),round(y),round(x+cw),round(y+ch))).resize((W,H),Image.LANCZOS)
clean=im.copy()
g=np.asarray(im).astype(np.float32)
# darken so the letters lead, highlights compressed
l=g.max(2,keepdims=True); k=.66*np.where(l>120,(120+(l-120)*.45)/np.maximum(l,1),1); g=g*k
yy=np.abs(np.linspace(-1,1,H))[:,None,None]; g*=1-.25*np.clip(yy-.6,0,1)/.4
yb=np.arange(H)[:,None,None]; g*=1-.5*np.clip((yb-1440)/90,0,1)*np.clip((1920-yb)/200,0,1)**.3
CREAM=np.array([237,229,214],np.float32); GOLD=(214,176,120)
F=ImageFont.truetype('Playfair_Display.ttf',580);F.set_variation_by_axes([700])
S=ImageFont.truetype('Mont.ttf',57);S.set_variation_by_axes([600])
m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
# letter boxes measured from the current covers (tile, left, top)
for t,c,lx,ty in [(0,'F',118,505),(0,'O',605,497),(0,'S',133,1028),(0,'T',631,1035),(1,'R',89,505),(1,'M',562,505),(1,'U',82,1035),(1,'D',605,1035),(2,'A',68,504),(2,'I',181,1035),(2,'O',605,1027)]:
    b=F.getmask(c).getbbox();bb=F.getbbox(c);n=Image.new('L',(900,900));ImageDraw.Draw(n).text((100,0),c,font=F,fill=255);q=n.getbbox()
    m.paste(255,(t*1080+lx-q[0],ty-q[1]),n)
a=np.asarray(m).astype(np.float32)/255
glow=cv2.GaussianBlur(a,(0,0),16)[...,None]; dark=cv2.GaussianBlur(a,(0,0),60)[...,None]
g*=1-.35*np.clip(dark*1.6,0,1)
g+=glow*np.array([120,92,55],np.float32)*.75
g=g*(1-a[...,None])+CREAM*a[...,None]
o=Image.fromarray(np.clip(g,0,255).astype(np.uint8));d=ImageDraw.Draw(o)
d.rectangle((2160+495,505,2160+566,576),fill=GOLD)
def lab(t,cx,y,tr=9):
    wd=sum(S.getlength(c) for c in t)+tr*(len(t)-1);x=cx-wd/2
    for c in t:d.text((x,y),c,font=S,fill=GOLD);x+=S.getlength(c)+tr
for i,t in enumerate(['2BHK','3BHK','TV UNIT']): lab(t,i*1080+540,1515)
for i,t in enumerate(['2BHK','3BHK','TV']): o.crop((i*1080,0,i*1080+1080,H)).save(f'out/{name}-{t}.jpg',quality=95,subsampling=0)
# template: how the grid shows it (3:4 middle crop, thin gaps) above the plain photo with split lines
tw,th,gp=720,960,4; T=Image.new('RGB',(3*tw+2*gp,th+60+round((3*tw+2*gp)*1440/3240)),(14,12,11))
for i in range(3): T.paste(o.crop((i*1080,240,i*1080+1080,1680)).resize((tw,th),Image.LANCZOS),(i*(tw+gp),0))
c=clean.crop((0,240,W,1680)).resize((T.width,T.height-th-60),Image.LANCZOS);cd=ImageDraw.Draw(c)
for i in (1,2): cd.line((i*T.width/3,0,i*T.width/3,c.height),fill='white',width=4)
T.paste(c,(0,th+60)); T.save(f'out/{name}-template.jpg',quality=92)
