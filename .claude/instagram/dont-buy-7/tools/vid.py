import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
which=sys.argv[1];W,H=1080,1920
def copy7(f,y0,y1,c7,c8,hw):
    t=np.linspace(0,1,y1-y0)[:,None,None]
    def split(cx):
        p=f[y0:y1,cx-hw:cx+hw].astype(np.float32)
        return p,p[:2].mean(0,keepdims=True)*(1-t)+p[-2:].mean(0,keepdims=True)*t
    p7,b7=split(c7);p8,b8=split(c8)
    k=np.arange(2*hw);e=np.minimum(1,np.minimum(k,k[::-1])/3)[None,:,None]
    f[y0:y1,c8-hw:c8+hw]=np.clip((b8+p7-b7)*e+p8*(1-e)+.5,0,255).astype(np.uint8)
F=ImageFont.truetype('Mont.ttf',30);F.set_variation_by_axes([600]);b=F.getbbox('N')
im=Image.new('L',(526,90));ImageDraw.Draw(im).text((145-136-b[0],30-b[1]),'Next: real Forma homes',font=F,fill=255)
NEW=np.asarray(im).astype(np.float32)/255   # N cap top at row 30
COL=np.array([217,227,236],np.float32);XL,XR=136,662
src,out={'reel':('../v5/Forma-3BHK.mp4','out/Forma-3BHK.mp4'),'story':('../storycut/s07.mp4','out/Story-07-3BHK.mp4')}[which]
r=subprocess.Popen(f'ffmpeg -v error -i {src} -f rawvideo -pix_fmt bgr24 -'.split(),stdout=subprocess.PIPE)
fmt='-vf scale=out_color_matrix=bt601:out_range=pc -pix_fmt yuvj420p -color_range pc -colorspace bt470bg' if which=='reel' else '-pix_fmt yuv420p'
w=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - {fmt} -c:v libx264 -preset medium -crf {17 if which=="reel" else 15} -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
i=0;log=[]
while True:
    d=r.stdout.read(W*H*3)
    if len(d)<W*H*3:break
    f=np.frombuffer(d,np.uint8).reshape(H,W,3).copy()
    if which=='reel':
        if i<=61 or i>=1385: copy7(f,1444,1483,685,741,13)
        if 1334<=i<=1384:
            reg=f[640:735,XL:XR].max(2).astype(np.float32);base=np.median(reg[45:60]);N=reg[:,10:28]
            hot=np.where((N>base+(N.max()-base)*.6).sum(1)>=3)[0]
            if N.max()-base>12 and len(hot):
                top=int(hot.min())+640;y0,y1=top-8,top+34
                t=np.linspace(0,1,y1-y0)[:,None,None];p=f[y0:y1,XL:XR].astype(np.float32)
                a=cv2.blur(p[:2].mean(0,keepdims=True),(15,1));c=cv2.blur(p[-2:].mean(0,keepdims=True),(15,1));bg=a*(1-t)+c*t
                al=min(1,(np.percentile(N,97)-base)/(236-base));m=NEW[22:22+y1-y0][...,None]*al
                f[y0:y1,XL:XR]=np.clip(bg*(1-m)+COL*m+.5,0,255).astype(np.uint8);log.append((i,top,round(float(al),2)))
            else: log.append((i,'skip'))
    else:
        if i<=59: copy7(f,1444,1483,685,741,13)
        if i>=148: copy7(f,416,464,758,848,16)
    w.stdin.write(f.tobytes());i+=1
w.stdin.close();w.wait();print(which,i,log[:14],log[-1:])
