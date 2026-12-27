# cejas relajadas: se levanta la ceja del propio dibujo, sin borrar ni repintar. Salida s<id>.webp (solo la franja que cambia)
import json,sys,cv2,numpy as np; from PIL import Image
C=512; S=1.6; CAB='/home/claude/hero-stick/next/cab/'; J=json.load(open(CAB+'fiel.json')); CI=('F','Q','S')
MANO={('26m','Q'):[[[74,33],[24,52]],[[96,16],[113,24]]],('26m','S'):[]}   # (id,v) -> [[interior],[exterior]] en mm
PX={('26m','F'):[[(104,66),(10,30)],[(180,82),(285,30)]],('14n','Q'):[[(147,91),(22,33)],[(208,95),(268,71)]],('1n','Q'):[[(135,100),(40,45)],[(212,96),(250,72)]],('1m','Q'):[[(142,82),(45,32)],[(201,84),(229,74)]],('14n','F'):[[(102,68),(2,21)],[(180,66),(287,20)]]}   # lo mismo, en píxeles de la hoja de revisión
def cel(id,v):
    q='FQS'.index(v); A=np.asarray(Image.open(CAB+f'h{id}.webp').convert('RGBA')); y,x=(q//2)*C,(q%2)*C; return A[y:y+C,x:x+C]
def lineas(id,v):
    if (id,v) in PX:
        oj=J[id]['oj'][v]; mx=np.mean([a[0] for a in oj]); my=oj[0][1]+8; k=289.33/124; return [[[mx-62+p[0]/k,my+38.44-p[1]/k] for p in L] for L in PX[id,v]]
    if (id,v) in MANO: return MANO[id,v]
    return [c[:2] for c in J[id]['ce'].get(v,[])]
def traza(id,v,c):   # sigue el trazo oscuro de cada ceja hasta sus dos puntas
    cx,cy=J[id]['cel'][v]; L=cv2.GaussianBlur(cv2.cvtColor(c[...,:3],cv2.COLOR_RGB2LAB)[...,0].astype(np.float32),(0,0),1.); g=lambda x,y:float(L[int(np.clip((cy-y)*S+C/2,0,C-1)),int(np.clip((x-cx)*S+C/2,0,C-1))]); R=[]
    for n,(a,b) in enumerate(lineas(id,v)):
        a,b=np.array(a,float),np.array(b,float); sg=np.sign(a[0]-b[0]); m=(b[1]-a[1])/(b[0]-a[0]); x0=(a[0]+b[0])/2; y0=a[1]+m*(x0-a[0]); ys=np.arange(-4,4.1,.5); y0+=ys[np.argmin([g(x0,y0+t) for t in ys])]; piel=np.median(L[(L>150)&(c[...,3]>150)]) if (L>150).any() else 200; P={}
        for d in (sg,-sg):
            x,y,sl,fa=x0,y0,m*d,0
            while abs(x-x0)<34:
                x+=d; q=np.arange(-1.5,1.6,.5); w=[g(x,y+sl+t)+abs(t)*4 for t in q]; k=int(np.argmin(w)); 
                if g(x,y+sl+q[k])>piel-38: fa+=1
                else: fa=0
                if fa>1: x-=2*d; break
                y+=sl+q[k]; sl=.85*sl+.15*(sl+q[k]); P[round(x,1)]=y
                if v=='F' and abs(x)<8: break
                yy=[P[q_] for q_ in P]; 
                if (id,v) in PX and ((x-a[0])*sg>0 or (b[0]-x)*sg>0): break
                if d==sg and y>min(yy)+.9 or d==-sg and y<max(yy)-2.6:   # el trazo gira: ya es el flequillo
                    lim=min(P,key=P.get) if d==sg else max(P,key=P.get); [P.pop(q_) for q_ in list(P) if (q_-lim)*d>0]; break
                if d==sg and y<a[1]-13: break
        P[round(x0,1)]=y0; X=np.array(sorted(P)); Y=np.array([P[t] for t in X]); Y=np.convolve(np.pad(Y,2,mode='edge'),np.ones(5)/5,'valid'); R.append((X if sg>0 else X,Y,sg))
    return R
COL={}
def sube(id,v,c,fz=1.):
    cx,cy=J[id]['cel'][v]; T=traza(id,v,c); A=c[...,:3].astype(np.float32); L=cv2.cvtColor(c[...,:3],cv2.COLOR_RGB2LAB).astype(np.float32); al=c[...,3]>150; OJ=J[id]['oj'][v]; O=OJ[0]
    xs=(np.arange(C)+.5-C/2)/S+cx; yo=cy-(np.arange(C)+.5-C/2)/S; XX,YY=np.meshgrid(xs,yo); bo=J[id]['bo'][v]
    zona=(YY<O[1]-O[3]-2)&(YY>bo[1]+7)&(XX>min(q[0] for q in OJ)-O[2])&(XX<max(q[0] for q in OJ)+4)&al&(L[...,0]>150); pi=np.median(L[zona],0); dp=np.linalg.norm((L-pi)*[.7,1.2,1.2],axis=-1)
    piel=(dp<13)&al; pielk=cv2.erode(piel.astype(np.uint8),np.ones((3,3)))>0; num=np.zeros_like(A); den=np.zeros((C,C),np.float32)
    for sg_,w in ((5,1.),(12,.02),(36,.0004)): k=pielk.astype(np.float32); num+=w*cv2.GaussianBlur(A*k[...,None],(0,0),sg_); den+=w*cv2.GaussianBlur(k,(0,0),sg_)
    rel=num/np.maximum(den,1e-7)[...,None]; tin=np.clip((dp-8)/14,0,1); bor=np.zeros((C,C),np.float32); my=np.repeat(np.arange(C,dtype=np.float32)[:,None],C,1); mx=np.repeat(np.arange(C,dtype=np.float32)[None],C,0); ban=np.zeros((C,C),np.float32); sm=lambda t,a,b:np.clip((t-a)/(b-a),0,1)
    tras=[]
    for n,(X,Y,sg) in enumerate(T):
        xi,xo=(X[-1],X[0]) if sg>0 else (X[0],X[-1]); o=min(OJ,key=lambda q:abs(q[0]-(xi+xo)/2)); js=[j for j,x in enumerate(xs) if (x-xi)*sg<=0 and (xo-x)*sg<=0]; top={}; gr={}; pelo=set()
        lid=lambda x:(lambda e:o[1]+o[3]*np.sqrt(e) if e>0 else -99)(1-((x-o[0])/max(o[2],8))**2)
        for j in js:
            x=xs[j]; yb=np.interp(x,X,Y); r0=int(round((cy-yb)*S+C/2)); ou=[r for r in range(max(0,r0-3),min(C,r0+4)) if tin[r,j]>.5]
            if not ou: continue
            u=min(ou,key=lambda q:abs(q-r0)); w=u
            while u>0 and tin[u-1,j]>.5: u-=1
            while w<C-1 and tin[w+1,j]>.5: w+=1
            if yo[u]-yb>8: pelo.add(j); continue
            top[j]=yo[u]; 
            if (w-u)/S<8: gr[j]=(w-u+1)/S
        lj=np.array(sorted(top)); 
        if len(lj)<6: continue
        tv=np.array([top[j] for j in lj]); ok=np.ones(len(lj),bool)
        for _ in range(4):
            g_=2 if ok.sum()>18 else 1; p=np.polyfit(xs[lj[ok]],tv[ok],g_); re=np.abs(np.polyval(p,xs[lj])-tv); ok2=re<max(.7,1.6*np.median(re)); 
            if ok2.sum()<8: break
            ok=ok2
        a0,a1=xs[lj[ok]].min(),xs[lj[ok]].max(); f=lambda x,p=p,a0=a0,a1=a1:np.polyval(p,np.clip(x,a0,a1))+np.polyval(np.polyder(p),np.clip(x,a0,a1))*(x-np.clip(x,a0,a1))
        gi=[g for j,g in gr.items() if abs(xs[j]-xi)<abs(xi-xo)*.6]; gm=float(np.clip(np.median(gi or list(gr.values()) or [4.2]),2.0,8.0 if id=='26m' else 6.2)); yi,ye=f(xi),f(xo); D=float(np.clip(ye-yi,4,24))
        pel=np.zeros(C,np.uint8)
        for j,x in enumerate(xs):
            if (x-xi)*sg>6 or (xo-x)*sg>4: continue
            arr=tin[max(0,int((cy-f(x)-7.5)*S+C/2)):int((cy-f(x)-3)*S+C/2),j]; pel[j]=255 if len(arr) and arr.min()>.6 else 0
        pel=cv2.medianBlur(pel[None],1)[0] if 0 else (cv2.erode(cv2.dilate(pel[None],np.ones((1,5))),np.ones((1,5)))[0]); pel=cv2.dilate(cv2.erode(pel[None],np.ones((1,3))),np.ones((1,3)))[0]
        for j,x in enumerate(xs):   # borrar la ceja vieja
            md=(x-xi)*sg; me=(xo-x)*sg
            if md>6 or me>4 or pel[j]: continue
            yt=f(x); _=0
            bj=max(yt-gm-(2.2 if md<=0 else 3.5),lid(x)-1.2); bor[:,j]=np.maximum(bor[:,j],sm(yo,bj-.7,bj)*(1-sm(yo,yt+1.9,yt+2.6))*(1-sm(md,4,6)))
        nuc=[L[int((cy-f(xs[j])+gm*q)*S+C/2),j] for j in lj[ok] if j in gr for q in (.35,.5,.65)]; nuc=[t for t in nuc if np.linalg.norm((t-pi)*[.7,1.2,1.2])>24]; color=np.median(nuc,0) if nuc else np.array([40.,130,130]); COL.setdefault((id,v),color); color=COL.get((id,'F'),color) if v=='S' else color; tras.append((xi,xo,sg,f,gm,D,color))
    if tras: k_=min((t[-1] for t in tras),key=lambda c_:-np.hypot(c_[1]-128,c_[2]-128)+abs(c_[0]-45)*.3); tras=[t[:-1]+(k_,) for t in tras]
    if int(id[:-1] if not id.endswith('15j') else 26) in (7,9,11,107,3,5,26): tras=[t[:-1]+(np.array([min(t[-1][0],42.),128+np.clip(t[-1][1]-128,-3,6),128+np.clip(t[-1][2]-128,-6,6)]),) for t in tras]
    w=bor[...,None]; R=A*(1-w)+rel*w; L2=cv2.cvtColor(np.clip(R,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); des=np.clip(1.7-np.linalg.norm((L2-pi)*[.7,1.2,1.2],axis=-1)/20,0,1); tot=bor>.02; Q=8
    for xi,xo,sg,f,gm,D,color in tras:
        q=np.linspace(0,1,40); x=xi+(xo-xi)*q; d=fz*D*(.74*(1-q)**1.25-.10*q); yt=np.array([f(t) for t in x])+d; g=gm*np.where(q<.08,.72+.28*q/.08,1-.88*np.clip((q-.35)/.65,0,1)**1.5); P=np.r_[np.c_[x,yt],np.c_[x,yt-g][::-1]]; P=np.round(np.c_[(P[:,0]-cx)*S+C/2-.5,(cy-P[:,1])*S+C/2-.5]*Q).astype(np.int32)
        m=np.zeros((C,C),np.uint8); cv2.fillPoly(m,[P],255,cv2.LINE_AA,3); lin=np.zeros((C,C),np.uint8); cv2.polylines(lin,[P],True,255,1,cv2.LINE_AA,3); rgb=lambda L_:cv2.cvtColor(np.uint8([[np.clip(L_,0,255)]]),cv2.COLOR_LAB2RGB)[0,0].astype(np.float32)
        for k,cc in ((m,rgb(color)),(lin,rgb(color*[.55 if color[0]>62 else .8,1,1]+[0,0,0]))): w2=(k/255.*des*(.85 if k is lin else 1))[...,None].astype(np.float32); R=R*(1-w2)+cc*w2; tot|=w2[...,0]>.02
    return np.clip(R,0,255).astype(np.uint8),tot,T
def ver(ids,out,T=360,R=62):
    o=[]
    for id in ids:
        for v in CI:
            c0=cel(id,v).copy(); r,_,TT=sube_portero(id,v,c0)[:2]+([],) if id in ('1n','1m') else sube(id,v,c0); c=(r if SU else c0[...,:3])[...,::-1].copy(); cx,cy=J[id]['cel'][v]; oj=J[id]['oj'][v]; mx=np.mean([a[0] for a in oj]); my=oj[0][1]+8; f=T/(2*R); M=np.float32([[f/S,0,(cx-C/2/S-mx+R)*f],[0,f/S,(my+R*.62-cy-C/2/S)*f]]); z=cv2.warpAffine(c,M,(T,int(T*.62)),flags=cv2.INTER_CUBIC,borderValue=(90,150,60)); P=lambda p:(int((p[0]-mx+R)*f),int((my+R*.62-p[1])*f))
            for X_,Y_,sg in (TT if not SU else []): cv2.polylines(z,[np.array([P(p) for p in zip(X_,Y_)])],False,(255,0,255),1,cv2.LINE_AA)
            for g in range(int(mx-R)//10*10,int(mx+R),10): p=P((g,0))[0]; cv2.line(z,(p,0),(p,5),(0,255,255),1); (g%20==0) and cv2.putText(z,str(g),(p-8,16),0,.35,(0,255,255),1)
            for g in range(int(my-40)//10*10,int(my+40),10): p=P((0,g))[1]; cv2.line(z,(0,p),(5,p),(0,255,255),1); cv2.putText(z,str(g),(7,p+4),0,.33,(0,255,255),1)
            cv2.putText(z,id+v,(T-60,z.shape[0]-6),0,.5,(255,255,255),1); o.append(z)
    n=6; o+=[o[0]*0]*(-len(o)%n); cv2.imwrite(out,np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
SU=len(sys.argv)>2
# portero de 7 y 12 años: a mano, en píxeles de una celda de 720 (5,806 por mm). Borrar: polígonos; pintar: (interior, medio, exterior, grosor)
_e=lambda L,c:[(2*c-x,y) for x,y in L]
KN=[(-30,82),(60,92),(150,138),(265,180),(290,212),(235,252),(180,204),(90,166),(-30,142)]; KM=[(-30,85),(60,92),(110,106),(275,188),(288,232),(240,264),(190,211),(120,170),(60,157),(-30,148)]
KP={('1n','F'):([KN,_e(KN,356)],[[(255,138),(150,110),(20,108),27],[(457,138),(562,110),(692,108),27]]),('1m','F'):([KM,_e(KM,357)],[[(257,142),(150,112),(20,110),26],[(457,142),(564,112),(694,110),26]]),
('1n','Q'):([[(66,97),(175,98),(370,225),(400,210),(400,278),(340,272),(300,243),(250,209),(160,163)],[(438,318),(465,284),(483,268),(483,302),(455,326)],[(527,248),(602,202),(607,248),(530,286)]],[[(345,160),(220,126),(95,128),32],[(462,232),(535,196),(600,196),15]]),
('1m','Q'):([[(100,66),(205,66),(355,172),(388,178),(378,228),(330,222),(280,186),(230,156),(150,102)],[(452,236),(570,160),(582,197),(545,216),(500,237),(478,254),(458,260)]],[[(345,126),(225,92),(110,96),30],[(464,200),(520,168),(574,162),15]]),
('1n','S'):([[(300,90),(385,90),(432,122),(474,184),(464,206),(430,192),(385,160)]],[[(460,134),(395,104),(322,108),22]]),('1m','S'):([[(300,91),(395,93),(428,118),(462,190),(454,216),(420,197),(370,152)]],[[(454,138),(390,107),(322,110),22]])}
def sube_portero(id,v,c):
    cx,cy=J[id]['cel'][v]; oj=J[id]['oj'][v]; mx=np.mean([a_[0] for a_ in oj]); my=oj[0][1]+8; f=720/124; Q=16; P=lambda L:np.round(np.array([((p[0]/f+mx-62-cx)*S+C/2-.5,(cy-(my+38.44-p[1]/f))*S+C/2-.5) for p in L])*Q).astype(np.int32)
    A=c[...,:3].astype(np.float32); L=cv2.cvtColor(c[...,:3],cv2.COLOR_RGB2LAB).astype(np.float32); ch=np.hypot(L[...,1]-128,L[...,2]-128); barra=(L[...,0]>140)&(ch<13); barra=cv2.dilate(barra.astype(np.uint8),np.ones((3,3)))>0
    piel=(ch>20)&(L[...,0]>150); k=cv2.erode(piel.astype(np.uint8),np.ones((3,3))).astype(np.float32); m=np.zeros((C,C),np.uint8)
    for p in KP[id,v][0]: cv2.fillPoly(m,[P(p)],255,cv2.LINE_AA,4)
    k[m>0]=0; num=np.zeros_like(A); den=np.zeros((C,C),np.float32)
    for sg,w in ((5,1.),(12,.02),(36,.0004)): num+=w*cv2.GaussianBlur(A*k[...,None],(0,0),sg); den+=w*cv2.GaussianBlur(k,(0,0),sg)
    w=(m/255.*~barra)[...,None].astype(np.float32); R=A*(1-w)+num/np.maximum(den,1e-7)[...,None]*w; tot=w[...,0]>.02; Lr=cv2.cvtColor(np.clip(R,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); des=np.clip((Lr[...,0]-120)/40,0,1)*np.clip((np.hypot(Lr[...,1]-128,Lr[...,2]-128)-12)/8,0,1)
    for a,b,e,g in KP[id,v][1]:
        q=np.linspace(0,1,30)[:,None]; a,b,e=map(lambda t:np.array(t,float),(a,b,e)); n_=2*b-(a+e)/2; X=(1-q)**2*a+2*q*(1-q)*n_+q*q*e; h=g*(1-.7*np.clip((q-.35)/.65,0,1)**1.5)*np.where(q<.06,.75,1); z=np.zeros((C,C),np.uint8); cv2.fillPoly(z,[P(np.r_[X,(X+np.c_[0*h,h])[::-1]])],255,cv2.LINE_AA,4); z=(z/255.*des)[...,None].astype(np.float32); R=R*(1-z)+np.array([30,24,26.],np.float32)*z; tot|=z[...,0]>.02
    return np.clip(R,0,255).astype(np.uint8),tot,m
def limpia_reja(id):
    T_=np.asarray(Image.open(f'/home/claude/t/todos/out/t{id}.webp').convert('RGBA')).copy()
    for q in range(4):
        y,x=(q//2)*C,(q%2)*C; t=T_[y:y+C,x:x+C]; L=cv2.cvtColor(t[...,:3].copy(),cv2.COLOR_RGB2LAB).astype(np.float32); piel=np.hypot(L[...,1]-128,L[...,2]-128)>17
        t[piel,3]=0; n,lb,st,_=cv2.connectedComponentsWithStats((t[...,3]>60).astype(np.uint8),connectivity=8)
        if n<2: continue
        g=st[1:,4].max(); ok=np.r_[False,st[1:,4]>max(700,g*.05)]; bien=cv2.dilate(ok[lb].astype(np.uint8),np.ones((3,3)))>0; t[~bien,3]=0
    return T_
def guarda(ids):
    for id in ids:
        O=np.zeros((2*C,2*C,4),np.uint8)
        for q,v in enumerate(CI):
            c=cel(id,v).copy(); y,x=(q//2)*C,(q%2)*C
            if id in ('1n','1m'):
                R,m,z=sube_portero(id,v,c); T_=T_ if q else limpia_reja(id); t=T_[y:y+C,x:x+C]; lt=t[...,:3].astype(int); t[(z>0)&(lt.min(-1)<130),3]=0
                if q==2: Image.fromarray(T_).save(CAB+f't{id}.webp',quality=90,method=6)
            else: R,m,_=sube(id,v,c)
            O[y:y+C,x:x+C,:3]=R; O[y:y+C,x:x+C,3]=np.where(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,255,0)
        Image.fromarray(O).save(CAB+f's{id}.webp',quality=88,method=6)
SU=len(sys.argv)>2
if __name__=='__main__' and 'todo' in sys.argv:
    for id in ('1j','1a'): Image.fromarray(limpia_reja(id)).save(CAB+f't{id}.webp',quality=90,method=6)
if __name__=='__main__' and sys.argv[1]=='todo': guarda([k for k in J if k!='26n' and k not in ('1j','1a') and k not in ('8j','14j','14a','9a','26m','26j','26a','2615j')])
elif __name__=='__main__': ver(sys.argv[1].split(','),'/tmp/su.png')
