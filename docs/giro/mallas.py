# frente -> tres cuartos -> perfil con geometría de cilindro y los ojos y la boca clavados: python3 mallas.py entrada.json salida.json ids
import json,sys,base64,numpy as np; from PIL import Image; from scipy.ndimage import maximum_filter1d,gaussian_filter1d
C='/home/claude/hero-stick/cab/'; J=json.load(open(sys.argv[1])); IDS=sys.argv[3].split(','); O={'F':(0,0),'Q':(512,0),'S':(0,512),'B':(512,512)}; q=np.radians
class V:
    def __init__(s,f,cel,v,es,m=1):
        im=np.asarray(Image.open(C+f+'.webp').convert('RGBA'))[...,3]; o=O[v]; a=im[o[1]:o[1]+512,o[0]:o[0]+512]; y=[];l=[];r=[]
        for j in range(511,-1,-1):
            k=np.where(a[j]>128)[0]
            if len(k): y.append(cel[1]-(j-256)/es); l.append((k[0]-256)/es+cel[0]); r.append((k[-1]+1-256)/es+cel[0])
        y,l,r=map(np.array,(y,l,r))
        if m<0: l,r=-r,-l
        s.y0,s.y1=y[0],y[-1]; g=np.arange(-260,215,2.); n=11; L=-gaussian_filter1d(maximum_filter1d(-np.interp(g,y,l),n),4); R=gaussian_filter1d(maximum_filter1d(np.interp(g,y,r),n),4); 
        for F_,sg in ((0,-1),(1,1)):
            v=(L,R)[F_]; w=sg*gaussian_filter1d(maximum_filter1d(sg*v,41),14); b=np.clip((-62-g)/40,0,1); v[:]=v+(w-v)*b
        s.g,s.c,s.h=g,(L+R)/2,(R-L)/2+4
    def x(s,f,Y): return np.interp(Y,s.g,s.c)+np.interp(Y,s.g,s.h)*np.sin(f)
def par(A,B,qd,LA,LB,N,rad=55,cara=True):
    Q=np.radians(qd); y1=max(A.y1,B.y1)+5; y0=min(A.y0,B.y0)-5; al=np.linspace(-np.pi/2,np.pi/2,N)
    def mapa(al,Y):
        n=al/(np.pi/2); kl=np.clip((-n-.15)/.85,0,1)**2; kr=np.clip((n-.15)/.85,0,1)**2; return A.x(np.clip(al-Q/2*(1-kl),-np.pi/2,np.pi/2),Y),B.x(np.clip(al+Q/2*(1-kr),-np.pi/2,np.pi/2),Y)
    # estira las filas en vertical: arriba y abajo de cada dibujo casan
    ys=np.linspace(y1,y0,N); fa=np.linspace(-np.pi/2,np.pi/2,721); P=np.zeros((N,N,4))
    for i,Y in enumerate(ys):
        a,b=mapa(al,Y); P[i,:,0]=a; P[i,:,1]=Y; P[i,:,2]=b; P[i,:,3]=Y
    # rasgos: lo que falta para que cada ojo y la boca caigan en su sitio, repartido mitad y mitad
    K=[]; D=[]
    for (ax,ay),(bx,by) in zip(LA,LB):
        a,b=mapa(fa,(ay+by)/2); i=np.argmin(np.abs((a-ax)+(b-bx))); m=(ay+by)/2; K.append(((a[i]+b[i])/2,m)); D.append((ax-a[i],ay-m,bx-b[i],by-m))
    K=np.array(K); D=np.array(D); G=lambda X,Z:np.exp(-(((X[:,None,0]-Z[None,:,0])/rad)**2+((X[:,None,1]-Z[None,:,1])/rad)**2)); W=np.linalg.solve(G(K,K)+1e-3*np.eye(len(K)),D)
    M=np.stack([(P[...,0]+P[...,2])/2,P[...,1]],-1).reshape(-1,2); E=(G(M,K)@W).reshape(N,N,4); P+=E*np.cos(al)[None,:,None]**.5
    z=(72 if cara else 0)*np.cos(al)[None,:]*np.sin(np.pi*np.linspace(0,1,N))[:,None]**.5; return np.concatenate([P,z[...,None],z[...,None]],-1)
def cod(P,e): return base64.b64encode(np.clip(np.round(P.reshape(-1,6)*e),-32767,32767).astype('<i2').tobytes()).decode()
for id in IDS:
    d=J[id]; e=d.get('e',50); N=33; oj,bo=d['oj'],d['bo']; mi=lambda L:[(-x,y) for x,y in L]; p2=lambda v:[(o[0],o[1]) for o in oj[v]]+[(bo[v][0],bo[v][1])]
    def cap(f,cel,es,cara):
        F,FG,Q,S=V(f,cel['F'],'F',es),V(f,cel['F'],'F',es,-1),V(f,cel['Q'],'Q',es),V(f,cel['S'],'S',es); LF,LQ=p2('F'),p2('Q'); LG=mi(LF); LG=[LG[1],LG[0],LG[2]]; no=([(0,40)],[(0,40)])
        qs=([LQ[0],LQ[2]],[(oj['S'][0][0],oj['S'][0][1]),(bo['S'][0],bo['S'][1])])
        z=lambda A,B,q,l: par(A,B,q,*l,N) if cara else par(A,B,q,[(A.x(0,0),0)],[(A.x(0,0),0)],N)*1
        if not cara:
            def z(A,B,q,l):
                global par; Lx=[]; return par0(A,B,q)
        return {'FQ':cod(z(F,Q,40,(LF,LQ)),e),'GQ':cod(z(FG,Q,40,(LG,LQ)),e),'QS':cod(z(Q,S,50,qs),e)}
    def par0(A,B,qd): 
        k=((A.x(0,-60),-60),); g=par.__globals__; return par(A,B,qd,[(0,900)],[(0,900)],N,cara=False)
    d['par'].update(cap('h'+id,d['cel'],1.6,True))
    if 'ct' in d: d['tp'].update(cap('t'+id,d['tc'],1.05,False))
json.dump(J,open(sys.argv[2],'w'),separators=(',',':'))
