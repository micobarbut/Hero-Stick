# 2) de los cuatro recortes a una cabeza que se transforma según desde dónde se mira
import sys,json,base64; sys.path[:0]=['/home/claude/t/fiel']; import numpy as np,cv2; from scipy import ndimage as nd; from scipy.interpolate import RBFInterpolator
import recorta as R; import datos26 as D; from datos26 import med
S=1.6; C=512; N=22
def nitido(A,m,Z,v):   # dibujo pequeño ampliado: bordes de línea limpios, como en la lámina grande
    if v=='Q': return A
    r=max(2,int(round(Z*.75))); B=cv2.GaussianBlur(A,(0,0),Z*.22).astype(np.float32); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); L=cv2.cvtColor(np.clip(B,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); l=L[...,0]; er=cv2.erode(l,k); di=cv2.dilate(l,k); q=np.clip((l-er)/np.maximum(di-er,1),0,1); s=np.clip((q-.24)/.52,0,1); s=s*s*(3-2*s); w=np.clip((di-er-26)/40,0,1)*.85; L[...,0]=l*(1-w)+(er+(di-er)*s)*w; return cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
class Vista:
    def __init__(s,e,v,ref=None):
        d=med.D_[e]; s.e,s.v=e,v; A,m,X,Y,Z=R.alfa(e,v); A=nitido(A,m,Z,v); s.A,s.m,s.X,s.Y,s.Z=A,m,X,Y,Z; ys=np.where(m.sum(1)>Z*1.2)[0]; s.top=Y[ys[0],0]; s.bot=Y[ys[-1],0]; F=d['F']; ey=(F[0][1]+F[1][1])/2; k=93/(F[4][1]-ey)
        if v=='F': s.k=k; s.y0=ey; s.H=(F[4][1]-s.top)
        elif v=='B': s.k=k; s.y0=s.top+(ref.y0-ref.top)
        else: ch=d[v][4][1]; eq=(d[v][0][1]+d[v][1][1])/2; s.k=(.75*k*ref.H/(ch-s.top)+.25*93/(ch-eq)); s.y0=ch-93/s.k   # a medio camino entre igualar cara e igualar cabeza entera; la barbilla, clavada
        s.ax=D.CUE[e][v]
        # malla de textura: 1.6 px por mm, centrada en el dibujo
        xs=np.where(m.any(0))[0]; s.cx=((X[0,xs[0]]+X[0,xs[-1]])/2-s.ax)*s.k; s.cy=(s.y0-(s.top+s.bot)/2)*s.k
        gx,gy=np.meshgrid(np.arange(C),np.arange(C)); mx=(gx+.5-C/2)/S+s.cx; my=s.cy-(gy+.5-C/2)/S; px=((mx/s.k+s.ax)-X[0,0])*Z; py=((s.y0-my/s.k)-Y[0,0])*Z; px,py=px.astype(np.float32),py.astype(np.float32)
        q=S*s.k/Z if 0 else 1; me=nd.binary_erosion(m,iterations=max(1,Z//2)); ix=nd.distance_transform_edt(~me,return_distances=False,return_indices=True); col=A[ix[0],ix[1]]; esc=Z/(s.k*S); 
        if esc>1.2: col=cv2.GaussianBlur(col,(0,0),esc*.38)
        s.col=cv2.remap(col,px,py,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); sd=(nd.distance_transform_edt(m)-nd.distance_transform_edt(~m))*s.k/Z; sd=cv2.GaussianBlur(sd.astype(np.float32),(0,0),max(.8,Z*.35)); s.sd=cv2.remap(sd,px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-40); s.sd[(px<0)|(py<0)|(px>m.shape[1]-1)|(py>m.shape[0]-1)]=-40
        g=nd.binary_opening(np.pad(s.sd>0,20),structure=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)).astype(bool))[20:-20,20:-20]; s.masa=nd.distance_transform_edt(g)/S; s.g=g
    def mm(s,p): return ((p[0]-s.ax)*s.k,(s.y0-p[1])*s.k)
    def hondo(s,P):   # relieve hacia quien mira
        u=((P[:,0]-s.cx)*S+C/2); w=((s.cy-P[:,1])*S+C/2); d=cv2.remap(s.masa.astype(np.float32),u.astype(np.float32)[None],w.astype(np.float32)[None],cv2.INTER_LINEAR,borderValue=0)[0]; return 72*np.sqrt(np.clip(1-(1-np.minimum(1,d/70))**2,0,1))
    def borde(s,y,lado):   # silueta lisa a una altura
        ys=np.where(s.g.sum(1)>12)[0]; j=int(np.clip((s.cy-y)*S+C/2,ys[0]+4,ys[-1]-4)); x=np.where(s.g[j])[0]
        return ((x[-1] if lado>0 else x[0])+.5-C/2)/S+s.cx,y
def esp(p): return (-p[0],p[1])
def puntos(e,VI):
    d=med.D_[e]; X=D.X[e]; F,Q,Sx,B=[VI[v] for v in 'FQSB']; f=lambda V,k:[V.mm(p) for p in X[V.v][k]] if k=='mech' else V.mm(X[V.v][k]); L=lambda V,i:V.mm(d[V.v][i]); o={}
    kf=(d['F'][4][1]-d['F'][0][1])/42
    # F -> Q (cercano = izquierda del dibujo)
    P=[]; ad=lambda a,b:P.append((a,b))
    for a,b in zip(f(F,'mech'),f(Q,'mech')): ad(a,b)
    for k in ('rem','gc','gl','pt'): ad(f(F,k),f(Q,k))
    for i in range(5): ad(L(F,i),L(Q,i))
    ad(L(F,5),L(Q,5)); eF=d['F'][5]; eQ=d['Q'][5]; r=11*kf; rq=r*F.k/Q.k*1.0
    ad(F.mm((eF[0],eF[1]-r)),Q.mm((eQ[0]-4,eQ[1]-rq*1.9))); ad(F.mm((eF[0]+4*kf,eF[1]+r)),Q.mm((eQ[0]+8,eQ[1]+rq*1.9))); ad(F.mm((d['F'][6][0]-9*kf,d['F'][6][1])),L(Q,6)); o['FQ']=P[:]
    # F reflejada -> Q
    P.clear(); qt=max(p[1] for p in f(Q,'mech')); ft=max(p[1] for p in f(F,'mech')); ad((0,ft),(Q.cx+4,qt))
    for h in (70,115): ad(esp(F.borde(h,1)),Q.borde(h,-1)); ad(esp(F.borde(h,-1)),Q.borde(h,1))
    ad(esp(f(F,'gl')),f(Q,'gc')); ad(esp(f(F,'gc')),f(Q,'gl')); ad(esp(f(F,'pt')),f(Q,'pt'))
    for a,b in ((1,0),(0,1),(2,2),(3,3),(4,4),(6,5)): ad(esp(L(F,a)),L(Q,b))
    eR=d['F'][6]; ad(esp(F.mm((eR[0],eR[1]-r))),Q.mm((eQ[0]-4,eQ[1]-rq*1.9))); ad(esp(F.mm((eR[0]-4*kf,eR[1]+r))),Q.mm((eQ[0]+8,eQ[1]+rq*1.9))); ad(esp(F.mm((eF[0]+9*kf,eF[1]))),L(Q,6)); o['GQ']=P[:]
    # Q -> S
    P.clear()
    for a,b in zip(f(Q,'mech'),f(Sx,'mech')): ad(a,b)
    ad(f(Q,'rem'),f(Sx,'rem')); ad(f(Q,'gc'),f(Sx,'gc')); eS=d['S'][5]; rs=r*F.k/Sx.k
    for i in range(5): ad(L(Q,i),L(Sx,i))
    ad(L(Q,5),L(Sx,5)); ad(Q.mm((eQ[0]-4,eQ[1]-rq*1.9)),Sx.mm((eS[0],eS[1]-rs*1.1))); ad(Q.mm((eQ[0]+8,eQ[1]+rq*1.9)),Sx.mm((eS[0]+3*kf,eS[1]+rs*1.1))); o['QS']=P[:]
    # S -> B, y S -> B reflejada: la cara se va por el borde
    for nom,refl in (('SB',0),('SC',1)):
        P.clear(); mb=f(B,'mech'); ms=f(Sx,'mech'); (ol,or_)=D.ORB[e]; oj=esp(B.mm(ol)) if refl else B.mm(or_)
        if refl:
            ad(ms[3],esp(mb[4])); ad(ms[4],esp(mb[3]))
            for i in (0,1,2): ad(Sx.borde(ms[i][1],-1),esp(B.borde(ms[i][1],1)))
            ad(Sx.borde(ms[5][1],1),esp(B.borde(ms[5][1],-1)))
        else:
            for a,b in zip(ms,mb): ad(a,b)
            ad(f(Sx,'rem'),f(B,'rem'))
        ad(L(Sx,5),oj); ad(Sx.mm((eS[0],eS[1]-rs*1.1)),(oj[0]+3,oj[1]+r*F.k)); ad(Sx.mm((eS[0]+3*kf,eS[1]+rs*1.1)),(oj[0]-7,oj[1]-r*F.k)); o[nom+'2']=P[:]; ad(L(Sx,0),(oj[0]+9,L(Sx,0)[1])); ad(L(Sx,2),(oj[0]+12,L(Sx,2)[1])); ad(L(Sx,4),(oj[0]-14,L(Sx,4)[1])); ad(Sx.mm(d['NA']),(-14,B.mm((0,d['BC']))[1])); o[nom]=P[:]
    return o
ANG={'FQ':('F','Q'),'GQ':('G','Q'),'QS':('Q','S'),'SB':('S','B'),'SC':('S','C')}
def hace(e):
    F=Vista(e,'F'); VI={'F':F}; [VI.__setitem__(v,Vista(e,v,F)) for v in 'QSB']; pu=puntos(e,VI); out={'cel':{v:[round(VI[v].cx,2),round(VI[v].cy,2)] for v in 'FQSB'},'par':{}}
    At=np.zeros((2*C,2*C,4),np.uint8)
    for i,v in enumerate('FQSB'):
        y,x=(i//2)*C,(i%2)*C; At[y:y+C,x:x+C,:3]=VI[v].col[...,::-1]; At[y:y+C,x:x+C,3]=np.clip(128+VI[v].sd*12,0,255)
    for n,P in pu.items():
        a=np.array([p[0] for p in P],float); b=np.array([p[1] for p in P],float); m=(a+b)/2; fa=RBFInterpolator(m,a-m,kernel='thin_plate_spline',smoothing=60); fb=RBFInterpolator(m,b-m,kernel='thin_plate_spline',smoothing=60)
        va,vb=[VI[{'G':'F','C':'B'}.get(q,q)] for q in ANG[n[:2]]]; sa,sb=[-1 if q in 'GC' else 1 for q in ANG[n[:2]]]
        def caja(V,s): j,i=np.where(V.sd>-1); X=(i-C/2)/S+V.cx; Y=V.cy-(j-C/2)/S; return np.array([[min(s*X),Y.min()],[max(s*X),Y.max()]]) if 0 else np.array([[ (s*X).min(),Y.min()],[(s*X).max(),Y.max()]])
        ca,cb=caja(va,sa),caja(vb,sb); lo=np.minimum(ca[0],cb[0])-26; hi=np.maximum(ca[1],cb[1])+26; g=np.stack(np.meshgrid(np.linspace(lo[0],hi[0],N+1),np.linspace(hi[1],lo[1],N+1)),-1).reshape(-1,2); pa=g+fa(g); pb=g+fb(g)
        if n[:2]=='GQ':   # del flequillo hacia arriba, solo desplaza y escala: los mechones no se retuercen
            M=np.c_[m,np.ones(len(m))]; q=np.c_[g,np.ones(len(g))]; w=np.clip((g[:,1]-45)/55,0,1); w=(w*w*(3-2*w))[:,None]; pa=pa*(1-w)+(q@np.linalg.lstsq(M,a,rcond=None)[0])*w; pb=pb*(1-w)+(q@np.linalg.lstsq(M,b,rcond=None)[0])*w
        mi=lambda p,s:p*[s,1]
        T=np.c_[pa,pb,va.hondo(mi(pa,sa)),vb.hondo(mi(pb,sb))]; out['par'][n]=base64.b64encode(np.clip(np.round(T*50),-32767,32767).astype('<i2').tobytes()).decode()
    ej=lambda V,b:[*V.mm(((b[0]+b[1])/2,(b[2]+b[3])/2)),(b[1]-b[0])/2*V.k,(b[3]-b[2])/2*V.k]; r1=lambda L:[round(float(q),1) for q in L]
    out['oj']={v:[r1(ej(VI[v],b)) for b in D.OJ[e][v]] for v in 'FQS'}; out['bo']={v:r1([*VI[v].mm(D.BO[e][v][:2]),D.BO[e][v][2]*VI[v].k]) for v in 'FQS'}
    # piel junto a cada ojo y a la boca
    def tono(V,p): i,j=int((p[0]-V.cx)*S+C/2),int((V.cy-p[1])*S+C/2); q=V.col[max(0,j-3):j+4,max(0,i-3):i+4].reshape(-1,3); return '#%02x%02x%02x'%tuple(int(w) for w in np.median(q,0)[::-1])
    out['pi']={v:tono(VI[v],(lambda o:(o[0],o[1]-o[3]-9))(ej(VI[v],D.OJ[e][v][0]))) for v in 'FQS'}
    # parche: la misma cara sin ojos, sin boca y sin cejas, rellena con la piel de alrededor. El juego dibuja encima cada gesto
    Pa=np.zeros((2*C,2*C,4),np.uint8); out['ce']={}
    for i,v in enumerate('FQS'):
        V=VI[v]; y,x=(i//2)*C,(i%2)*C; col=V.col.astype(np.float32); px=lambda q:np.array([((V.mm(w)[0]-V.cx)*S+C/2,(V.cy-V.mm(w)[1])*S+C/2) for w in q],np.float32)
        ce=np.zeros((C,C),np.uint8); lado=[P for P in med.CEJAS[e] if (P[0][0]<600)==(v=='F')] if v!='S' else []
        for P in lado: cv2.fillPoly(ce,[np.round(px(P)).astype(np.int32)],255)
        ce=cv2.dilate(ce,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); oj=np.zeros((C,C),np.uint8)
        for j,b in enumerate(D.OJ[e][v]):
            if v=='Q' and j==0: cv2.fillPoly(oj,[np.round(px(med.OJO[e])).astype(np.int32)],255); oj=cv2.dilate(oj,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); b=(b[0]+4,b[1]+(3 if e!='n' else 5),b[2]-(7 if e in 'nm' else 3),b[3])
            q=px([(b[0],b[2]),(b[1],b[3])]); c_=q.mean(0); r=np.abs(q[1]-q[0])/2; cv2.ellipse(oj,tuple(int(w) for w in np.round(c_)),(int(r[0]*1.10+4),int(r[1]*1.16+4)),0,0,360,255,-1)
        bo=np.zeros((C,C),np.uint8); bx,by,bw=D.BO[e][v]; q=px([(bx-bw,by),(bx+bw,by)]); m_=q.mean(0); w_=abs(q[1,0]-q[0,0])/2; ry=(37*V.k*S if (e,v)==('n','Q') else 7 if e=='a' else 10); cv2.ellipse(bo,(int(m_[0])+(0 if v!='S' else 2),int(m_[1])+(0 if (e,v)!=('n','Q') else 2)),(int(w_*1.12+(17 if (e,v)==('n','Q') else 4)),int(ry)),0,0,360,255,-1)
        for b in D.OJ[e][v]:
            if v=='F': q=px([(b[0],b[2]),(b[1],b[3])]); c_=q.mean(0); r=np.abs(q[1]-q[0])/2; t_=np.zeros((C,C),np.uint8); cv2.ellipse(t_,tuple(int(w) for w in np.round(c_)),(int(r[0]*.8),int(r[1]*.72)),0,0,360,255,-1); ce[t_>0]=0
        if v=='Q': t_=np.zeros((C,C),np.uint8); cv2.fillPoly(t_,[np.round(px(med.OJO[e])).astype(np.int32)],255); ce[t_>0]=0
        oj[ce>0]=0; bo=np.where(V.sd>1.5,bo,0).astype(np.uint8)
        def cont(z): cc=cv2.findContours(cv2.dilate(z,np.ones((5,5),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; return [[r1(((q_[0][0]+.5-C/2)/S+V.cx,V.cy-(q_[0][1]+.5-C/2)/S)) for q_ in cv2.approxPolyDP(c_,1.2,True)] for c_ in cc if cv2.contourArea(c_)>30]
        out.setdefault('op',{})[v]=cont(oj); out.setdefault('bp',{})[v]=cont(bo)
        lb=cv2.cvtColor(V.col,cv2.COLOR_BGR2LAB).astype(np.float32); pi=out['pi'][v]; p0=np.array([[[int(pi[k_:k_+2],16) for k_ in (5,3,1)]]],np.uint8); p0=cv2.cvtColor(p0,cv2.COLOR_BGR2LAB).astype(np.float32)[0,0]; sk=(np.linalg.norm((lb-p0)*[.8,1.2,1.2],axis=-1)<17)&(V.sd>1.5); qui=(ce>0)|(oj>0)|(bo>0); sk&=~cv2.dilate(qui.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool); sk=nd.binary_erosion(sk,iterations=1).astype(np.float32)
        num=np.zeros_like(col); den=np.zeros((C,C),np.float32)
        for sg,w in ((7,1.),(16,.02),(40,.0004)): num+=w*cv2.GaussianBlur(col*sk[...,None],(0,0),sg); den+=w*cv2.GaussianBlur(sk,(0,0),sg)
        re=num/np.maximum(den,1e-7)[...,None]; al=cv2.GaussianBlur(qui.astype(np.float32)*255,(0,0),1.1); Pa[y:y+C,x:x+C,:3]=np.clip(re,0,255)[...,::-1]; Pa[y:y+C,x:x+C,3]=np.where(V.sd>.8,al,0)
        if v!='S': out['ce'][v]=[[r1(V.mm(a_)),r1(V.mm(b_)),round(D.CJ[e]['g'][0 if v=='F' else 1]*V.k,1)] for a_,b_ in D.CJ[e][v]]
        out.setdefault('cp',{})[v]=cont(ce) if v!='S' else []
    return out,At,VI,Pa
if __name__=='__main__':
    from PIL import Image
    J={}; o=[]
    for e in (sys.argv[1] if len(sys.argv)>1 else 'nmkja'):
        d,A,V,Pa=hace(e); n={'n':'26n','m':'26m','k':'2615j','j':'26j','a':'26a'}[e]; J[n]=d; Image.fromarray(A).save(f'/home/claude/t/fiel/h{n}.webp',quality=90,method=6,exact=True,alpha_quality=95); Image.fromarray(Pa).save(f'/home/claude/t/fiel/g{n}.webp',quality=88,method=6,exact=False); z=A[...,:3].copy(); z[A[...,3]<128]=(60,150,90); o.append(cv2.resize(z,(700,700),interpolation=cv2.INTER_AREA)); print(n,{v:(round(V[v].k,2),round(V[v].mm((0,med.D_[e][v][0][1]))[1]) if v!='B' else '') for v in 'FQSB'},d['pi'],len(json.dumps(d)))
    json.dump(J,open('/home/claude/t/fiel/fiel26.json','w'),separators=(',',':')); Image.fromarray(np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o)-len(o)%2,2)] or o)).save('/tmp/at.png')
