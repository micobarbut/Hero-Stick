# 1) recorta la cabeza de cada vista: fuera fondo, cuello y camiseta; dentro toda la tinta del contorno
import sys; sys.path[:0]=['/home/claude/t/p26']; import cv2,numpy as np,med; from scipy import ndimage as nd
P='/home/claude/t/p26/'; CAJA=dict(n=dict(F=(100,80,285,268),S=(355,88,525,262),B=(598,92,775,266),Q=(775,42,1072,350)),m=dict(F=(112,15,252,165),S=(388,13,520,158),B=(608,15,748,162),Q=(772,10,1076,330)),k=dict(F=(115,5,255,145),S=(388,2,515,142),B=(616,5,746,142),Q=(772,6,1077,330)),j=dict(F=(115,2,250,137),S=(386,2,514,134),B=(618,2,746,134),Q=(772,6,1077,330)),a=dict(F=(125,0,262,140),S=(434,0,562,130),B=(688,0,818,132),Q=(902,5,1230,340)))
def lab(a): return cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
def comp(m,semillas=None,mn=0):
    l,n=nd.label(m); b=np.bincount(l.ravel(),minlength=n+1); b[0]=0
    if semillas is not None: q=set(np.unique(l[semillas]))-{0}; return np.isin(l,list(q))
    return b[l]>mn
def recorta(e,v,Z=None):
    im=cv2.imread(P+f'L{e}.png'); x0,y0,x1,y1=CAJA[e][v]; bg=np.median(im[0:30,560:600].reshape(-1,3),0); c=im[y0:y1,x0:x1]; Z=Z or (2 if v=='Q' else 5)
    A=cv2.resize(c,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); L=lab(A); H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; X=x0+(xx+.5)/Z-.5; Y=y0+(yy+.5)/Z-.5; d=med.D_[e]; p=d[v] if v!='B' else None
    lb=lab(np.uint8([[bg]]))[0,0]; ch=np.hypot(L[...,1]-128,L[...,2]-128); db=np.linalg.norm((L-lb)*[.7,1.3,1.3],axis=-1); fondo=(db<15); s=np.zeros((H,W),bool); s[0]=True; s[:int(H*.55),0]=True; s[:int(H*.55),-1]=True; f=comp(fondo,s&fondo); f|=comp(fondo&~f,mn=30*Z*Z/4 if v=='Q' else 6*Z*Z)&(L[...,0]>90); f=nd.binary_dilation(f,iterations=max(1,Z//2),mask=db<34)
    fig=~f
    hue=np.degrees(np.arctan2(L[...,2]-128,L[...,1]-128)); tela=((ch>66)&(L[...,0]>60))|((hue<42)&(ch>48)); piel=(ch>18)&(ch<60)&(L[...,0]>105)&(hue>38)&~tela
    tinta=(L[...,0]<34)
    # la piel de la cara y la del cuello están separadas por la línea de la mandíbula
    pi=nd.binary_opening(piel&fig,iterations=max(1,Z//2)); l,n=nd.label(pi)
    return A,L,fig,pi,l,n,tinta,X,Y,Z
CORTE={('n','Q'):[(889,299),(897,300),(912,308),(930,319),(948,327)],('n','S'):[(446,220),(451,220.5),(456,227),(463,234.5),(470,239)],('m','Q'):[(900,264),(908,263.5),(916,266),(929,277),(944,286)],('m','S'):[(456,115),(461,115.5),(464,121),(469,127),(476,132)]}
def cabeza(e,v,Z=None):   # RGBA de la cabeza sola y su posición en la lámina
    A,L,fig,pi,l,n,tinta,X,Y,Z=recorta(e,v,Z); H,W=L.shape[:2]; a=lambda x,y:(int((y-Y[0,0])*Z),int((x-X[0,0])*Z))
    if (e,v) in CORTE:
        z=np.zeros((H,W),np.uint8); cv2.polylines(z,[np.array([a(x,y)[::-1] for x,y in CORTE[e,v]],np.int32)],False,1,max(2,Z//2)); l,n=nd.label(pi&(z==0))
    ch=np.hypot(L[...,1]-128,L[...,2]-128); hue=np.degrees(np.arctan2(L[...,2]-128,L[...,1]-128)); tela=nd.binary_opening(((ch>66)&(L[...,0]>60))|((hue<40)&(ch>50)),iterations=Z); d=med.D_[e]; yb=(d['F'][4][1] if v=='F' else d['BC']-6 if v=='B' else (d[v][5][1]+ (12 if v=='S' else 25)))
    # cuello: piel bajo la mandíbula. Semilla: donde toca la camiseta o el borde de abajo
    tel=tela&(Y>yb); bajo=np.zeros((H,W),bool); bajo[-3:]=True; sem=(nd.binary_dilation(tel,iterations=3*Z)|bajo)&(Y>yb); q=set(np.unique(l[sem]))-{0}; cu=np.isin(l,list(q))
    for i in range(1,n+1):   # trozos sueltos de cuello separados por líneas del cuello o pelo
        if i in q: continue
        m=l==i
        if m.sum()<20*Z*Z/4: continue
        cy,cx=nd.center_of_mass(m); ym=Y[int(cy),0]; lim=d['F'][4][1]-1 if v=='F' else d['BC']-7 if v=='B' else 1e9
        if ym>lim and not (v=='B' and abs(X[0,int(cx)]-d['B'][0])>24): cu|=m; continue
        if v in 'QS' and (e,v)!=('a','Q') and ym>d[v][5][1]+(20 if v=='Q' else 11) and X[0,int(cx)]<d[v][5][0]+(48 if v=='Q' else 17): cu|=m
    return A,L,fig,l,cu,tel,tinta,X,Y,Z
def alfa(e,v,Z=None):
    A,L,fig,l,cu,tel,tinta,X,Y,Z=cabeza(e,v,Z); g=3.2 if v!='Q' else 6.; g*=Z
    pel=nd.binary_opening((L[...,0]<82)&(np.hypot(L[...,1]-128,L[...,2]-128)<16)&fig&~cu,iterations=int(round((1.4 if v!='Q' else 2.6)*Z)))   # pelo y barba: masas oscuras, no líneas
    cara=(l>0)&~cu; nuc=pel|cara; nuc=nd.binary_closing(np.pad(nuc,30),iterations=2*Z)[30:-30,30:-30]&~cu&~tel
    dc=nd.distance_transform_edt(~nuc); dn=nd.distance_transform_edt(~(cu|tel)); yo=(med.D_[e]['F'][5][1]+4 if v=='F' else med.D_[e]['BC']-12 if v=='B' else med.D_[e][v][5][1]+(8 if v=='S' else 14)); g=np.where(Y<yo,g*3,g*.62); m=fig&~cu&~tel&(dc<=g)&~((dc>dn+.2*g)&(L[...,0]>45)); m=nd.binary_opening(m,iterations=1); lb,n=nd.label(m); b=np.bincount(lb.ravel()); b[0]=0; m=lb==b.argmax(); m=nd.binary_fill_holes(m) if v!='x' else m
    return A,m,X,Y,Z
if __name__=='__main__':
    o=[]
    for e in 'nmkja':
        r=[]
        for v in 'FQSB':
            A,m,X,Y,Z=alfa(e,v); z=A.copy(); z[~m]=(90,150,60); s=440/max(z.shape[:2]); z=cv2.resize(z,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); r.append(cv2.copyMakeBorder(z,0,440-z.shape[0],0,440-z.shape[1],cv2.BORDER_CONSTANT))
        o.append(np.hstack(r))
    cv2.imwrite('/tmp/rec.png',np.vstack(o))
