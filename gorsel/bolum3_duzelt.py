"""3-1 ve 3-3'ü metne uydurur: biberli saç, şişen yanaklar, boş bardak, haritada çizim olan taş."""
import cv2, numpy as np, os
K=os.path.dirname(os.path.abspath(__file__))+'/kitap-1/'
yum=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
def cokgen(im,p,s=.8):
    m=np.zeros(im.shape[:2],np.float32); cv2.fillPoly(m,[np.array(p,np.int32)],1.); return yum(m,s)
def biber(im,p,esik,ic=None):
    # Koyu saç ve kaşları, çizgilerini koruyarak biber kırmızısına boyar.
    L=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); a=cokgen(im,p)*yum(np.clip((esik-L)/22,0,1),.5)
    if ic: a=np.maximum(a,cokgen(im,ic,1.5)*np.clip((165-L)/22,0,1))
    r=np.clip((L[...,None]-14)*np.array([.72,.98,2.35])+[14,16,34],0,255); r=np.minimum(r,[70,95,214])
    a=(a*.92)[...,None]; return (im*(1-a)+r*a).astype(np.uint8)
def it(im,cx,cy,dx,dy,r):
    y,x=np.mgrid[:im.shape[0],:im.shape[1]].astype(np.float32); w=np.exp(-((x-cx)**2+(y-cy)**2)/(2*r*r)); return cv2.remap(im,x-dx*w,y-dy*w,cv2.INTER_CUBIC)
def sis(im,cx,cy,r,g):
    y,x=np.mgrid[:im.shape[0],:im.shape[1]].astype(np.float32); d=np.hypot(x-cx,y-cy)/r; k=1-g*np.clip(1-d*d,0,1)**2
    return cv2.remap(im,cx+(x-cx)*k,cy+(y-cy)*k,cv2.INTER_CUBIC)
def allik(im,cx,cy,rx,ry,o):
    y,x=np.mgrid[:im.shape[0],:im.shape[1]]; a=(o*np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)))[...,None]; return (im*(1-a)+np.array([78,96,226])*a).astype(np.uint8)
# --- 3-1
a=cv2.imread(K+'taslak/3-1.png')
a=biber(a,[(750,262),(745,225),(775,195),(850,195),(856,262),(838,285),(820,290),(815,262),(790,238),(765,250)],74,[(768,226),(785,216),(784,206),(791,218),(830,224),(841,248),(837,276),(820,279),(806,251),(782,248),(765,260),(758,242)])
a=biber(a,[(760,254),(824,249),(824,270),(760,266)],105)
a=sis(a,551,178,24,.50); a=it(a,556,178,9,0,11); a=sis(a,503,176,24,.42)
a=allik(a,561,176,9,9,.42); a=allik(a,501,173,12,9,.42)
su=cokgen(a,[(720,369),(744,369),(742,404),(722,404)],.7)[...,None]; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]
bos=yum(a,3)[362:367,724:740].reshape(-1,3).mean(0); cam=bos*(.93+.07*np.clip((g-g.mean())/60,-1,1)); a=(a*(1-su)+cam*su).astype(np.uint8)
dip=cokgen(a,[(719,398),(745,398),(744,414),(720,414)],.7)[...,None]; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]; a=(a*(1-dip)+np.clip(g*np.array([.84,.94,1]),0,255)*dip).astype(np.uint8)
cv2.imwrite(K+'3-1-zeytin-tadinda.png',a)
# --- 3-3
b=cv2.imread(K+'taslak/3-3.png')
b=biber(b,[(384,335),(382,232),(500,232),(518,300),(510,322),(500,318),(490,290),(478,302),(465,280),(445,300),(432,330),(412,345)],74,[(413,267),(440,255),(462,250),(475,238),(477,250),(470,258),(492,275),(502,293),(496,301),(472,290),(470,305),(453,288),(440,290),(428,314),(421,331),(398,314),(393,286)])
b=biber(b,[(434,306),(496,302),(496,318),(434,324)],100)
m=np.zeros(b.shape[:2],np.float32); cv2.ellipse(m,(711,628),(21,14),0,0,360,1.,-1); m=yum(m,1.2)[...,None]
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]; kag=(np.median(b[634:642,680:688].reshape(-1,3),0)+np.median(b[618:630,738:746].reshape(-1,3),0))/2
c=np.clip((100-g)/70,0,1)*.62; ciz=kag*(1-c)+np.array([48,82,118])*c; b=(b*(1-m)+ciz*m).astype(np.uint8)
cv2.imwrite(K+'3-3-iki-tas.png',b)
# --- 3-2
c=cv2.imread(K+'taslak/3-2.png')
c=biber(c,[(214,300),(214,215),(320,215),(320,300)],70,[(230,257),(263,239),(276,227),(280,238),(296,251),(299,263),(290,265),(272,258),(252,263),(246,281),(227,284),(222,269)])
cv2.imwrite(K+'3-2-kayan-reis.png',c)
