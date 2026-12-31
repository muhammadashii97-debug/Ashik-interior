import cv2,numpy as np
S=4.56; X0,Y0=300*4,5*4   # cover origin inside the photo scaled by S
b=cv2.imread('dl/Cover-2BHK.jpg').astype('f4')
k=cv2.resize(cv2.imread('../assets/img/home_kitchen.jpg'),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).astype('f4')
# refine position on letter free zones
g=lambda a:cv2.GaussianBlur(a.max(2),(0,0),4)
best=None
for dx in range(-8,9):
  for dy in range(-8,9):
    c=k[Y0+dy:Y0+dy+1920,X0+dx:X0+dx+1080]
    r=sum(np.corrcoef(g(c[u:v])[::6,::6].ravel(),g(b[u:v])[::6,::6].ravel())[0,1] for u,v in((0,460),(1620,1920)))/2
    if best is None or r>best[0]:best=(r,dx,dy)
print(best); X,Y=X0+best[1],Y0+best[2]
c=k[Y:Y+1920,X:X+1080]
let=cv2.dilate((b.max(2)>150).astype('u1'),np.ones((91,91)))==0
bb=cv2.GaussianBlur(b,(0,0),6);cc=cv2.GaussianBlur(c,(0,0),6)
print('row gain');
for y in range(0,1920,160):
  m=let[y:y+160]; 
  if m.sum()>500: print(y,np.round([(bb[y:y+160][m][:,i].sum()/cc[y:y+160][m][:,i].sum()) for i in range(3)],3))
print('gain by input level (mid rows)')
L=cc.max(2);sel=let.copy();sel[:380]=0;sel[1450:]=0
for lo in range(0,250,25):
  m=sel&(L>=lo)&(L<lo+25)
  if m.sum()>2000: print(lo,m.sum(),np.round(np.median(bb[m]/np.maximum(cc[m],1),0),3))
print('right edge col profile y, cover vs photo')
for y in range(100,1900,150): print(y,np.round(bb[y-10:y+10,1060:].mean((0,1))),np.round(cc[y-10:y+10,1060:].mean((0,1))))
np.save('pos.npy',[X,Y])
