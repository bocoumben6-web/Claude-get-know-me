# Lavish Foto-Look (Beanie-Shoot 09.12.2026): Retusche von Hautunreinheiten in markierten Gesichtsflaechen + Grading.
# Aufruf: python3 edit.py <ausgabeordner> <ordner mit 01.png ...>. ROIS sind pro Foto von Hand gesetzt.
import cv2, numpy as np, sys, os
W=sys.argv[2].rstrip('/')+'/'  # Ordner mit 01.png ... 10.png (aufrecht gedreht)
OUT=sys.argv[1]
ROIS={
 1:[[(780,930),(900,930),(920,1150),(800,1150)]],
 2:[[(1000,1060),(1250,1060),(1250,1265),(1070,1265),(1060,1180),(1000,1150)],[(1060,1270),(1250,1260),(1260,1420),(1170,1440),(1080,1380)]],
 3:[[(760,1278),(1090,1262),(1120,1400),(1110,1560),(950,1600),(800,1560),(740,1470)],
    [(900,1130),(1110,1110),(1120,1280),(900,1280)],[(540,1290),(690,1290),(705,1430),(530,1430)]],
 5:[[(830,880),(1000,880),(1010,1060),(1080,1060),(1080,1120),(900,1140),(840,1060)]],
 6:[[(640,760),(760,750),(770,920),(650,920)]],
 9:[[(760,910),(880,900),(890,1040),(780,1040)]],
 10:[[(600,890),(760,880),(770,1060),(620,1060)]],
}
TB,TD=11,14
def retouch(img,polys,dbg):
    h,w=img.shape[:2]; roi=np.zeros((h,w),np.uint8)
    for p in polys: cv2.fillPoly(roi,[np.array(p,np.int32)],255)
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB); L=lab[...,0].astype(np.float32)
    bg=cv2.medianBlur(lab[...,0],25).astype(np.float32); d=cv2.GaussianBlur(L-bg,(0,0),1.3)
    cand=(((d>TB)|(d<-TD))&(roi>0)).astype(np.uint8)
    n,lbl,st,_=cv2.connectedComponentsWithStats(cand,8)
    m=np.zeros((h,w),np.uint8)
    for i in range(1,n):
        x,y,bw,bh,a=st[i]
        if 6<=a<=220 and max(bw,bh)<=3.2*max(1,min(bw,bh)) and max(bw,bh)<=28: m[lbl==i]=255
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    inp=cv2.inpaint(img,m,6,cv2.INPAINT_TELEA)
    # add back fine texture so skin doesn't look plastic
    tex=img.astype(np.float32)-cv2.GaussianBlur(img,(0,0),1.2).astype(np.float32)
    inp=np.clip(inp.astype(np.float32)+0.35*tex,0,255)
    a=cv2.GaussianBlur(m,(0,0),2).astype(np.float32)[...,None]/255
    out=(img*(1-a)+inp*a).astype(np.uint8)
    if dbg is not None:
        v=img.copy(); v[m>0]=(0,0,255); cnt,_=cv2.findContours(roi,0,2); cv2.drawContours(v,cnt,-1,(0,255,0),2)
        cv2.imwrite(dbg,v)
    return out,int((m>0).sum())
def grade(img,seed):
    f=img.astype(np.float32)/255
    lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(lab)
    # neutralise tungsten warmth a bit, desaturate
    B=B-0.32*np.clip(np.mean(B[L>60]),0,None)  # pull the warm cast toward neutral
    A=A-0.15*np.mean(A[L>60])
    A*=0.88; B*=0.88
    # cool shadows
    sh=np.clip(1-L/45,0,1); B-=3*sh
    # S-curve: deeper blacks, keep details
    x=L/100; y=x+0.18*np.sin(np.pi*(x-0.5))*0.0  # placeholder
    y=np.where(x<0.5, 0.5*((2*x)**1.18), 1-0.5*((2*(1-x))**1.12))
    y=0.015+0.975*y  # tiny lift so blacks keep detail
    L=y*100
    f=cv2.cvtColor(cv2.merge([L,A,B]),cv2.COLOR_LAB2BGR)
    h,w=f.shape[:2]
    # subtle vignette
    yy,xx=np.mgrid[0:h,0:w]; r=np.sqrt(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)
    f*=(1-0.12*np.clip(r-0.55,0,1)**1.5)[...,None]
    # 35mm grain (luma), stronger in midtones
    rng=np.random.default_rng(seed); g=rng.normal(0,1,(h,w)).astype(np.float32)
    g=cv2.GaussianBlur(g,(0,0),0.7); g/=g.std()
    lum=f.mean(2); amt=0.022*(0.45+np.clip(1-np.abs(lum-0.45)*1.6,0,1))
    f+= (g*amt)[...,None]
    return np.clip(f*255,0,255).astype(np.uint8)
os.makedirs(OUT,exist_ok=True); os.makedirs(W+'dbg',exist_ok=True)
names=['5401','5420','5410','5393','5362','5376','5350','5335','5343','5352']
for i in range(1,11):
    img=cv2.imread(W+f'{i:02d}.png')
    if img.shape[1]!=1512: 
        s=1512/img.shape[1]; 
        if i in ROIS: ROIS[i]=[[(int(x*s),int(y*s)) for x,y in p] for p in ROIS[i]]
        img=cv2.resize(img,(1512,2016),interpolation=cv2.INTER_AREA)
    n=0
    if i in ROIS: img,n=retouch(img,ROIS[i],W+f'dbg/{i:02d}.jpg')
    out=grade(img,i)
    cv2.imwrite(os.path.join(OUT,f'lavish-{i:02d}-IMG_{names[i-1]}.jpg'),out,[cv2.IMWRITE_JPEG_QUALITY,95])
    print(i,'retouched px',n)
