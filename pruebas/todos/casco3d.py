# casco del portero con volumen: python3 casco3d.py -> añade 'h3' a fiel.json (n,m,j,a)
import sys,os,json,base64; os.chdir('/home/claude/t/todos')
import numpy as np, cv2; from constr import Vista,KP; from scipy.interpolate import RBFInterpolator
J='/home/claude/hero-stick/next/cab/fiel.json'; NF,NY=44,30; DEN=4.2   # DEN: mm hacia dentro para dejar fuera la línea del borde
AL={'F':0,'Q':45,'S':90,'B':180}
FJ=json.load(open(J))
def lados(V,mm):   # por altura (mm): izquierda y derecha del dibujo, a 'mm' del borde
    o=[]; ys=V.cy-(np.arange(512)+.5-256)/1.6
    for j in range(512):
        x=np.where(V.sd[j]>mm)[0]
        if len(x)>3: o.append((ys[j],(x[0]+.5-256)/1.6+V.cx,(x[-1]+.5-256)/1.6+V.cx))
    return np.array(o)[::-1]   # de abajo arriba
def BARRA(id,VI,f,mm):   # la barra vertical: su sitio de frente y en tres cuartos, a cuatro alturas
    cv={'n':[(920,185),(892,395)],'m':[(894,191),(864,396)],'j':[(906,190),(878,392)],'a':[(903,186),(880,400)]}[id[-1]]; V=VI['Q']; F=VI['F']; o=[]
    t,b=[np.array([(p[0]-512-256)/1.6+V.cx,V.cy-(p[1]-256)/1.6]) for p in cv]; ft=(f('TL')+f('TR'))/2; fb=np.array([f('ja')[0],f('ja')[1]]); return [(ft*(1-w)+fb*w,t*(1-w)+b*w) for w in (0,.33,.66,1)]
def hace(e):
    id='1'+e; F=Vista(id,'F'); VI={'F':F}; [VI.__setitem__(v,Vista(id,v,F)) for v in 'QSB']; D=KP[e]; L={v:lados(VI[v],{'n':5,'m':6.5,'j':8,'a':8.5}[e]) for v in 'FQSB'}; mm=lambda v,n:np.array(VI[v].mm(D[v][n]))
    al=lambda v:(L[v][0,0],L[v][-1,0]); print(id,{v:[round(float(q),1) for q in al(v)] for v in 'FQSB'})
    f=lambda n:mm('F',n); q=lambda n:mm('Q',n); s=lambda n:mm('S',n)
    # alturas de referencia: coronilla, arriba y abajo de la reja, barbilla
    ref={'F':[al('F')[0],(f('BL')[1]+f('BR')[1])/2,(f('TL')[1]+f('TR')[1])/2,al('F')[1]],'Q':[al('Q')[0],q('bn')[1],(q('tn')[1]+q('tf')[1])/2,al('Q')[1]],'S':[al('S')[0],s('bb')[1],(s('tb')[1]+s('tf')[1])/2,al('S')[1]]}
    y0,y1=ref['F'][0],ref['F'][3]; ref['B']=[al('B')[0],None,None,al('B')[1]]; print('  refs',{k:[None if a is None else round(float(a)) for a in v] for k,v in ref.items()})
    a_=lambda v,y:(np.interp(y,ref['F'],ref[v]) if v!='B' else y1-(y1-y)*1.0+(al('B')[1]-y1))   # altura del modelo -> altura en el dibujo
    t=np.linspace(0,1,NY); Yr=y0+(y1-y0)*(1-np.cos(np.pi*(t*.93+.07*t*t)))/2; Yr[-1]=y1-.4; Yr[0]=y0+.4
    ext=lambda v,y:np.array([np.interp(a_(v,y),L[v][:,0],L[v][:,1]),np.interp(a_(v,y),L[v][:,0],L[v][:,2])])
    fi=np.linspace(-np.pi,np.pi,NF+1); P=np.zeros((NY,NF+1,3)); ex=.86; sp=lambda a:np.sign(a)*np.abs(a)**ex; C=np.zeros((NY,3))
    k=np.array([1,4,6,4,1.])/16; suav=lambda a:np.convolve(np.pad(a,2,mode='edge'),k,'valid')
    eF=np.array([ext('F',y) for y in Yr]); eS=np.array([ext('S',y) for y in Yr]); w=suav((eF[:,1]-eF[:,0])/2); lo,hi=suav(eS[:,0]),suav(eS[:,1])
    for i,y in enumerate(Yr): C[i]=[w[i],(lo[i]+hi[i])/2,(hi[i]-lo[i])/2]; P[i,:,0]=w[i]*sp(np.sin(fi)); P[i,:,1]=y; P[i,:,2]=C[i,1]+C[i,2]*sp(np.cos(fi))
    base={v:np.array([a_(v,y) for y in Yr]) for v in 'FQSB'}; ref_=lambda A,B:RBFInterpolator(np.array(A),np.array(B),kernel='thin_plate_spline',smoothing=15)
    def sitio(p):   # el punto del casco que de frente se ve en p
        i=np.abs(Yr-p[1]).argmin(); c=np.abs(P[i,:,0]-p[0])+np.where(np.abs(fi)<1.6,0,999); return i,c.argmin()
    def pone(v):
        a=np.radians(AL[v]); u=P[...,0]*np.cos(a)+P[...,2]*np.sin(a); mn,mx=u.min(1),u.max(1); E=np.array([ext(v,y) for y in Yr]); X=E[:,:1]+(u-mn[:,None])/(mx-mn)[:,None]*(E[:,1:]-E[:,:1]); return np.stack([X,base[v][:,None]*np.ones_like(X)],-1),E
    def rasgo(v,nom,G,E):
        A,B=[],[]
        for m,n in nom: i,k_=sitio((f(m[0])+f(m[1]))/2*[0,1]+np.array([(-1 if m[0][1]=='L' else 1)*abs(f(m[0])[0]-f(m[1])[0])/2,0]) if isinstance(m,tuple) else m if isinstance(m,np.ndarray) else f(m)); A.append(G[i,k_]); B.append((n if isinstance(n,np.ndarray) else mm(v,n))-G[i,k_])
        print('  ',v,'desajuste',[(n[1] if isinstance(n[1],str) else 'barra',round(float(b[0])),round(float(b[1]))) for n,b in zip(nom,B)])
        for i in range(0,NY,3): A+=[np.array([E[i,0],G[i,0,1]]),np.array([E[i,1],G[i,0,1]])]; B+=[np.zeros(2)]*2
        return G+ref_(A,B)(G.reshape(-1,2)).reshape(G.shape)
    # el perfil da la profundidad de verdad de la visera: se corrige el volumen con ella
    G,E=pone('S'); GS=rasgo('S',[('TL','tb'),('BL','bb'),('co','co')],G,E); d_=GS[...,0]-G[...,0]; P[...,2]+=d_
    for i in range(NY):   # que la sección siga siendo una vuelta limpia
        c=np.argmax(P[i,:,2]); P[i,:,2]=suav(P[i,:,2]) if 2<i<NY-2 else P[i,:,2]; P[i,0]=P[i,-1]=(P[i,0]+P[i,-1])/2*[0,1,1]
    UV={'S':GS}; UV['F']=pone('F')[0]; UV['B']=pone('B')[0]; nq=[('TL','tn'),('TR','tf'),('BL','bn')]+BARRA(id,VI,f,mm); best=[]
    for g_ in range(20,56):
        AL['Q']=g_; G,E=pone('Q'); q_=[]
        for m,n in nq: i_,k_=sitio(m if isinstance(m,np.ndarray) else f(m)); q_.append(((n if isinstance(n,np.ndarray) else mm('Q',n))-G[i_,k_])[0])
        best.append((np.abs(q_).mean(),g_))
    AL['Q']=min(best)[1]; print('   tres cuartos a',AL['Q'],'grados; error medio',round(min(best)[0],1),'a 45:',round(dict((b,a) for a,b in best)[45],1))
    G,E=pone('Q'); UV['Q']=rasgo('Q',[('TL','tn'),('TR','tf'),('BL','bn'),('co','co'),('ch','ch')]+BARRA(id,VI,f,mm),G,E)
    # cuánto se desliza la cara por detrás de la reja al pasar de un dibujo al siguiente
    def en(G,p): return G[sitio(p)]
    dq=np.mean([mm('Q',n)-en(UV['Q'],f(n)) for n in ('e1','e2','bo')],0); eq=np.linalg.norm(UV['Q']-mm('Q','e1'),axis=-1); eq=np.where(np.abs(fi)[None]<1.7,eq,999); i_,k_=np.unravel_index(eq.argmin(),eq.shape); dsz=mm('S','e')-UV['S'][i_,k_]
    for v in 'FQSB':   # pasado el borde de cada dibujo no hay nada pintado: se queda en el borde
        a=np.radians(AL[v]); fz=np.sin(fi)*-np.sin(a)+np.cos(fi)*np.cos(a)
    print('   la cara se desliza',dq.round(),dsz.round()); UV['G']=UV['F'][:,::-1]; UV['C']=UV['B'][:,::-1]
    M=P.copy(); dx=np.gradient(M,axis=1); dx[:,0]=dx[:,-1]=(M[:,1]-M[:,-2])/2; dy=np.gradient(M,axis=0); n=np.cross(dx,dy); n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6); n*=np.sign((n*(M-M.mean((0,1)))).sum(-1).mean()); n[-1]=[0,1,0]; az=np.stack([np.tile(-np.sin(fi),(NY,1)),np.tile(np.cos(fi),(NY,1))],-1)*30000
    T=np.concatenate([P*50,n*30000]+[UV[v]*50 for v in 'FGQSBC']+[az],-1).reshape(-1,20); return {'aq':round(float(np.radians(AL['Q'])),4),'n':[NY,NF+1],'dq':[round(float(q),1) for q in dq],'ds':[round(float(q),1) for q in dsz],'d':base64.b64encode(np.clip(np.round(T),-32767,32767).astype('<i2').tobytes()).decode()}
if __name__=='__main__':
    j=json.load(open(J))
    for e in 'nmja': j['1'+e]['h3']=hace(e)
    json.dump(j,open(J,'w'),separators=(',',':')); print(os.path.getsize(J)//1024,'KB')
