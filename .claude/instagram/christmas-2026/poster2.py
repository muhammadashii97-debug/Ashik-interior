import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
F="/tmp/claude-0/s/842192937780/scratchpad/xmas/fonts/"
GOLD=(232,190,110); CREAM=(255,246,228); WHITE=(255,255,255)
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def make(W,H,out):
    S=2; w,h=W*S,H*S; story=H>1500
    # background: rich red radial
    bg=Image.new("RGB",(w,h)); px=bg.load()
    c1=(176,28,38); c2=(92,10,22)
    cx0,cy0=w/2,h*0.38; R=math.hypot(w,h)*0.62
    row=[None]*w
    for y in range(0,h,2):
        for x in range(0,w,2):
            t=min(1,math.hypot(x-cx0,y-cy0)/R); col=lerp(c1,c2,t**1.3)
            px[x,y]=col
            if x+1<w: px[x+1,y]=col
            if y+1<h: px[x,y+1]=col; 
            if x+1<w and y+1<h: px[x+1,y+1]=col
    img=bg
    d=ImageDraw.Draw(img)
    random.seed(3)
    # snow layer (soft background flakes)
    snow=Image.new("L",(w,h),0); sd=ImageDraw.Draw(snow)
    for _ in range(260 if story else 200):
        x=random.randint(0,w); y=random.randint(0,h); r=random.choice([2,3,3,4,5,6])*S//2
        if y>h*0.62 and abs(x-w/2)<w*0.40: continue
        sd.ellipse([x-r,y-r,x+r,y+r],fill=random.randint(90,220))
    snow=snow.filter(ImageFilter.GaussianBlur(1.2*S))
    img=Image.composite(Image.new("RGB",(w,h),WHITE),img,snow)
    # tree geometry
    cx=w//2
    top=int(h*(0.20 if story else 0.11)); base=int(h*(0.53 if story else 0.56))
    th=base-top; halfw=int(w*0.27)
    tree=Image.new("RGBA",(w,h),(0,0,0,0)); td=ImageDraw.Draw(tree)
    tiers=4
    greens=[(18,92,52),(22,112,62),(28,130,72),(36,148,84)]
    for i in range(tiers):
        t0=i/tiers; t1=(i+1)/tiers
        yt=top+int(th*(t0*0.92)); yb=top+int(th*(t1*0.92+0.08))
        hw=int(halfw*(0.35+0.65*t1))
        # scalloped bottom
        pts=[(cx,yt)]
        pts.append((cx+hw,yb))
        n=6
        for k in range(n,-1,-1):
            x=cx-hw+2*hw*k/n; pts.append((x,yb+ (int(14*S) if k%2 else 0)))
        pts.append((cx-hw,yb))
        td.polygon(pts,fill=greens[0]+(255,))
        # lighter right half for depth
        td.polygon([(cx,yt),(cx+hw,yb),(cx+int(hw*0.1),yb)],fill=greens[2]+(255,))
        td.polygon([(cx,yt),(cx+int(hw*0.55),yb-int(4*S)),(cx+int(hw*0.15),yb-int(4*S))],fill=greens[3]+(255,))
    # trunk
    td.rectangle([cx-int(28*S),base,cx+int(28*S),base+int(50*S)],fill=(110,62,34,255))
    shadow=tree.split()[3].filter(ImageFilter.GaussianBlur(18*S))
    img=Image.composite(Image.new("RGB",(w,h),(60,5,12)),img,shadow.point(lambda v:v*0.6))
    img.paste(tree,(0,0),tree)
    # garland lights (glow)
    glow=Image.new("RGB",(w,h),(0,0,0)); gd=ImageDraw.Draw(glow)
    d=ImageDraw.Draw(img)
    lightcols=[(255,214,90),(255,120,120),(120,200,255),(170,255,150),(255,170,240)]
    def halfwidth(y):
        t=(y-top)/th; return halfw*(0.12+0.88*t)
    garlands=[0.22,0.42,0.62,0.82]
    bulbs=[]
    for gi,g in enumerate(garlands):
        y0=top+th*g; y1=y0+th*0.10
        pts=[]
        for k in range(41):
            u=k/40; x=cx-halfwidth(y0)*0.95+(halfwidth(y1)*0.95*2)*u - (halfwidth(y1)-halfwidth(y0))*0.95*(1-u)*0
            xl=cx-halfwidth(y0)*0.92; xr=cx+halfwidth(y1)*0.92
            x=xl+(xr-xl)*u; y=y0+(y1-y0)*u+math.sin(u*math.pi)*th*0.035
            pts.append((x,y))
        d.line(pts,fill=(235,200,120),width=2*S)
        for k in range(2,40,4):
            bulbs.append((pts[k],lightcols[(k//4+gi)%5]))
    for (x,y),c in bulbs:
        r=int(16*S); gd.ellipse([x-r,y-r,x+r,y+r],fill=c)
    glow=glow.filter(ImageFilter.GaussianBlur(10*S))
    img=ImageChops.screen(img,glow); d=ImageDraw.Draw(img)
    for (x,y),c in bulbs:
        r=int(5*S); d.ellipse([x-r,y-r,x+r,y+r],fill=lerp(c,WHITE,0.5))
    # baubles
    bcols=[(214,40,50),(240,190,70),(40,110,210),(230,230,240),(160,40,170),(255,140,40)]
    random.seed(11)
    placed=[]
    for i in range(22):
        for _ in range(50):
            t=random.uniform(0.18,0.97); y=top+th*t; hwv=halfwidth(y)*0.80
            x=cx+random.uniform(-hwv,hwv)
            if all(math.hypot(x-a,y-b)>48*S for a,b in placed): break
        placed.append((x,y)); c=bcols[i%len(bcols)]; r=int(random.choice([14,16,18])*S)
        d.line([x,y-r-int(8*S),x,y-r],fill=(220,190,120),width=S)
        d.ellipse([x-r,y-r,x+r,y+r],fill=c)
        d.ellipse([x-r*0.55,y-r*0.6,x-r*0.1,y-r*0.15],fill=lerp(c,WHITE,0.6))
        d.rectangle([x-int(4*S),y-r-int(6*S),x+int(4*S),y-r+int(2*S)],fill=(225,195,120))
    # star with glow
    sy=top-int(6*S); R=int(44*S); rr=int(18*S); pts=[]
    for k in range(10):
        a=-math.pi/2+k*math.pi/5; rad=R if k%2==0 else rr
        pts.append((cx+rad*math.cos(a), sy+rad*math.sin(a)))
    sg=Image.new("RGB",(w,h),(0,0,0)); ImageDraw.Draw(sg).ellipse([cx-R*2.2,sy-R*2.2,cx+R*2.2,sy+R*2.2],fill=(255,200,90))
    sg=sg.filter(ImageFilter.GaussianBlur(R*0.9)); img=ImageChops.screen(img,sg); d=ImageDraw.Draw(img)
    d.polygon(pts,fill=(255,208,80)); 
    d.polygon([(cx,sy-R),(cx+rr*0.6,sy),(cx,sy+rr*0.4)],fill=(255,236,170))
    # snow ground
    gy=base+int(40*S)
    sh_=Image.new('L',(w,h),0); ImageDraw.Draw(sh_).ellipse([cx-w*0.40,gy-int(18*S),cx+w*0.40,gy+int(58*S)],fill=255); sh_=sh_.filter(ImageFilter.GaussianBlur(6*S)); img=Image.composite(Image.new('RGB',(w,h),(250,246,240)),img,sh_); d=ImageDraw.Draw(img)
    # gifts
    gifts=[(-0.20,70,64,(32,120,200),(255,215,90)),(-0.11,56,90,(240,190,60),(200,30,40)),(0.12,62,76,(26,130,72),(255,230,150)),(0.21,52,52,(200,30,60),(240,240,240)),(0.03,46,40,(150,60,190),(255,215,90))]
    for ox,gw_,gh_,col,rib in gifts:
        gw2=int(gw_*S); gh2=int(gh_*S); x=cx+int(w*ox); yb=gy+int(26*S)
        d.rectangle([x-gw2,yb-gh2,x+gw2,yb],fill=col)
        d.rectangle([x-gw2,yb-gh2,x+gw2,yb-gh2+int(14*S)],fill=lerp(col,WHITE,0.15))
        d.rectangle([x-int(6*S),yb-gh2,x+int(6*S),yb],fill=rib)
        d.ellipse([x-int(22*S),yb-gh2-int(16*S),x-int(2*S),yb-gh2+int(2*S)],outline=rib,width=4*S)
        d.ellipse([x+int(2*S),yb-gh2-int(16*S),x+int(22*S),yb-gh2+int(2*S)],outline=rib,width=4*S)
    # text panel
    f=lambda n,s: ImageFont.truetype(F+n,int(s*S))
    def ctext(y,s,font,fill,spacing=0,shadow=True):
        widths=[d.textlength(ch,font=font) for ch in s]; tw=sum(widths)+spacing*(len(s)-1); x=(w-tw)/2
        if shadow:
            sh=Image.new("L",(w,h),0); sdd=ImageDraw.Draw(sh); xx=x
            for ch,cw in zip(s,widths): sdd.text((xx,y+3*S),ch,font=font,fill=160); xx+=cw+spacing
            sh=sh.filter(ImageFilter.GaussianBlur(5*S))
            nonlocal_img[0]=Image.composite(Image.new("RGB",(w,h),(50,4,10)),nonlocal_img[0],sh)
        dd=ImageDraw.Draw(nonlocal_img[0])
        for ch,cw in zip(s,widths): dd.text((x,y),ch,font=font,fill=fill); x+=cw+spacing
    nonlocal_img=[img]
    y0=gy+int((140 if story else 78)*S)
    ctext(y0,"Merry Christmas",f("CG-Italic.ttf",128),CREAM)
    d=ImageDraw.Draw(nonlocal_img[0])
    y2=y0+int(165*S)
    ctext(y2,"Wishing you a season of warmth, light",f("CG-Medium.ttf",40),WHITE,shadow=False)
    ctext(y2+int(52*S),"and beautiful moments at home.",f("CG-Medium.ttf",40),WHITE,shadow=False)
    fy=h-int((185 if story else 120)*S)
    ctext(fy,"FORMA STUDIO",f("Mont-Regular.ttf",28),GOLD,spacing=int(10*S),shadow=False)
    ctext(fy+int(46*S),"INTERIORS  ·  BESPOKE FURNITURE  ·  COIMBATORE",f("Mont-Regular.ttf",15),(245,215,200),spacing=int(3*S),shadow=False)
    img=nonlocal_img[0]
    # thin gold frame
    d=ImageDraw.Draw(img); m=int(30*S); d.rectangle([m,m,w-m,h-m],outline=GOLD,width=2*S)
    img.resize((W,H),Image.LANCZOS).save(out,quality=95)
make(1080,1350,sys.argv[1]); make(1080,1920,sys.argv[2])
