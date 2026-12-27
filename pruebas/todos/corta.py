# recorte general de la cabeza (pelo de cualquier color, coletas y trenzas aparte)
from base import *; from scipy import ndimage as nd
def lab(a): return cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
COLA={3,8}
AJ={('3j','Q'):dict(dentro=[[(1022,290),(1034,292),(1033,306),(1022,303)]]),('8j','F'):dict(dentro=[[(229.5,112),(236,106),(241,100),(243.5,118),(243,138),(236,137.5),(229.5,132)]])}   # ajustes a mano: (id,v) -> dict(fuera=[polígonos], dentro=[polígonos])
def raster(P,sh,x0,y0,Z):
    z=np.zeros(sh,np.uint8)
    for p in P: cv2.fillPoly(z,[np.round((np.array(p,float)-[x0,y0])*Z).astype(np.int32)],1)
    return z>0
_c={}
def corta(id,v):
    if (id,v) in _c: return _c[id,v]
    im=lam(id); d=med(id); k=d['k'][v]; i=int(id[:-1]); Hh,Ww=im.shape[:2]
    if v=='B': cx,cy=d['B'][0],d['B'][1]
    else: cx=(d[v][0][0]+d[v][1][0])/2 if v=='F' else d[v][5][0]+(20 if v=='S' else 40)/k; cy=(d[v][0][1]+d[v][1][1])/2
    izq,der,ar,ab=[q/k for q in ((225 if i in COLA and v!='B' else 215 if v=='S' and i==10 else 170),(170 if v!='S' else 158),195,(260 if i in COLA else 175))]; 
    if v=='Q' and k<1.2: izq,der=205/k,205/k; ar=215/k
    x0,x1,y0,y1=max(0,int(cx-izq)),min(Ww,int(cx+der)),max(0,int(cy-ar)),min(Hh,int(cy+ab)); Z=max(2,int(round(4/(1.6/k)/1.0))) if k>1.2 else 2; Z=5 if k>1.2 else 2
    A=cv2.resize(im[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); L=lab(A); H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=x0+(xx+.5)/Z-.5; Y=y0+(yy+.5)/Z-.5
    bg=cv2.GaussianBlur(np.median(np.r_[im[:10].reshape(-1,3),im[:,:6].reshape(-1,3)],0)[None,None].astype(np.float32),(1,1),0); lb=lab(np.uint8(bg))[0,0]; db=np.linalg.norm((L-lb)*[.55,1.5,1.5],axis=-1); cla=lb[0]>190
    fo=db<(14 if not cla else 9); l,n=nd.label(fo); b=np.bincount(l.ravel(),minlength=n+1); b[0]=0; s=np.zeros((H,W),bool); s[0]=s[:int(H*.5),0]=s[:int(H*.5),-1]=True; q=set(np.unique(l[s]))-{0}; me=k*Z  # píxeles -> mm
    f=np.isin(l,list(q)); ojos=np.zeros((H,W),bool)
    if v!='B':
        for p in d[v][:2]+[d[v][3]]: ojos|=((X-p[0])*k/24)**2+((Y-p[1])*k/22)**2<1
    f|=fo&(b[l]>(16 if not cla and i not in (4,14,10) else 5)*(Z/k)**2)&~ojos&((Y>cy) if i in (107,5,7,9,11) else True); f=nd.binary_dilation(f,iterations=max(1,Z//2),mask=db<(32 if not cla else 60)); fig=~f
    pol=raster(d['c'+v],(H,W),x0,y0,Z)
    pol|=Y>(d['F'][4][1]+14/k if v=='F' else d['B'][1]+100/k if v=='B' else d[v][4][1]+18/k)
    # colores: piel (mejilla) y pelo (coronilla)
    m1=lambda p,r:np.median(L[((X-p[0])**2+(Y-p[1])**2)<(r/k)**2],0)
    if v=='B': _,_,_,_,_,_,_,o_=corta(id,'F'); piel,pelo=o_['piel'],o_['pelo']
    else:
        p=d[v]; ce=[((p[0][0]*.62+p[5][0]*.38),p[2][1]) if v!='F' else ((p[0][0]+p[5][0])/2+4/k,p[2][1]+2/k),(p[4][0]*.6+p[5][0]*.4,p[3][1])]; ce+=[(p[0][0]*.9+p[5][0]*.1,p[2][1]*.8+p[3][1]*.2),(p[0][0],p[3][1])]; piel=max([m1(c,4.5) for c in ce],key=lambda t:t[0])
        if v!='F':
            pF=corta(id,'F')[7]['piel']; piel=pF if np.linalg.norm((piel-pF)*[.6,1.3,1.3])>10 else piel
        h=fig&(Y<cy-52/k)&(np.abs(X-(p[5][0]+(50 if v=='Q' else 25)/k if v!='F' else cx))<45/k)&(L[...,0]>30); pelo=np.median(L[h],0)
    dp=np.min([np.linalg.norm((L-piel*[a,b_,b_])*[.4,1.4,1.4],axis=-1) for a,b_ in ((1,1),(.86,1.02),(.74,1.03))],0); dh=np.min([np.linalg.norm((L-[pelo[0]*a,128+(pelo[1]-128)*c,128+(pelo[2]-128)*c])*[.4,1.4,1.4],axis=-1) for a,c in ((.5,.8),(.72,1),(1,1),(1.2,1.),(1.4,.9))],0)
    tinta=L[...,0]<(40 if i in (4,8,10,14) else 28); ch=np.hypot(L[...,1]-128,L[...,2]-128); hue=np.degrees(np.arctan2(L[...,2]-128,L[...,1]-128))
    osc=i in (7,9,11,107,3,5)
    es_piel=(dp<dh)&(L[...,0]>85)&(ch>14)&(ch<66)&~tinta; tela=((hue<24)&(ch>22)&(L[...,0]<110))|((hue>-120)&(hue<-40)&(ch>14)&(i==7))|((ch>58)&(L[...,0]>130)&(hue>50)&(i not in (4,8))&((np.abs(X-cx)<62/k)|(Y>cy+110/k) if v=='B' and i==10 else True))
    if v!='B' and i in (4,8,10,14): es_piel|=(ch<45)&(ch>20)&(L[...,0]>122)&(hue<50)&(hue>18)&(Y>d[v][5][1]+13/k)&(Y<d[v][4][1]+40/k)&((X>d[v][5][0]-22/k) if v!='F' else np.abs(X-cx)<36/k)&~tela
    if v=='B': es_piel|=(hue<53)&(hue>10)&(L[...,0]>118)&(ch>18)&(Y>cy+30/k)&((np.abs(X-cx)>28/k) if i==8 else True)&(ch<58)&(np.abs(X-cx)<52/k)
    es_pelo=fig&~es_piel&~tela&((dh<(26 if osc else 30)) if not osc else (L[...,0]<100)&(ch<24))
    yb={'F':d['F'][4][1]-24/k,'B':d['B'][1]+30/k}.get(v,d[v][5][1]-4/k if v!='B' else 0); it=lambda t:max(1,int(round(t*Z/k)))
    # cuello: lo que cae dentro del corte y es piel o tela; el pelo que cuelga por delante se queda
    pm=nd.binary_opening(es_pelo,iterations=it(1.7)); pm=nd.binary_dilation(pm,iterations=it(1.7),mask=es_pelo)
    lp,n=nd.label(pm); b=np.bincount(lp.ravel(),minlength=n+1); b[0]=0; arr=set(np.unique(lp[(Y<cy-30/k)&pm]))-{0}; ok=np.isin(lp,list(arr))
    if i in (8,10,14):   # trenza, rizos y mechones claros son trozos separados por tinta: se encadenan
        ax=d['F'][4][0] if v=='F' else cx; nX=np.abs(X-ax); lad=(X<d[v][5][0]+4/k)|((i==10)&(X>d[v][4][0]+(2 if v=='Q' else -60)/k)) if v in 'QS' else (nX>(34 if v=='F' else 40)/k)|((v=='B')&(i==8)&(nX<26/k))
        if (i,v)==(8,'F'): tr=nd.binary_opening((L[...,0]>45)&(hue>8)&(hue<52)&(ch>18)&(L[...,0]<165)&fig&(Y<d['F'][4][1]+(18 if id=='8n' else 34)/k)&(nX>36/k)&(db>26),iterations=it(1.)); pm|=tr; es_piel&=~tr; tela&=~tr; lp,n=nd.label(pm); b=np.bincount(lp.ravel(),minlength=n+1); b[0]=0
        zo=pm&~tela&lad&((Y<d[v][4][1]+(75 if v=='Q' else 60)/k) if i!=8 and v!='B' else True); lz,n=nd.label(zo)
        for _ in range(9):
            q=set(np.unique(lz[nd.binary_dilation(ok,iterations=it(3.4 if (i,v) not in ((8,'F'),(10,'B'),(10,'F')) else 14))]))-{0}; w=ok|np.isin(lz,list(q))
            if w.sum()==ok.sum(): break
            ok=w
    if v=='B':
        W=(42 if id=='14m' else 38 if id[-1] in 'nm' or i in (107,3,8,10,5) else 46)/k; bc=min(P[1] for P in d['cB'][0]) if d['cB'] else cy+60/k; pol=(es_piel&(np.abs(X-cx)<W)&(Y>cy+22/k))|((Y>bc+(20 if id[-1]=='n' else 10)/k)&((np.abs(X-cx)<62/k) if i==10 else True))|(Y>bc+55/k)|((Y>bc-3/k)&(np.abs(X-cx)<(W if i not in (107,5) else 999)))
    if v=='B': pol|=nd.binary_dilation(tela&(Y>cy+(30 if i!=10 else 75)/k),iterations=it(2.2)) if i!=8 else tela&(Y>cy+30/k)
    else:   # el lóbulo de la oreja no se corta
        e_=es_piel&(((X-d[v][5][0])*k/19)**2+((Y-d[v][5][1]-5/k)*k/36)**2<1); le,n=nd.label(nd.binary_opening(e_,iterations=1)); 
        for j in range(1,n+1):
            w=le==j
            if w.sum()>30 and (w&pol).sum()<.45*w.sum(): pol&=~nd.binary_dilation(w,iterations=2,mask=e_)
    if v=='F':   # de frente, la línea de la mandíbula separa sola la cara del cuello
        lf,n=nd.label(nd.binary_erosion(es_piel&(L[...,0]>120),iterations=2)); j=lf[((X-d['F'][3][0])**2+(Y-d['F'][3][1]-9/k)**2)<(4/k)**2]; j=np.bincount(j[j>0]) if (j>0).any() else None
        if j is not None:
            w=lf==j.argmax()
            if Y[w].max()<d['F'][4][1]+3/k: pol&=~nd.binary_dilation(w,iterations=3,mask=es_piel)
    if osc:   # las líneas del hombro y del cuello no son pelo
        gr=nd.binary_opening(ok,iterations=it(4.4 if i==3 else 3.0)); cer=nd.binary_dilation(gr,iterations=it(6),mask=ok); ok&=~(pol&~cer)
        if i in (7,9,11): ok&=~(pol&(Y>(d['F'][4][1]-4/k if v=='F' else d['B'][1]+95/k if v=='B' else d[v][4][1]+12/k)))
    if v!='B':   # la sombra del cuello pegada al corte también es cuello
        so=es_piel&(L[...,0]<piel[0]-13)&(Y>d[v][5][1]+(16 if v!='F' else 40)/k); g=nd.binary_dilation(pol,iterations=it(13),mask=so|pol); pol=g
    if v!='B':   # piel suelta bajo la oreja y entre mechones: es cuello
        lk,n=nd.label(nd.binary_opening(es_piel&~pol,iterations=it(.8))); bk=np.bincount(lk.ravel(),minlength=n+1) if i!=10 or v!='S' else np.r_[0,1]; lk=lk if i!=10 or v!='S' else lk*0; bk[0]=0; pr=bk.argmax(); er=((X-d[v][5][0])*k/16)**2+((Y-d[v][5][1]-5/k)*k/33)**2<1; suel=(lk>0)&(lk!=pr)&(Y>d[v][5][1]+(22 if v!='F' else 1e3)/k)&~er; suel=nd.binary_dilation(suel,iterations=it(1.2),mask=es_piel); q=np.array(nd.center_of_mass(np.ones(1))) if 0 else None; ls,ns=nd.label(suel); mal=[j for j in range(1,ns+1) if (d[v][5][0]-40/k)<X[ls==j].mean()<(d[v][5][0]+(60 if v=='Q' else 32)/k)]; pol|=np.isin(ls,mal)
    cara=fig&~pol&~pm; nuc=ok&(~pol|(b[lp]>0)); if_=nuc|(fig&~pol)
    # tinta del contorno del pelo que cuelga dentro del corte
    ti=pol&fig&~es_piel&~tela&(nd.distance_transform_edt(~(ok&pol))<4.2*Z/k)&(L[...,0]<(70 if osc else 95))&((ch<13) if osc else True); tc=(L[...,0]<62)&(nd.distance_transform_edt(~nd.binary_opening(cara&es_piel,iterations=it(1.5)))<4.8*Z/k)&pol if v!='B' else tinta&False; m=if_|ti|tc; m&=fig
    if v!='B':
        e_=(L[...,0]>85)&(ch>14)&fig&~m&(((X-d[v][5][0])*k/18)**2+((Y-d[v][5][1]-6/k)*k/33)**2<1); le,n=nd.label(e_); b=np.bincount(le.ravel(),minlength=n+1); b[0]=0
        for j in range(1,n+1):
            if b[j]<75*(Z/k)**2 and (nd.binary_dilation(le==j,iterations=2)&m).sum()>.25*np.sqrt(b[j])*4: m|=le==j
    if cla: bl=(L[...,0]>150)&(ch<13)&~ojos&fig; lz,n=nd.label(bl); bl=np.isin(lz,list(set(np.unique(lz[nd.binary_dilation(f,iterations=3)]))-{0})); m&=~nd.binary_dilation(bl,iterations=it(.6),mask=(L[...,0]>105)&(ch<16)&~ojos)
    if i in (4,8,10,14): gz=nd.binary_opening((np.linalg.norm((L-lb)*[.35,1.5,1.5],axis=-1)<13)&(ch<17)&(L[...,0]>60)&~ojos&((Y<cy-30/k)|(v=='B')),iterations=1); gz=nd.binary_dilation(gz,iterations=2)&(ch<24)&(L[...,0]>50); m&=~gz; f|=gz
    h=nd.binary_fill_holes(m)&~m&~f; lh,n=nd.label(h); bh=np.bincount(lh.ravel(),minlength=n+1); bh[0]=0; m|=h&(bh[lh]<(260 if v=='B' else 40)*(Z/k)**2)
    o=dict(es_pelo_=pm|es_pelo|tinta,piel=piel,pelo=pelo,es_pelo=es_pelo,pm=ok,pol=pol,k=k)
    for z in AJ.get((id,v),{}).get('fuera',[]): m&=~raster([z],(H,W),x0,y0,Z)
    for z in AJ.get((id,v),{}).get('dentro',[]): m|=raster([z],(H,W),x0,y0,Z)&fig
    m=nd.binary_opening(m,iterations=1); lb_,n=nd.label(m); b=np.bincount(lb_.ravel()); b[0]=0; m=lb_==b.argmax(); a=nd.binary_fill_holes(m)&~m; l,n=nd.label(a); b=np.bincount(l.ravel(),minlength=n+1); m|=a&(b[l]<16*(Z/k)**2)
    _c[id,v]=(A,L,m,X,Y,Z,k,o); return _c[id,v]
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else [f'{i}{e}' for e in ED for i in IDS]; T=int(sys.argv[2]) if len(sys.argv)>2 else 300; o=[]
    for id in ids:
        for v in 'FQSB':
            A,L,m,X,Y,Z,k,_=corta(id,v); z=A.copy(); z[~m]=(z[~m]*.35+np.array([60,170,60])*.65).astype(np.uint8); s=T/390*k/Z; z=cv2.resize(z,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)[:T,:T]; z=cv2.copyMakeBorder(z,0,T-z.shape[0],0,T-z.shape[1],cv2.BORDER_CONSTANT); cv2.putText(z,id+v,(4,T-6),0,.5,(0,255,255),1); o.append(z)
    n=8; o+=[o[0]*0]*(-len(o)%n); cv2.imwrite('/tmp/co.png',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
