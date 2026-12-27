# v95: la cabeza se ajusta ENTERA al retrato de la lámina: primero cámara y profundidad de los rasgos, luego el contorno
from cara import *
from scipy.interpolate import PchipInterpolator
class Cab5(Cab):
    def __init__(s,id):
        Cab.__init__(s,id); p=s.p; F,Q,S=p['F'],np.array(p['Q'][:6],float),p['S']; n=id[-1]=='n'; P=s.P
        ze=(S[0][0]+S[1][0])/2; pri=np.array([s.ex,ze,S[2][0]-6,S[3][0]-4,S[4][0]-2,F[2][1],F[3][1]],float); sg=np.array([3,6,7,6,6,4,4.])
        def pts(v): return np.array([[-v[0],0,v[1]],[v[0],0,v[1]],[1.5,v[5],v[2]],[0,v[6],v[3]],[0,s.chin,v[4]],[F[5][0],S[5][1],S[5][0]]])
        W=np.array([1,1,.7,1,1,.25])[:,None]
        def g(q): M,t=cam(q[:6]); return np.r_[(((pts(q[6:])@M.T+t)[:,:2]-Q)*W).ravel(),(q[6:]-pri)/sg*2.2,(q[3]-1)*15,q[1]*12,q[2]*20]
        r=least_squares(g,np.r_[.65,0,0,1,0,0,pri]).x; s.q=r[:6]; s.M,s.t=cam(s.q); s.v=r[6:]; s.res=np.abs((pts(s.v)@s.M.T+s.t)[:,:2]-Q).max(1); s.ex=s.v[0]; s.L3=pts(s.v)[:5]
        s.ny,s.my=s.v[5],s.v[6]; y=P[:,0]
        s.e=np.full(len(P),2.45 if n else 2.35); e=s.e[0]
        # perfil central suave: frente, ojos, base de nariz, boca y barbilla
        def frente(w0): k=(1-min(.95,s.ex/w0)**e)**(1/e); zc=np.interp(0,-y[::1],P[:,4]) if 0 else 0.; return s.v[1]/k
        s.ze0=frente(max(P[np.argmin(abs(y)),1],s.ex+22)); zm,zk=s.v[3],s.v[4]; f0=np.interp(-45,-y,P[:,2]); s.ze0=np.clip(s.ze0,zm-2,zm+9)
        px=np.array([s.chin-1,s.my,s.ny+4,0,40,60]); pz=np.array([zk-1,zm,(zm+s.ze0)/2+1.5,s.ze0,s.ze0+1.5,s.ze0-1.5]); ip=PchipInterpolator(px,pz); up=np.interp(-60,-y,P[:,2]); P[:,2]=np.where(y<60,ip(np.clip(y,s.chin-1,60)),P[:,2]+(pz[-1]-up)*np.clip((130-y)/70,0,1))
        P[:,3]=np.clip(s.v[2]-P[:,2],0,9 if n else 13)*np.exp(-((y-s.ny-1)/np.where(y>s.ny+1,12,6.5))**2); s.P=P; s.retrato5(); s.contorno5(); s.papada()
    def papada(s):   # bajo de la cara como en el perfil de la lámina: labios, barbilla redonda y suelo de la boca hasta el cuello
        P=s.P; y=P[:,0]; c0=s.chin; yy=np.r_[y[y>=-44],np.arange(np.floor(y[y>=-44].min())-2,c0+4,-2.5),c0+3,c0+1.6,c0+.6,c0]; f=lambda k:np.interp(-yy,-y,k); N=np.stack([yy]+[f(P[:,k]) for k in range(1,6)],1); s.e=f(s.e); s.w0=f(s.w0); d=yy-c0; g={'n':.55,'m':.8}.get(s.id[-1],1.); G=lambda a,b:np.exp(-((yy-a)/b)**2)
        N[:,3]+=g*(3.2*G(s.my+4,3.4)+2.8*G(s.my-4.5,3.2)); N[:,2]+=g*(-1.6*G(s.my-13,4.5)+1.4*G(c0+10,6)); N[:,2]-=11*np.clip(1-d/10,0,1)**2.2; zk=np.interp(10,d[::-1],N[::-1,2])
        t=np.interp(d,[0,1.6,4,8,14,22,34,48],[zk-18,zk-25,zk-35,zk-47,zk-58,zk-68,zk-82,zk-110]); N[:,5]=np.where(d<48,np.minimum(N[:,5],t),N[:,5]); N[:,4]=np.maximum(np.minimum(N[:,4],N[:,2]-9),N[:,5]+.5); N[-4:,1]=np.maximum(N[-4:,1],[9,8,6.5,5]); s.P=N
    def retrato5(s):   # retrato original, sin deformar
        d=s.D; s.rgb=d['rgb'].astype(np.float32); s.m=d['m']; s.cara=d['cara']; s.pelo=d['pelo']; s.cue=d['cuello']; s.w=lambda a:np.zeros_like(np.asarray(a,float)); s.dmax=s.res
    def ancho(s,r,e,obj):   # semianchura que hace tocar el contorno lejano
        lo,hi=8,110
        for _ in range(18):
            m=(lo+hi)/2; q=r.copy(); q[1]=m; x,z=sec(q,TT,e); v=s.pro(np.c_[x,np.full_like(x,r[0]),z]); k=np.argmax(v[:,0]); t=obj(v[k,1])
            if v[k,0]<t: lo=m
            else: hi=m
        return m
    def contorno5(s):
        c=s.contorno(); ys=np.array(sorted(c)); xs=np.array([c[y][0] for y in ys]); hid=np.array([c[y][1] for y in ys],bool); yb=s.pro([[0,s.chin,s.v[4]]])[0,1]; ye=s.pro([[s.ex,0,s.v[1]]])[0,1]
        ok=(ys>yb+3)&(ys<ye+2)&~hid; s.vis=ok.sum(); 
        # curva convexa y lisa por el contorno visible; arriba sigue casi vertical, como en la lámina
        yy,xx=ys[ok],xs[ok]; xo=envol(yy,xx) if len(yy)>8 else None; s.obj=None
        P=s.P; y=P[:,0]; w=P[:,1].copy(); w0=w.copy()
        if xo is not None:
            o=lambda v:np.interp(v,yy,xo); a,b=yy.min(),yy.max(); s.obj=(yy,xo)
            sol={}
            for i,r in enumerate(P):
                v=s.pro([[30,r[0],50]])[0,1]
                if a+1<v<b-1 and r[0]>s.chin+5: sol[i]=s.ancho(r,s.e[i],o)
            if len(sol)>4:
                ii=np.array(sorted(sol)); ws=np.array([sol[i] for i in ii]); yt=y[ii]
                # sube suave hasta la sien
                sien=max(ws.max()*1.02,min(w0[np.argmin(abs(y-10))],ws.max()*1.08)); m=(y<=yt.max())&(y>=yt.min()); w[m]=np.interp(-y[m],-yt,ws); up=y>yt.max(); k=np.clip((y-yt.max())/18,0,1); w=np.where(up,np.where(y<40,ws[0]+(sien-ws[0])*ss(k,0,1),sien*w0/np.interp(-40,-y,w0)),w); lo=y<yt.min(); w=np.where(lo,ws[-1]*np.sqrt(np.clip(1-((yt.min()-y)/(yt.min()-s.chin+3.5))**2,.05,1)),w)
        # plantilla redonda: suaviza el ruido y manda donde el pelo tapa el contorno
        g_=id_=s.id[-1]; chica=s.id[:-1] in('107','3','8','10','5'); T=([88,84,73,49,30] if chica else [88,86,77,53,34]) if id_=='n' else [82,80,69,46,30] if id_=='m' else ([80,79,72,55,37] if not chica else [79,77,66,43,28]) if id_=='a' else [79,77,65,42,27]; T=np.array(T,float)*(.97 if chica and id_!='n' else 1); tw=np.interp(-y,[0,20,45,70,85,-s.chin+1],np.r_[T,9 if id_!='n' else 13]); tw=np.where(y>0,T[0]*np.maximum(1,1)*np.where(y>40,w0/np.interp(-40,-y,w0),1),tw); al=.85 if id_=='j' else .35 if id_!='a' else .8; w=w*(1-al)+tw*al
        b=y<40; w[b]=envol(y[b],w[b])
        for _ in range(8): q=w.copy(); w[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
        t=np.clip((s.chin+15-y)/15,0,1); w=w*np.sqrt(1-.86*t**2.2); bu=np.exp(-((y+46)/20)**2); w=w*(1+{'n':.03,'a':.0}.get(s.id[-1],.06)*bu); s.e=s.e+.75*np.exp(-((y+40)/24)**2); P[:,1]=w; s.w0=w0
if __name__=='__main__':
    hs=[]
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else IDS
    for id in ids:
        c=Cab5(id); V,I=c.malla(); q=c.pro(V); Z,T,B=ras(np.c_[q[:,0]*1.5+256,(200-q[:,1])*1.5,q[:,2]],I,512,512); r=c.D['rgb'].astype(np.uint8).copy(); r[~c.D['m']]=200; r=np.ascontiguousarray(r)
        cc,_=cv2.findContours((T>=0).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(r,cc,-1,(255,0,255),1)
        for x,y,z in c.pro(c.L3): cv2.circle(r,(int(x*1.5+256),int((200-y)*1.5)),4,(255,0,0),1)
        for x,y in c.p['Q'][:6]: cv2.circle(r,(int(x*1.5+256),int((200-y)*1.5)),3,(0,255,0),1)
        # perfil y frente
        im=np.full((512,512,3),235,np.uint8); cv2.polylines(im,[np.array([(int(150+x[1]*1.3),int(230-x[0]*1.5)) for x in c.P])],False,(255,0,255),2); cv2.polylines(im,[np.array([(int(150-x[1]*1.3),int(230-x[0]*1.5)) for x in c.P])],False,(255,0,255),2); cv2.polylines(im,[np.array([(int(330+(x[2]+x[3])*1.3),int(230-x[0]*1.5)) for x in c.P])],False,(0,0,200),2)
        cv2.polylines(im,[np.array([(int(150+w*1.3),int(230-x[0]*1.5)) for x,w in zip(c.P,c.w0)])],False,(120,200,120),1)
        hs.append(cv2.resize(r[60:470,40:450],(250,250),interpolation=cv2.INTER_AREA)); print(id,'ang',np.round(np.degrees(c.q[:3])),'esc',round(c.q[3],2),'res',np.round(c.res,1),'v',np.round(c.v),'vis',c.vis,'W@0,-20,-45,-70,-85',[int(np.interp(-a,-c.P[:,0],c.P[:,1])) for a in (0,-20,-45,-70,-85)])
    Image.fromarray(np.vstack([np.hstack(hs[i:i+10]) for i in range(0,len(hs),10)])).save('/home/claude/t/p26/z.png')
