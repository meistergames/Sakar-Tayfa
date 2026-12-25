"""4-1: bardaklardaki suyu çaya çevirir. 4-2: yumurta gibi taşları ortası delik, yassı taşa çevirir."""
import cv2, numpy as np, os
K=os.path.dirname(os.path.abspath(__file__))+'/kitap-1/'
yum=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
def cokgen(im,p,s=.6):
    k=8; m=np.zeros((im.shape[0],im.shape[1]),np.float32); x0,y0=np.min(p,0).astype(int)-4; x1,y1=np.max(p,0).astype(int)+5
    b=np.zeros(((y1-y0)*k,(x1-x0)*k),np.float32); cv2.fillPoly(b,[((np.array(p)-[x0,y0])*k).astype(np.int32)],1.); m[y0:y1,x0:x1]=cv2.resize(b,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); return yum(m,s)
# --- 4-1 (yakın plan koordinatları: 5.77 kat, köşe 560,150)
a=cv2.imread(K+'taslak/4-1.png'); m=np.zeros(a.shape[:2],np.float32)
for p in ([(98,172),(160,160),(224,170),(218,292),(108,298)],[(300,150),(370,132),(446,145),(438,288),(312,290)],[(516,176),(580,162),(644,172),(638,292),(524,290)]):
    m=np.maximum(m,cokgen(a,np.array(p)/5.77+[560,150]))
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); f=a.astype(np.float32); mavi=np.clip((f[...,0]-f[...,2]+14)/22,0,1)
t=np.clip((g[...,None]-60)/150,0,1.2); cay=np.array([14,28,92])*(1-t)+np.array([34,64,172])*t; parla=np.clip((g-208)/30,0,1)*.7
w=(m*yum(mavi,.5)*(1-parla))[...,None]; a=(a*(1-w)+cay*w).clip(0,255).astype(np.uint8); cv2.imwrite(K+'4-1-tepsiye-bakma.png',a)
# --- 4-2 (yakın plan: 5.172 kat, köşe 600,425)
b=cv2.imread(K+'taslak/4-2.png').astype(np.float32); Y,X=np.mgrid[:b.shape[0],:b.shape[1]].astype(np.float32); k=5.172
def tas(cx,cy,ex,ey,erx,ery,el,r):
    global b
    # yumurtayı ışıkla kapat, eli koru
    e=np.clip((1.0-np.hypot((X-ex)/erx,(Y-ey)/ery))*erx/1.2+.5,0,1)
    for p in el: e=e*(1-cokgen(b,np.array(p)/k+[600,425],.5))
    d=np.hypot(X-cx,Y-cy)[...,None]; isik=np.array([190,238,252])*np.clip(1.25-d/34,0,1)+np.array([150,205,205])*(1-np.clip(1.25-d/34,0,1))
    b=b*(1-e[...,None])+isik*e[...,None]
    # taş 8 kat büyük çizilir, küçültülür
    s=8; n=int(r+4); q=np.zeros((2*n*s,2*n*s,4),np.float32); c=(n*s,n*s); yy,xx=np.mgrid[:2*n*s,:2*n*s]; dd=np.hypot(xx-c[0],yy-c[1])/s
    ton=150+22*np.cos((dd-r*.68)/(r*.32)*1.5)+(c[1]-yy)/s*1.6+np.random.default_rng(3).normal(0,5,dd.shape); renk=np.stack([ton*.9,ton*.97,ton],-1)
    koy=np.minimum(np.abs(dd-r),np.abs(dd-r*.36))<.62; renk[koy]=[34,44,58]; al=((dd<r+.62)&(dd>r*.36-.62)).astype(np.float32)
    q=np.dstack([renk*al[...,None],al]).astype(np.float32); M=np.float32([[1/s,0,cx-n],[0,1/s,cy-n]]); q=cv2.warpAffine(cv2.GaussianBlur(q,(0,0),s*.42),M,(b.shape[1],b.shape[0]),flags=cv2.INTER_LINEAR)
    A=q[...,3:]; 
    ust=np.ones(b.shape[:2],np.float32)
    for p in el: ust*=1-cokgen(b,np.array(p)/k+[600,425],.5)
    A2=A*ust[...,None]; b=b*(1-A2)+q[...,:3]*ust[...,None]
    h=np.clip(1-np.hypot(X-cx,Y-cy)/(r*.36),0,1)[...,None]; b=b*(1-h*.8)+np.array([215,250,255])*h*.8
tas(673.5,455.5,673.5,455,12.6,18.2,[[(290,180),(300,145),(318,150),(322,190),(316,235),(295,235)],[(420,165),(436,150),(446,180),(446,230),(420,215),(416,190)]],11.5)
tas(624.6,474.5,624.2,482,12.2,18.6,[[(72,388),(76,345),(86,318),(108,306),(150,314),(166,330),(160,355),(146,388)]],11)
tas(720.6,474.5,720.9,482,12.2,18.6,[[(588,388),(582,350),(590,325),(612,308),(650,310),(664,335),(660,360),(654,388)]],11)
cv2.imwrite(K+'4-2-yadakent-masali.png',b.clip(0,255).astype(np.uint8))
