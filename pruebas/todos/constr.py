# de las láminas a las cabezas fieles de todos: FIEL (json), h<id>.webp (dibujos), g<id>.webp (cara sin gesto), t<id>.webp (coleta o trenza)
import json,base64; sys_=__import__('sys'); sys_.path[:0]=['/home/claude/t/fiel']
from cola import *; from portero import medk,cortak,K as KP,AXS; from scipy.interpolate import RBFInterpolator
import importlib.util
S=1.6; C=512; N=16; EJE={'n':(22,50),'m':(17,38),'j':(13,33),'a':(13,34)}
def nitido(A,Z,v,k):
    if k<1.2: return A
    r=max(2,int(round(Z*.75))); B=cv2.GaussianBlur(A,(0,0),Z*.22).astype(np.float32); kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); L=cv2.cvtColor(np.clip(B,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); l=L[...,0]; er=cv2.erode(l,kk); di=cv2.dilate(l,kk); q=np.clip((l-er)/np.maximum(di-er,1),0,1); s=np.clip((q-.24)/.52,0,1); s=s*s*(3-2*s); w=np.clip((di-er-26)/40,0,1)*.85; L[...,0]=l*(1-w)+(er+(di-er)*s)*w; return cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
class Vista:
    def __init__(s,id,v,ref=None):
        i=int(id[:-1]); d=medk(id) if i==1 else med(id); s.id,s.v=id,v; e=id[-1]
        if i==1: A,L,m,X,Y,Z,kk,o=cortak(id,v); m0,c=m,None; s.o=o
        else: A,L,m0,X,Y,Z,kk,o=corta(id,v); m,c=cabeza(id,v); s.o=o; m=limpia(m,d,v,i,X,Y,Z,kk,o); m=junta(m,d,v,Y,Z,kk)
        A=castano(A,m0,o,L) if i==11 else A; A=nitido(A,Z,v,kk); s.A,s.m,s.X,s.Y,s.Z=A,m,X,Y,Z; F=d['F']; ey=(F[0][1]+F[1][1])/2; k=93/(F[4][1]-ey)
        ys=np.where(m.sum(1)>Z*2.2)[0]; s.top=Y[ys[0],0]; s.bot=Y[ys[-1],0]
        if i==1:   # el casco: coronilla a +157 mm y el eje en el centro de la cabeza
            D=KP[e]; s.k=kk; co=D[v]['co'] if v!='B' else D['B']; s.y0=co[1]+157/kk; s.H=0; zc=(D['S']['ch'][0]-AXS[e])*d['k']['S']; s.x0={'F':D['F']['ch'][0],'S':AXS[e],'Q':D['Q']['ch'][0]-zc*.707/kk,'B':D['B'][0]}[v]
        elif v=='F': s.k=k; s.y0=ey; s.H=F[4][1]-s.top; s.x0=F[4][0]
        elif v=='B': s.k=k*(1 if 0 else 1); s.y0=s.top+(ref.y0-ref.top) if i!=10 else d['B'][1]; s.x0=d['B'][0]
        else:
            ch=d[v][4][1]; eq=(d[v][0][1]+d[v][1][1])/2; w=0 if i in (10,) else .6; ka=93/(ch-eq); kb=k*ref.H/(ch-s.top); s.k=w*kb+(1-w)*ka; s.y0=ch-93/s.k; s.x0=d[v][5][0]+EJE[e][v=='Q']/s.k; s.inf=(round(ka,3),round(kb,3))
        s.ax=s.x0; xs=np.where(m.sum(0)>2)[0]; s.cx=((X[0,xs[0]]+X[0,xs[-1]])/2-s.ax)*s.k; s.cy=(s.y0-(s.top+s.bot)/2)*s.k; s.an=((X[0,xs[-1]]-X[0,xs[0]])*s.k,(s.bot-s.top)*s.k)
        s.col,s.sd=s.mapa(m,s.cx,s.cy); s.cel=c
        if c is not None and c.any():
            ys,xs=np.where(c); s.tcx=((X[0,xs.min()]+X[0,xs.max()])/2-s.ax)*s.k; s.tcy=(s.y0-(Y[ys.min(),0]+Y[ys.max(),0])/2)*s.k; s.tan=((X[0,xs.max()]-X[0,xs.min()])*s.k,(Y[ys.max(),0]-Y[ys.min(),0])*s.k); s.tcol,s.tsd=s.mapa(c,s.tcx,s.tcy,St)
        if v!='B' and i!=1:   # donde el recorte dejó piel sin contorno, se repone la línea
            lb=lab(s.col); W=s.cy-(np.arange(C)+.5-C/2)[:,None]/S; pi=o['piel']; pl=np.linalg.norm((lb-pi)*[.55,1.2,1.2],axis=-1)<26; ed=pl&(s.sd>1.2)&(s.sd<3.4); cerca_=cv2.GaussianBlur(ed.astype(np.float32),(0,0),2.2); den=cv2.GaussianBlur(((s.sd>1.2)&(s.sd<3.4)).astype(np.float32),(0,0),2.2); w=np.clip((cerca_/np.maximum(den,1e-3)-.35)/.3,0,1)*np.clip((3.1-s.sd)/.8,0,1)*np.clip((-(52 if v!='F' else 30)-W)/12,0,1); s.col=(s.col*(1-w[...,None])+np.array([22,15,19.])*w[...,None]).astype(np.uint8)
        g=nd.binary_opening(np.pad(s.sd>0,20),structure=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)).astype(bool))[20:-20,20:-20]; s.masa=nd.distance_transform_edt(g)/S; s.g=g
    def mapa(s,m,cx,cy,E=S):
        X,Y,Z=s.X,s.Y,s.Z; gx,gy=np.meshgrid(np.arange(C),np.arange(C)); mx=(gx+.5-C/2)/E+cx; my=cy-(gy+.5-C/2)/E; px=(((mx/s.k+s.ax)-X[0,0])*Z).astype(np.float32); py=(((s.y0-my/s.k)-Y[0,0])*Z).astype(np.float32)
        me=nd.binary_erosion(m,iterations=max(1,Z//2)); ix=nd.distance_transform_edt(~me,return_distances=False,return_indices=True); col=s.A[ix[0],ix[1]]; esc=Z/(s.k*E)
        if esc>1.2: col=cv2.GaussianBlur(col,(0,0),esc*.38)
        col=cv2.remap(col,px,py,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); mp=np.pad(m,1); sd=((nd.distance_transform_edt(mp)-nd.distance_transform_edt(~mp))[1:-1,1:-1])*s.k/Z; sd=cv2.GaussianBlur(sd.astype(np.float32),(0,0),max(.8,Z*.35)); sd=cv2.remap(sd,px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-40); sd[(px<0)|(py<0)|(px>m.shape[1]-1)|(py>m.shape[0]-1)]=-40; return col,sd
    def mm(s,p): return ((p[0]-s.ax)*s.k,(s.y0-p[1])*s.k)
    def hondo(s,P):
        u=((P[:,0]-s.cx)*S+C/2); w=((s.cy-P[:,1])*S+C/2); d=cv2.remap(s.masa.astype(np.float32),u.astype(np.float32)[None],w.astype(np.float32)[None],cv2.INTER_LINEAR,borderValue=0)[0]; return 72*np.sqrt(np.clip(1-(1-np.minimum(1,d/70))**2,0,1))
    def borde(s,y,lado):
        ys=np.where(s.g.sum(1)>12)[0]; j=int(np.clip((s.cy-y)*S+C/2,ys[0]+4,ys[-1]-4)); x=np.where(s.g[j])[0]; return ((x[-1] if lado>0 else x[0])+.5-C/2)/S+s.cx,y
    def rayo(s,cx,cy,ang):   # hasta dónde llega la silueta lisa en una dirección
        r=np.arange(0,260,.5); u=((cx+r*np.cos(ang)-s.cx)*S+C/2).astype(int); w=((s.cy-cy-r*np.sin(ang))*S+C/2).astype(int); ok=(u>=0)&(u<C)&(w>=0)&(w<C); g=np.zeros(len(r),bool); g[ok]=s.g[w[ok],u[ok]]; q=np.where(g)[0]; R=r[q[-1]] if len(q) else 60; return cx+R*np.cos(ang),cy+R*np.sin(ang)
    def craneo(s):   # centro del pelo: mitad de la anchura a la altura de la frente
        a,b=s.borde(45,-1)[0],s.borde(45,1)[0]; return (a+b)/2,40
St=1.05
def junta(m,d,v,Y,Z,k):   # cierra la rendija entre la mandíbula y su línea
    if v=='B': return m
    r=max(1,int(round(2.0*Z/k))); c=nd.binary_closing(np.pad(m,r+2),structure=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype(bool))[r+2:-r-2,r+2:-r-2]; return m|(c&(Y>d[v][4][1]-34/k))
def limpia(m,d,v,i,X,Y,Z,k,o):   # fuera las líneas del cuello y de los hombros que quedaron pegadas
    if i not in (7,9,11,107,3,5): return m
    it=lambda t:max(1,int(round(t*Z/k))); yc=d['F'][4][1] if v=='F' else d['B'][1]+93/k if v=='B' else d[v][4][1]; b_=Y>yc-(22 if v in 'SQ' else 8)/k; g=nd.binary_dilation(nd.binary_opening(m,iterations=it(2.9)),iterations=it(6),mask=m); m=m&(~b_|g)
    if i in (7,9,11): m&=Y<yc+5/k
    if v=='F': m&=~((Y>yc+3/k)&(np.abs(X-d['F'][4][0])<47/k))
    l,n=nd.label(m); q=np.bincount(l.ravel()); q[0]=0; return l==q.argmax()
def castano(A,m,o,L):   # el 11 lleva el pelo castaño en el juego, para no confundirse con el 7
    ch=np.hypot(L[...,1]-128,L[...,2]-128); w=cv2.GaussianBlur((nd.binary_dilation(nd.binary_fill_holes(o['pm'])&(ch<17),iterations=2)&(ch<17)&m&~((L[...,0]>130))).astype(np.float32),(0,0),1.2)[...,None]; l=L[...,0]; N_=L.copy(); base=o['pelo'][0]; t=np.clip((l-14)/(base-14),0,2.2); N_[...,0]=np.where(l<14,l,14+(l-14)*1.42); dk=np.clip(t,0,1); N_[...,1]=128+dk*CAS[1]; N_[...,2]=128+dk*CAS[2]; B=cv2.cvtColor(np.clip(N_,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR); return (A*(1-w)+B*w).astype(np.uint8)
CAS=(0,11,17)
def esp(p): return (-p[0],p[1])
RAY=[np.radians(a) for a in (188,165,140,115,90,65,40,15,-8)]
def puntos_casco(id,VI):
    D=KP[id[-1]]; F,Q,Sx,B=[VI[v] for v in 'FQSB']; o={}; f=lambda n:F.mm(D['F'][n]); q=lambda n:Q.mm(D['Q'][n]); z=lambda n:Sx.mm(D['S'][n])
    def sil(P,Va,Vb,ma=1,mb=1):
        ca,cb=(Va.cx,35),(Vb.cx,35)
        for a in RAY+[np.radians(-35),np.radians(215)]:
            pa=Va.rayo(*ca,a if ma>0 else np.pi-a); pb=Vb.rayo(*cb,a if mb>0 else np.pi-a); P.append((pa if ma>0 else esp(pa),pb if mb>0 else esp(pb)))
    P=[]; sil(P,F,Q); P+=[(f(a),q(b)) for a,b in (('TL','tn'),('TR','tf'),('BL','bn'),('e1','e1'),('e2','e2'),('bo','bo'),('ja','ja'),('ch','ch'),('co','co'))]; o['FQ']=P
    P=[]; sil(P,F,Q,-1,1); P+=[(esp(f(a)),q(b)) for a,b in (('TR','tn'),('TL','tf'),('BR','bn'),('e2','e1'),('e1','e2'),('bo','bo'),('ja','ja'),('ch','ch'),('co','co'))]; o['GQ']=P
    P=[]; sil(P,Q,Sx); P+=[(q(a),z(b)) for a,b in (('tn','tb'),('tf','tf'),('bn','bb'),('e1','e'),('bo','bo'),('ja','ja'),('ch','ch'),('co','co'))]; o['QS']=P
    for n,mb in (('SB',1),('SC',-1)): P=[]; sil(P,Sx,B,1,mb); o[n]=P
    return o
def puntos(id,VI):
    if int(id[:-1])==1: return puntos_casco(id,VI)
    d=med(id); i=int(id[:-1]); F,Q,Sx,B=[VI[v] for v in 'FQSB']; L=lambda V,j:V.mm(d[V.v][j]); o={}; P=[]; ad=lambda a,b:P.append((a,b)); mel=i in (107,5)
    def sil(Va,Vb,ma=1,mb=1,rr=RAY):   # silueta con silueta
        ca,cb=Va.craneo(),Vb.craneo()
        for a in rr:
            pa=Va.rayo(*ca,a if ma>0 else np.pi-a); pb=Vb.rayo(*cb,a if mb>0 else np.pi-a); ad(pa if ma>0 else esp(pa),pb if mb>0 else esp(pb))
    def bajo(Va,Vb,ma=1,mb=1):   # melena: puntas de abajo
        for l_ in (-1,1): pa=Va.borde(-60,l_*ma); pb=Vb.borde(-60,l_*mb); ad(pa if ma>0 else esp(pa),pb if mb>0 else esp(pb))
    kf=(d['F'][4][1]-F.y0)/42; eF,eR,eQ,eS=d['F'][5],d['F'][6],d['Q'][5],d['S'][5]; r=11*kf; rq=r*F.k/Q.k; rs=r*F.k/Sx.k; hF=d['F'][2]
    sil(F,Q)
    for j in range(5): ad(L(F,j),L(Q,j))
    ad(L(F,5),L(Q,5)); ad(F.mm((eF[0],eF[1]-r)),Q.mm((eQ[0]-4,eQ[1]-rq*1.9))); ad(F.mm((eF[0]+4*kf,eF[1]+r)),Q.mm((eQ[0]+8,eQ[1]+rq*1.9))); ad(F.mm((eR[0]-9*kf,eR[1])),L(Q,6)); mel and bajo(F,Q); o['FQ']=P[:]; P.clear()
    sil(F,Q,-1,1)
    for a,b in ((1,0),(0,1),(2,2),(3,3),(4,4),(6,5)): ad(esp(L(F,a)),L(Q,b))
    ad(esp(F.mm((eR[0],eR[1]-r))),Q.mm((eQ[0]-4,eQ[1]-rq*1.9))); ad(esp(F.mm((eR[0]-4*kf,eR[1]+r))),Q.mm((eQ[0]+8,eQ[1]+rq*1.9))); ad(esp(F.mm((eF[0]+9*kf,eF[1]))),L(Q,6)); mel and bajo(F,Q,-1,1); o['GQ']=P[:]; P.clear()
    sil(Q,Sx)
    for j in range(6): ad(L(Q,j),L(Sx,j))
    ad(Q.mm((eQ[0]-4,eQ[1]-rq*1.9)),Sx.mm((eS[0],eS[1]-rs*1.1))); ad(Q.mm((eQ[0]+8,eQ[1]+rq*1.9)),Sx.mm((eS[0]+3*kf,eS[1]+rs*1.1))); mel and bajo(Q,Sx); o['QS']=P[:]; P.clear()
    oy=L(Sx,5)[1]
    for nom,refl in (('SB',0),('SC',1)):
        P.clear(); mb=-1 if refl else 1; sil(Sx,B,1,mb); q=B.borde(oy,mb); oj=(q[0]*mb-6,oy)
        ad(L(Sx,5),oj); ad(Sx.mm((eS[0],eS[1]-rs*1.1)),(oj[0]+3,oj[1]+r*F.k)); ad(Sx.mm((eS[0]+3*kf,eS[1]+rs*1.1)),(oj[0]-7,oj[1]-r*F.k)); mel and bajo(Sx,B,1,mb); o[nom+'2']=P[:]; ad(L(Sx,0),(oj[0]+9,L(Sx,0)[1])); ad(L(Sx,2),(oj[0]+12,L(Sx,2)[1])); ad(L(Sx,4),(oj[0]-14,L(Sx,4)[1])); o[nom]=P[:]
    return o
ANG={'FQ':('F','Q'),'GQ':('G','Q'),'QS':('Q','S'),'SB':('S','B'),'SC':('S','C')}
def malla(P,ca,cb,za,zb,sa,sb,lam_=60,n=N,afin=False):
    a=np.array([p[0] for p in P],float); b=np.array([p[1] for p in P],float); m=(a+b)/2; fa=RBFInterpolator(m,a-m,kernel='thin_plate_spline',smoothing=lam_); fb=RBFInterpolator(m,b-m,kernel='thin_plate_spline',smoothing=lam_)
    lo=np.minimum(ca[0],cb[0])-26; hi=np.maximum(ca[1],cb[1])+26; g=np.stack(np.meshgrid(np.linspace(lo[0],hi[0],n+1),np.linspace(hi[1],lo[1],n+1)),-1).reshape(-1,2); pa=g+fa(g); pb=g+fb(g)
    if afin:
        M=np.c_[m,np.ones(len(m))]; q=np.c_[g,np.ones(len(g))]; w=np.clip((g[:,1]-45)/55,0,1); w=(w*w*(3-2*w))[:,None]; pa=pa*(1-w)+(q@np.linalg.lstsq(M,a,rcond=None)[0])*w; pb=pb*(1-w)+(q@np.linalg.lstsq(M,b,rcond=None)[0])*w
    T=np.c_[pa,pb,za(pa*[sa,1]),zb(pb*[sb,1])]; return base64.b64encode(np.clip(np.round(T*20),-32767,32767).astype('<i2').tobytes()).decode()
def caja(sd,cx,cy,s,E=S): j,i=np.where(sd>-1); X=(i-C/2)/E+cx; Y=cy-(j-C/2)/E; return np.array([[(s*X).min(),Y.min()],[(s*X).max(),Y.max()]])
r1=lambda L:[round(float(q),1) for q in L]
def macizo(z):   # pelo de verdad: masas, no bordes sueltos
    g=nd.binary_opening(z,structure=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)).astype(bool)); l,n=nd.label(g); b=np.bincount(l.ravel(),minlength=n+1); b[0]=0; return nd.binary_dilation(b[l]>90,iterations=1)
def rasgos(V,id):   # ojos, boca y cejas en el dibujo ya colocado
    i=int(id[:-1]); d=medk(id) if i==1 else med(id); v=V.v; nin=id[-1]=='n'; lb=lab(V.col); yy,xx=np.mgrid[0:C,0:C]; U=(xx+.5-C/2)/S+V.cx; W=V.cy-(yy+.5-C/2)/S; pi=V.o['piel']; pe=V.o['pelo']; ch=np.hypot(lb[...,1]-128,lb[...,2]-128); hue=np.degrees(np.arctan2(lb[...,2]-128,lb[...,1]-128)); it=lambda t:max(1,int(round(t*S)))
    P=[V.mm(p) for p in d[v]]; ds=np.min([np.linalg.norm((lb-pi*[a,b,b])*[.7,1.2,1.2],axis=-1) for a,b in ((1,1),(1.04,.99),(.9,1.03))],0); piel=(ds<15); no=~piel&(V.sd>1.2); dent=V.sd>1.2
    osc=i in (1,7,9,11,107,3,5)
    dpe=(lb[...,0]<pe[0]*1.5+16)&(ch<26) if osc else (np.linalg.norm((lb-pe)*[.35,1.2,1.2],axis=-1)<24)&(lb[...,0]>35)
    ojos=[(P[0],1)] if v=='S' else [(P[0],1),(P[1],1)]; dz=np.zeros((C,C),bool); rx=(21 if nin else 18.5); ry=(17 if nin else 11.5)
    core=np.zeros((C,C),bool)
    for j,(p,_) in enumerate(ojos): f=.72 if (v=='Q' and j==1) else .78 if v=='S' else 1; core|=((U-p[0])/(rx*f*.8))**2+((W-p[1])/(ry*.85))**2<1
    hm=nd.binary_opening(dpe&no&~core,iterations=it(1.5)); l,n=nd.label(hm); q=set(np.unique(l[(W>70)&hm]))-{0}; hm=nd.binary_dilation(np.isin(l,list(q)),iterations=it(1.7),mask=no&dpe)
    oj=[]; mo=np.zeros((C,C),bool)
    for j,(p,_) in enumerate(ojos):
        f=.74 if (v=='Q' and j==1) else .82 if v=='S' else 1; el=((U-p[0])/(rx*f*1.22))**2+((W-p[1]+(0 if nin else .5))/(ry*1.22))**2<1; nu=((U-p[0])/(rx*f*.62))**2+((W-p[1])/(ry*.7))**2<1
        cand=nd.binary_closing(no&el&~(hm&~nu),iterations=2)&el; l,n=nd.label(cand); q=set(np.unique(l[nu&cand]))-{0}; w=np.isin(l,list(q)); w=nd.binary_fill_holes(w)
        # la ceja, si toca el ojo por arriba, se corta: solo hasta el borde superior del párpado
        a,b=np.where(w); X_,Y_=U[a,b],W[a,b]; x0,x1=np.percentile(X_,1),np.percentile(X_,99); y0,y1=np.percentile(Y_,2),np.percentile(Y_,98); oj.append([(x0+x1)/2,(y0+y1)/2,(x1-x0)/2,(y1-y0)/2]); mo|=w
    ce=np.zeros((C,C),bool); cj=[]
    if v!='S' or id[-1] in 'nm':   # cejas: el trazo recto y oscuro que mejor encaja encima de cada ojo
        D=np.clip((min(95,pe[0]*(1.35 if osc else .95))-lb[...,0])/18,0,1).astype(np.float32); D=np.where(nd.binary_dilation(mo,iterations=2),.35*D,D); B_=cv2.GaussianBlur(D,(0,0),1.1); cl=((lb[...,0]>150)).astype(np.float32); cl=cv2.GaussianBlur(cl,(0,0),1.2)
        def ver(M,x,y): return cv2.remap(M,((x-V.cx)*S+C/2).astype(np.float32),((V.cy-y)*S+C/2).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)
        for j,(o_,(p,_)) in enumerate(zip(oj,ojos)):
            sg=1 if j==0 else -1; rxx=max(o_[2],10); top=o_[1]+o_[3]; xi=o_[0]+sg*np.linspace(.35,1.35,9)*rxx; xo=o_[0]-sg*np.linspace(.55,1.6,9)*rxx; yi=top+np.linspace(-5,13,13); yo=top+np.linspace(-1,24,16)
            G=np.array(np.meshgrid(xi,yi,xo,yo,indexing='ij')).reshape(4,-1).T; G=G[(G[:,3]>G[:,1]+(3.5 if j==0 else 2))&(G[:,3]-G[:,1]<22)]; t=np.linspace(.04,.9,15)[None]; x=G[:,:1]+(G[:,2:3]-G[:,:1])*t; al_=.6*4*t*(1-t)*2.2; y=G[:,1:2]+(G[:,3:4]-G[:,1:2])*t+al_
            m0=ver(B_,x,y); ab=ver(cl,x,y-4.6); ar=ver(cl,x,y+4.8); sc=m0.mean(1)+.25*m0.min(1)+.38*ab.mean(1)+.3*ar.mean(1)+.0035*np.abs(G[:,0]-G[:,2]); q=G[sc.argmax()]; cj.append([[q[0],q[1]],[q[2],q[3]],3.6,float(sc.max())])
            L_=np.hypot(q[2]-q[0],q[3]-q[1]); ux,uy=(q[2]-q[0])/L_,(q[3]-q[1])/L_; tt=(U-q[0])*ux+(W-q[1])*uy; dd=np.abs((U-q[0])*-uy+(W-q[1])*ux-np.sign(ux)*.6*4*np.clip(tt/L_,0,1)*(1-np.clip(tt/L_,0,1))*2.2); w=(tt>-10)&(tt<L_+6)&(dd<np.where(tt<L_*.5,5.4,4.2))&(ds>11)&(V.sd>1.2)&(lb[...,0]<(min(46,pe[0]*.86) if osc else pe[0]*.86))&~mo; q_=nd.label(w); q__=np.bincount(q_[0].ravel()); q__[0]=0; w&=np.isin(q_[0],np.where(q__>8)[0]); ce|=nd.binary_closing(w,iterations=2); ar_=w.sum()/S/S; cj[-1][2]=float(np.clip(ar_/L_*1.35,2.6,5.6)) 
        cj=[c[:3] for c in cj]
    pin=(lb[...,0]<(40 if osc else 62)); hin=macizo(hm&~pin&(ds>20)); nn=(ds>9)&(V.sd>1.2)
    for j,(o_,(p,_)) in enumerate(zip(oj,ojos)):   # pestañas y comisuras, hasta donde lleguen
        el=((U-o_[0])/(o_[2]*1.22+5.5))**2+((W-o_[1])/(o_[3]*1.3+3.5))**2<1; cand=nd.binary_closing(nn&el&~hin&~nd.binary_dilation(ce,iterations=1),iterations=2)&el&~hin&~ce; l,n=nd.label(cand); q=set(np.unique(l[mo&cand]))-{0}; mo|=np.isin(l,list(q))|(nn&el&~hin&pin&~ce)
    p=P[3]; w=no&(np.abs(U-p[0])<(24 if v!='S' else 13))&(np.abs(W-p[1])<8); l,n=nd.label(nd.binary_dilation(w,iterations=2)); q=set(np.unique(l[(np.abs(U-p[0])<8)&(np.abs(W-p[1])<5)]))-{0}; w=w&np.isin(l,list(q))&~hm
    if v=='S': w&=U<p[0]+9
    a,b=np.where(w); X_=U[a,b]; bw=(X_.max()-X_.min())/2 if len(X_)>5 else 9; bx=(X_.max()+X_.min())/2 if len(X_)>5 else p[0]; by=np.median(W[a,b]) if len(X_)>5 else p[1]; bo=((U-bx)/(bw*1.05+4))**2+((W-by+1)/8.)**2<1
    lab_=no&(np.abs(U-p[0])<13)&(W<by)&(W>by-13)&(v!='S'); bo|=nd.binary_dilation(lab_&~hm&(ds<60)&(lb[...,0]>110),iterations=2)   # sombra del labio
    return dict(oj=oj,mo=mo,ce=ce,cj=cj,bo=[bx,by,max(bw,4)],mb=bo&(V.sd>1.5)&~hm,piel=piel&(V.sd>1.5),hm=hm,hin=hin if v!='S' else macizo(hm&(lb[...,0]>(40 if osc else 62))),U=U,W=W)
def hace(id):
    i=int(id[:-1]); F=Vista(id,'F'); VI={'F':F}; [VI.__setitem__(v,Vista(id,v,F)) for v in 'QSB']; pu=puntos(id,VI); out={'cel':{v:[round(float(VI[v].cx),2),round(float(VI[v].cy),2)] for v in 'FQSB'},'par':{}}; At=np.zeros((2*C,2*C,4),np.uint8)
    for q,v in enumerate('FQSB'): y,x=(q//2)*C,(q%2)*C; At[y:y+C,x:x+C,:3]=VI[v].col[...,::-1]; At[y:y+C,x:x+C,3]=np.clip(128+VI[v].sd*12,0,255)
    for n,P in pu.items():
        va,vb=[VI[{'G':'F','C':'B'}.get(q,q)] for q in ANG[n[:2]]]; sa,sb=[-1 if q in 'GC' else 1 for q in ANG[n[:2]]]; out['par'][n]=malla(P,caja(va.sd,va.cx,va.cy,sa),caja(vb.sd,vb.cx,vb.cy,sb),va.hondo,vb.hondo,sa,sb,afin=n[:2]=='GQ')
    pe=F.o['pelo'].copy(); hexa=lambda L:'#%02x%02x%02x'%tuple(int(w) for w in cv2.cvtColor(np.uint8([[np.clip(L,0,255)]]),cv2.COLOR_LAB2RGB)[0,0]); pc=pe*[.6,1,1]
    if i==11: pc=np.array([30,136,140.])
    out['cc']=hexa(pc); out['e']=20; out.update(oj={},bo={},pi={},ce={},op={},bp={},cp={}); Pa=np.zeros((2*C,2*C,4),np.uint8); Rs={}; Bz=np.zeros((2*C,2*C,4),np.uint8)
    def cont(z,V): cc=cv2.findContours(z.astype(np.uint8)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; return [[r1(((q_[0][0]+.5-C/2)/S+V.cx,V.cy-(q_[0][1]+.5-C/2)/S)) for q_ in cv2.approxPolyDP(c_,1.2,True)] for c_ in cc if cv2.contourArea(c_)>30]
    for q,v in enumerate('FQS'):
        V=VI[v]; R=Rs[v]=rasgos(V,id); y,x=(q//2)*C,(q%2)*C; out['oj'][v]=[r1(a) for a in R['oj']]; out['bo'][v]=r1(R['bo']); el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)).astype(bool); duro=R['hin']; ce0=nd.binary_dilation(R['ce'],iterations=2); oj=nd.binary_dilation(R['mo'],structure=el)&~duro&~ce0; ce=nd.binary_dilation(R['ce'],structure=el)&~oj&~duro; bo=R['mb']
        col=V.col.astype(np.float32); qui=oj|ce|bo; sk=R['piel']&~nd.binary_dilation(qui,iterations=3); sk=nd.binary_erosion(sk,iterations=1); out['pi'][v]=hexa(V.o['piel']); sk=sk.astype(np.float32); num=np.zeros_like(col); den=np.zeros((C,C),np.float32)
        for sg,w in ((7,1.),(16,.02),(40,.0004)): num+=w*cv2.GaussianBlur(col*sk[...,None],(0,0),sg); den+=w*cv2.GaussianBlur(sk,(0,0),sg)
        re=num/np.maximum(den,1e-7)[...,None]; al=cv2.GaussianBlur(qui.astype(np.float32)*255,(0,0),1.1); Pa[y:y+C,x:x+C,:3]=np.clip(re,0,255)[...,::-1]; Pa[y:y+C,x:x+C,3]=np.where(V.sd>.8,al,0)
        gd=lambda z:nd.binary_dilation(z,iterations=3); out['op'][v]=cont(nd.binary_dilation(oj,iterations=2)&~nd.binary_erosion(ce0,iterations=1),V); out['bp'][v]=cont(gd(bo),V); out['cp'][v]=cont(gd(ce),V) if v!='S' or id[-1] in 'nm' else []
        if v!='S' or id[-1] in 'nm': out['ce'][v]=[[r1(a),r1(b),round(float(g),1)] for a,b,g in R['cj']]
        if i==1:   # la rejilla y el forro van por delante de los gestos
            lb=lab(V.col); ds=np.min([np.linalg.norm((lb-V.o['piel']*[a_,b_,b_])*[.7,1.1,1.1],axis=-1) for a_,b_ in ((1,1),(1.04,.99),(.86,1.04))],0); rs=nd.binary_dilation(oj|ce|bo,iterations=1); ch=np.hypot(lb[...,1]-128,lb[...,2]-128); el_=np.zeros((C,C),bool)
            for a_ in R['oj']: el_|=((R['U']-a_[0])/(a_[2]*1.05))**2+((R['W']-a_[1])/(a_[3]*1.05))**2<1
            bar=(lb[...,0]>140)&(ch<13)&~el_&(V.sd>1); bar=nd.binary_opening(bar,iterations=1); bar=nd.binary_dilation(bar,iterations=2); e2=np.zeros((C,C),bool)
            for a_ in R['oj']: e2|=((R['U']-a_[0])/(a_[2]*1.18+4))**2+((R['W']-a_[1])/(a_[3]*1.2+2))**2<1
            reja=(bar|((ds>22)&~rs&~e2))&(V.sd>.5); reja&=nd.binary_dilation(oj|ce|bo,iterations=60); Bz[y:y+C,x:x+C,:3]=V.col[...,::-1]; Bz[y:y+C,x:x+C,3]=np.clip(cv2.GaussianBlur(reja.astype(np.float32)*255,(0,0),.7),0,255)
    Tt=None
    if i==1: Tt=Bz; out['ez']=0; out['reja']=1
    if i in COLA: Tt=trenza(id,VI,out)
    return out,At,VI,Pa,Rs,Tt
def trenza(id,VI,out):   # lo que cuelga va en su propia capa, detrás de la cabeza, y se balancea
    i=int(id[:-1]); At=np.zeros((2*C,2*C,4),np.uint8); out['tc']={}; out['tp']={}; ex={}
    for q,v in enumerate('FQSB'):
        V=VI[v]
        if V.cel is None or not V.cel.any(): continue
        y,x=(q//2)*C,(q%2)*C; At[y:y+C,x:x+C,:3]=V.tcol[...,::-1]; At[y:y+C,x:x+C,3]=np.clip(128+V.tsd*12,0,255); out['tc'][v]=[round(float(V.tcx),2),round(float(V.tcy),2)]
        # esqueleto: borde izquierdo y derecho a varias alturas, de arriba abajo
        j,k=np.where(V.tsd>0); Y=V.tcy-(j+.5-C/2)/St; X=(k+.5-C/2)/St+V.tcx; hi,lo=np.percentile(Y,99.7),np.percentile(Y,.3); E=[]
        for t in np.linspace(.03,.97,7): yc=hi+(lo-hi)*t; w=np.abs(Y-yc)<4; E.append(((X[w].min(),yc),(X[w].max(),yc)))
        ex[v]=E
    for n,(va,vb) in ANG.items():
        a,b=[{'G':'F','C':'B'}.get(q,q) for q in (va,vb)]; sa,sb=[-1 if q in 'GC' else 1 for q in (va,vb)]; P=[]
        for (l1,r1_),(l2,r2) in zip(ex[a],ex[b]):
            A_=[l1,r1_] if sa>0 else [esp(r1_),esp(l1)]; B_=[l2,r2] if sb>0 else [esp(r2),esp(l2)]; P+=list(zip(A_,B_))
        z=lambda p:np.zeros(len(p)); out['tp'][n]=malla(P,caja(VI[a].tsd,VI[a].tcx,VI[a].tcy,sa,St),caja(VI[b].tsd,VI[b].tcx,VI[b].tcy,sb,St),z,z,sa,sb,lam_=30,n=12)
    return At
if __name__=='__main__':
    from PIL import Image; import multiprocessing as mp
    D='/home/claude/t/todos/out/'; __import__('os').makedirs(D,exist_ok=True)
    def uno(id):
        d,A,V,Pa,Rs,Tt=hace(id); Image.fromarray(A).save(D+f'h{id}.webp',quality=88,method=6,exact=True,alpha_quality=92); Image.fromarray(Pa).save(D+f'g{id}.webp',quality=86,method=6,exact=False)
        if Tt is not None: Image.fromarray(Tt).save(D+f't{id}.webp',quality=86,method=6,exact=int(id[:-1])!=1,alpha_quality=92)
        json.dump(d,open(D+id+'.json','w'),separators=(',',':'),default=float); fs=[]
        for q,v in enumerate('FQS'):   # revisión: rasgos hallados
            y,x=(q//2)*C,(q%2)*C; z=A[y:y+C,x:x+C,:3].copy(); z[A[y:y+C,x:x+C,3]<128]=(60,150,90); p=Pa[y:y+C,x:x+C]; al=p[...,3:]/255.; w=(z*(1-al)+p[...,:3]*al).astype(np.uint8).copy(); T=lambda P_:tuple(int(round(t)) for t in ((P_[0]-V[v].cx)*S+C/2,(V[v].cy-P_[1])*S+C/2))
            for o_ in d['oj'][v]: cv2.ellipse(w,T(o_),(int(o_[2]*S),int(o_[3]*S)),0,0,360,(0,0,255),1)
            for c_ in d['ce'].get(v,[]): cv2.line(w,T(c_[0]),T(c_[1]),(255,0,0),max(1,int(c_[2]*S)//2))
            b=d['bo'][v]; cv2.line(w,T((b[0]-b[2],b[1])),T((b[0]+b[2],b[1])),(255,0,255),2); fs+=[z,w]
        return id,np.hstack(fs),{v:(round(float(V[v].k),3),getattr(V[v],'inf',None),tuple(int(t) for t in V[v].an)) for v in 'FQSB'}
    ids=sys_.argv[1].split(',') if len(sys_.argv)>1 else [f'{i}{e}' for i in IDS for e in ED]
    with mp.get_context('fork').Pool(2) as p: R=p.map(uno,ids,chunksize=1)
    for id,_,k in R: print(id,k)
    im=[cv2.resize(cv2.putText(np.ascontiguousarray(r),id,(6,30),0,1,(255,255,0),2)[...,::-1],None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA) for id,r,_ in R]; im+=[im[0]*0]*(len(im)%2); cv2.imwrite('/tmp/ras.png',np.vstack([np.hstack(im[q:q+2]) for q in range(0,len(im),2)]))
