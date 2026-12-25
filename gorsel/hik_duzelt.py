"""'Hık!' sahnesini gemi kamarasına çevirir: ağaçlı pencere yerine lomboz, sıva yerine tahta çizgileri."""
import cv2, numpy as np, os
K=os.path.dirname(os.path.abspath(__file__))+'/kitap-1/'
im=cv2.imread(K+'taslak/2-4.png'); oda=cv2.imread(K+'taslak/2-3.png'); H,W=im.shape[:2]
# 1) pencereyi duvar rengiyle kapat (kafatası ve Hekim korunur)
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([[712,72],[926,72],[926,232],[905,250],[893,272],[891,300],[884,318],[882,372],[712,372]])],255)
duvar=im[60:330,1010:1230]; doku=cv2.resize(duvar,(230,310)); dolu=im.copy(); dolu[68:378,704:934]=doku
a=cv2.GaussianBlur(m,(0,0),2.2)[...,None]/255.; 
kor=np.zeros((H,W),np.uint8); cv2.fillPoly(kor,[np.array([[890,372],[880,318],[889,300],[891,272],[903,249],[930,236],[1000,240],[1000,372]])],255)
cv2.fillPoly(kor,[np.array([[822,336],[856,322],[892,338],[892,384],[818,384]])],255) # bardak
a=a*(1-(cv2.GaussianBlur(kor,(0,0),.8)[...,None]/255.)); im=(dolu*a+im*(1-a)).astype(np.uint8)
# 2) lombozu koy
c=oda[126:364,704:932]; h,w=c.shape[:2]; o=.86; c=cv2.resize(c,None,fx=o,fy=o,interpolation=cv2.INTER_AREA); h,w=c.shape[:2]
e=np.zeros((h,w),np.uint8); cv2.ellipse(e,(int(w*.497),int(h*.498)),(int(w*.482),int(h*.484)),0,0,360,255,-1); e=cv2.GaussianBlur(e,(0,0),.8)[...,None]/255.
x,y=690,96; im[y:y+h,x:x+w]=(c*e+im[y:y+h,x:x+w]*(1-e)).astype(np.uint8)
# 3) duvarda tahta çizgileri: yalnız duvar renkli, düz alanlar
lab=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),2),cv2.COLOR_BGR2LAB).astype(int); d=np.zeros((H,W),np.uint8)
for px,py in [(660,200),(1100,150),(1240,330),(1060,300),(560,130),(590,300)]:
    d|=(np.abs(lab-lab[py,px]).max(2)<17).astype(np.uint8)
d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(d); 
for i in range(1,n):
    if st[i,4]<900: d[l==i]=0
cv2.circle(d,(785,199),101,0,-1); cv2.fillPoly(d,[np.array([[470,470],[466,350],[545,150],[640,150],[640,215],[665,180],[700,180],[694,240],[600,340],[590,470]])],0); cv2.fillPoly(d,[np.array([[776,400],[815,320],[890,235],[1000,235],[1000,380],[1040,560],[776,560]])],0); cv2.rectangle(d,(920,300),(1290,700),0,-1)
d=cv2.erode(d,np.ones((3,3),np.uint8)); r=np.random.default_rng(4); c=np.zeros((H,W),np.float32)
def duv(x0,x1,ust0,ust1,alt0,alt1):
    for k in range(1,9):
        t=k/9; p=[]
        for X in range(x0,x1+1,14):
            s=(X-x0)/(x1-x0); u=ust0+(ust1-ust0)*s; b=alt0+(alt1-alt0)*s; p.append([X,int(u+(b-u)*t+r.normal(0,.35))])
        cv2.polylines(c,[np.array(p)],False,.6,1,cv2.LINE_AA)
        for _ in range(2):
            X=int(r.uniform(x0+30,x1-30)); s=(X-x0)/(x1-x0); u=ust0+(ust1-ust0)*s; b=alt0+(alt1-alt0)*s; g=(b-u)/9; Y=u+(b-u)*t; cv2.line(c,(X,int(Y)),(X,int(Y+g)),.5,1,cv2.LINE_AA)
duv(622,1290,66,-30,455,560); duv(470,620,30,66,520,455)
c=cv2.GaussianBlur(c,(0,0),.6)*cv2.GaussianBlur(d.astype(np.float32),(0,0),1); yy,xx=np.mgrid[:H,:W]
c*=np.clip((1270-xx)/70,0,1)*np.clip((yy-45)/25,0,1); mur=np.array([70,100,130]); im=(im*(1-c[...,None])+mur*c[...,None]).astype(np.uint8)
cv2.imwrite(K+'2-4-hik.png',im)
# 4) bardağın arkasında kalan pencere pervazını duvar dokusuyla kapat
q=np.array([(118,212),(230,158),(330,132),(410,148),(432,176),(396,190),(385,198),(345,183),(300,190),(292,208),(248,212),(240,236),(196,258),(185,288),(158,302),(148,330),(146,372),(116,372)])/6+[800,300]
B=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(B,[(q*4).astype(np.int32)],255); B=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA)[...,None]/255.
im=(np.roll(im,56,1)*B+im*(1-B)).astype(np.uint8); cv2.imwrite(K+'2-4-hik.png',im)
