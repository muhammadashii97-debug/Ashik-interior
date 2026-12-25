import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/tmp/claude-0/s/842192937780/scratchpad/xmas/fonts/"
GOLD=(184,144,90); CREAM=(237,228,211); DARK=(20,17,15); MUTED=(160,149,127)
def make(W,H,out):
    S=2; w,h=W*S,H*S
    img=Image.new("RGB",(w,h),DARK)
    # warm radial glow behind tree
    glow=Image.new("L",(w,h),0); g=ImageDraw.Draw(glow)
    cy=int(h*(0.33 if H<1500 else 0.36)); r=int(w*0.55)
    g.ellipse([w//2-r,cy-r,w//2+r,cy+r],fill=60)
    glow=glow.filter(ImageFilter.GaussianBlur(w*0.18))
    img=Image.composite(Image.new("RGB",(w,h),(74,59,44)),img,glow)
    d=ImageDraw.Draw(img)
    # thin frame
    m=int(44*S); d.rectangle([m,m,w-m,h-m],outline=GOLD+(0,),width=S)
    m2=m+int(10*S); d.rectangle([m2,m2,w-m2,h-m2],outline=(74,59,44),width=S)
    # minimal line tree
    cx=w//2; top=int(h*(0.13 if H<1500 else 0.20)); th=int(h*(0.36 if H<1500 else 0.30)); base=top+th
    d.line([cx,top+int(20*S),cx,base],fill=GOLD,width=2*S)
    n=11
    for i in range(n):
        t=(i+1)/n; y=top+int(th*0.10)+int(th*0.82*t); L=int(w*0.20*t)+int(12*S)
        dy=int(L*0.42)
        d.line([cx,y-dy,cx-L,y],fill=GOLD,width=2*S)
        d.line([cx,y-dy,cx+L,y],fill=GOLD,width=2*S)
        # ornaments
        if i%2==1:
            for sx in (-1,1):
                ox=cx+sx*int(L*0.72); oy=y-int(dy*0.28)+int(6*S)
                rr=int(5*S); d.ellipse([ox-rr,oy-rr,ox+rr,oy+rr],fill=CREAM if (i//2)%2 else GOLD)
    # trunk base
    d.line([cx-int(30*S),base+int(14*S),cx+int(30*S),base+int(14*S)],fill=GOLD,width=2*S)
    # star
    sy=top; R=int(26*S); rr=int(7*S); pts=[]
    for k in range(8):
        a=-math.pi/2+k*math.pi/4; rad=R if k%2==0 else rr
        pts.append((cx+rad*math.cos(a), sy+rad*math.sin(a)))
    d.polygon(pts,fill=CREAM)
    # soft star glow
    sg=Image.new("L",(w,h),0); ImageDraw.Draw(sg).ellipse([cx-R*2,sy-R*2,cx+R*2,sy+R*2],fill=90)
    sg=sg.filter(ImageFilter.GaussianBlur(R)); img=Image.composite(Image.new("RGB",(w,h),CREAM),img,sg); d=ImageDraw.Draw(img)
    d.polygon(pts,fill=CREAM)
    # sparse gold dust
    random.seed(7)
    for _ in range(70):
        x=random.randint(m2+20,w-m2-20); y=random.randint(m2+20,int(h*0.62))
        if abs(x-cx)<w*0.24 and top-40<y<base+40: continue
        rr=random.choice([1,1,2,2,3])*S//1; a=random.randint(70,200)
        d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=tuple(int(c*a/255+DARK[j]*(1-a/255)) for j,c in enumerate(GOLD)))
    def ctext(y,s,font,fill,spacing=0):
        if spacing:
            widths=[d.textlength(ch,font=font) for ch in s]; tw=sum(widths)+spacing*(len(s)-1); x=(w-tw)/2
            for ch,cw in zip(s,widths): d.text((x,y),ch,font=font,fill=fill); x+=cw+spacing
        else:
            tw=d.textlength(s,font=font); d.text(((w-tw)/2,y),s,font=font,fill=fill)
    f=lambda n,s: ImageFont.truetype(F+n,int(s*S))
    y0=base+int((70 if H<1500 else 110)*S)
    ctext(y0,"Merry Christmas",f("CG-Italic.ttf",118),CREAM)
    y1=y0+int(150*S)
    # divider
    d.line([cx-int(60*S),y1,cx+int(60*S),y1],fill=GOLD,width=S)
    rr=int(3*S); d.ellipse([cx-rr,y1-rr,cx+rr,y1+rr],fill=GOLD)
    y2=y1+int(36*S)
    ctext(y2,"Wishing you a season of warmth, light",f("CG-Regular.ttf",40),CREAM)
    ctext(y2+int(52*S),"and beautiful moments at home.",f("CG-Regular.ttf",40),CREAM)
    # footer
    fy=h-m2-int((150 if H<1500 else 190)*S)
    ctext(fy,"FORMA STUDIO",f("Mont-Regular.ttf",26),GOLD,spacing=int(10*S))
    ctext(fy+int(46*S),"INTERIORS  ·  BESPOKE FURNITURE  ·  COIMBATORE",f("Mont-Light.ttf",15),MUTED,spacing=int(3*S))
    ctext(fy+int(80*S),"formastudio.site",f("CG-Italic.ttf",28),CREAM)
    img=img.resize((W,H),Image.LANCZOS)
    img.save(out,quality=95)
make(1080,1350,sys.argv[1]); make(1080,1920,sys.argv[2])
