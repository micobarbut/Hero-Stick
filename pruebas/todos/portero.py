# portero: el casco de la lámina entra en el mismo método. Datos medidos a mano sobre las láminas
from base import *; from scipy import ndimage as nd
KF={'n':'13e873ab','m':'4e0b0a9e','j':'20d02bab','a':'2686e973'}
# esquinas de la visera (atrás-arriba, delante-arriba, atrás-abajo, delante-abajo), ojos, boca, mentón y coronilla
K={'n':dict(F=dict(TL=(132,156),TR=(244,156),BL=(138,206),BR=(238,206),e1=(163,188),e2=(211,188),bo=(187,217),ja=(188,232),ch=(188,253),co=(185,95.5)),
 S=dict(tb=(496,156),tf=(560,155),bb=(501,205.5),e=(529,187),bo=(538.5,217),ja=(550,233),ch=(538,251),co=(490,103)),
 Q=dict(tn=(1026.7,518),tf=(1200,536.7),bn=(1036.7,620),e1=(1100,573),e2=(1158,586.7),bo=(1128,641.7),ja=(1160,668),ch=(1137,708),co=(1063,420)),B=(747.3,102)),
'm':dict(F=dict(TL=(152,97.5),TR=(242,97.5),BL=(157,135),BR=(238,135),e1=(178,124),e2=(216,124),bo=(193.4,148.6),ja=(197,160),ch=(196.5,178),co=(195,51.5)),
 S=dict(tb=(492,99),tf=(545,97.5),bb=(499,135),e=(522,123.5),bo=(528,151),ja=(534,165.5),ch=(529,179),co=(486.5,54)),
 Q=dict(tn=(1028,488),tf=(1175,482),bn=(1039.5,570),e1=(1086,537.6),e2=(1138,545),bo=(1109,596),ja=(1130,617),ch=(1121,655),co=(1043,397.6)),B=(749.5,52)),
'j':dict(F=dict(TL=(157,57),TR=(231,57),BL=(160,88.7),BR=(227,88.7),e1=(180,78),e2=(208,78),bo=(192.6,99.3),ja=(193.4,105.6),ch=(194.6,122),co=(192.6,18.7)),
 S=dict(tb=(482,56.5),tf=(525,54),bb=(484,86.7),e=(505,74),bo=(511.7,96.5),ja=(515.7,107.6),ch=(511,121),co=(475.5,20)),
 Q=dict(tn=(1023,473),tf=(1159,478),bn=(1032,546.6),e1=(1084,514),e2=(1130,523),bo=(1101,567.4),ja=(1125,586),ch=(1112.6,625),co=(1032,397.6)),B=(754,18)),
'a':dict(F=dict(TL=(156.4,50),TR=(232,50),BL=(160,82),BR=(227,82),e1=(177.7,71),e2=(209,71),bo=(193.4,95.7),ja=(193.4,97.3),ch=(193.4,117.4),co=(192.6,14)),
 S=dict(tb=(478.7,50),tf=(525,50.5),bb=(481.4,81),e=(503,70),bo=(507.8,91.8),ja=(515,99.7),ch=(509.8,118),co=(475.5,14.7)),
 Q=dict(tn=(1021,470.6),tf=(1160,469),bn=(1028,543.6),e1=(1080.5,514),e2=(1129,523),bo=(1105,567.4),ja=(1127.5,586),ch=(1118,627),co=(1034,396)),B=(754,14))}
AXS={'n':488,'m':478,'j':472,'a':468}
def medk(id):
    e=id[-1]; D=K[e]; F,S,Q=D['F'],D['S'],D['Q']; k=272/(F['ch'][1]-F['co'][1]); kS=k*(1+(k*0+(F['ch'][1]-F['co'][1])/(S['ch'][1]-S['co'][1])-1)*.5); kQ=272/(Q['ch'][1]-Q['co'][1])
    return dict(f=KF[e],F=[F['e1'],F['e2'],F['bo'],F['bo'],F['ch'],F['TL'],F['TR']],S=[S['e'],S['e'],S['bo'],S['bo'],S['ch'],S['tb'],S['tf']],Q=[Q['e1'],Q['e2'],Q['bo'],Q['bo'],Q['ch'],Q['tn'],Q['tf']],B=[D['B'][0],F['e1'][1],1],cF=[],cQ=[],cS=[],cB=[],k=dict(F=k,S=kS,Q=kQ,B=k))
def cortak(id,v):
    from corta import lab
    e=id[-1]; im=cv2.imread(U+KF[e]+'-image.png'); d=medk(id); k=d['k'][v]; D=K[e]; co=D[v]['co'] if v!='B' else D['B']; Z=5 if k>1.4 else 2
    y0=max(0,int(co[1]-14/k)); y1=int(co[1]+330/k); cx=D[v]['ch'][0] if v=='F' else D['B'][0] if v=='B' else D[v]['tb' if v=='S' else 'tn'][0]; x0,x1=int(cx-160/k),int(cx+(160 if v!='Q' else 215)/k)
    if v=='Q': y0=max(y0,{'n':417,'m':384,'j':391,'a':392}[e])
    x1=min(x1,im.shape[1]); A=cv2.resize(im[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); L=lab(A); H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=x0+(xx+.5)/Z-.5; Y=y0+(yy+.5)/Z-.5
    lb=lab(np.uint8(np.median(im[:10].reshape(-1,3),0)[None,None]))[0,0]; ch=np.hypot(L[...,1]-128,L[...,2]-128); hue=np.degrees(np.arctan2(L[...,2]-128,L[...,1]-128))
    fo=np.linalg.norm((L-lb)*[.55,1.5,1.5],axis=-1)<14; l,n=nd.label(fo); q=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0}; f=np.isin(l,list(q)); f=nd.binary_dilation(f,iterations=max(1,Z//2)); fig=~f
    piel=(ch>18)&(L[...,0]>120)&(hue>30)&(hue<85); tela=((ch>10)&(hue<32)&(hue>-40)&(L[...,0]<125))
    yb=co[1]+(200 if v!='B' else 195)/k   # por debajo de aquí la piel es cuello
    lp,n=nd.label(nd.binary_erosion(piel,iterations=1)); fuera=np.zeros((H,W),bool)
    for j in range(1,n+1):
        w=lp==j; a=w.sum()*(k/Z)**2
        if a<25: continue
        cyc=(Y[w].max()); cxc=X[w].mean()
        if v=='F': cu=Y[w].mean()>D['F']['ch'][1]-22/k
        elif v=='B': cu=abs(cxc-D['B'][0])<45/k and Y[w].mean()>co[1]+170/k
        else: cu=cxc<D[v]['ch'][0]-20/k and cyc>co[1]+225/k
        if cu: fuera|=nd.binary_dilation(w,iterations=2)
    fuera|=nd.binary_opening(tela&(Y>yb+20/k),iterations=2); fuera|=Y>co[1]+(300 if v!='F' else 279)/k
    if v=='F': c_=D['F']['ch']; fuera|=(Y>c_[1]-15/k)&(np.abs(X-c_[0])>34/k)
    m=fig&~fuera; r=max(2,int(round(3.4*Z/k))); el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); g=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,el)>0; l,n=nd.label(g); b=np.bincount(l.ravel()); b[0]=0; g=l==b.argmax(); m=nd.binary_dilation(g,iterations=max(1,int(round(3.2*Z/k))),mask=m); m=nd.binary_fill_holes(m)
    pi=np.median(L[piel&(Y<yb)&(L[...,0]>185)],0) if v!='B' else np.array([200.,140,160]); o=dict(piel=pi,pelo=np.array([42.,129,131]),es_pelo=(L[...,0]<70)&(ch<14),pm=m&False,pol=fuera,k=k,es_pelo_=m)
    return A,L,m,X,Y,Z,k,o
if __name__=='__main__':
    o=[]
    for e in ED:
        for v in 'FQSB':
            A,L,m,X,Y,Z,k,_=cortak('1'+e,v); z=A.copy(); z[~m]=(z[~m]*.35+np.array([60,170,60])*.65).astype(np.uint8); s=560/340*k/Z; z=cv2.resize(z,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)[:560,:620]; o.append(cv2.copyMakeBorder(z,0,560-z.shape[0],0,620-z.shape[1],cv2.BORDER_CONSTANT))
    cv2.imwrite('/tmp/po.png',np.vstack([np.hstack(o[i:i+4]) for i in range(0,16,4)]))
