from cara5 import *
import base64
from scipy import ndimage as nd
CY=30.; NA,NE=64,90; VIEJA='/home/claude/hero-stick/next/cab/' ; OUT=C+'q5/'; import os; os.makedirs(OUT,exist_ok=True)
VJ=C+'viejas/'; 
if not os.path.isdir(VJ): import shutil; shutil.copytree(VIEJA,VJ)
def cerca(rgb,mask): ix=nd.distance_transform_edt(~mask,return_distances=False,return_indices=True); return rgb[ix[0],ix[1]]
sdf=lambda m:(nd.distance_transform_edt(m)-nd.distance_transform_edt(~m))/1.5
labf=lambda c:cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); rgbf=lambda L:cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)
def zcara(c,X,Y):   # profundidad de la piel para una rejilla
    U=np.linspace(-np.pi/2,np.pi/2,161); xs=np.linspace(-110,110,221); T=[]
    for r,e in zip(c.P,c.e): a,b=sec(r,U,e); T.append(np.interp(xs,a,b))
    T=np.array(T); y=c.P[:,0]; yi=np.interp(-Y,-y,np.arange(len(y))); return cv2.remap(T.astype(np.float32),((X+110)).astype(np.float32),yi.astype(np.float32),cv2.INTER_LINEAR)
GIRO={'n':(3.,1.03,1.02),'m':(4.,1.05,1.10),'j':(5.,1.08,1.24),'a':(2.5,1.05,1.06)}   # grados, ancho y alto del ojo en reposo
def ojo_solo(c,T,piel,id):   # 26: el contorno del ojo está medido en la lámina
    vv,uu=np.mgrid[0:512,0:256]; X=(uu+.5-256)/3; Y=102-(vv+.5)/2.25; q=c.pro(np.stack([X,np.clip(Y,c.P[-1,0],150),zcara(c,X,np.clip(Y,c.P[-1,0],150))],-1)); o=cv2.remap(np.load(C+'ojo_'+id+'.npy'),(q[...,0]*1.5+256).astype(np.float32),((200-q[...,1])*1.5).astype(np.float32),cv2.INTER_LINEAR)>127
    La=labf(T[:,:256].astype(np.float32)); osc=La[...,0]<70; d=nd.distance_transform_edt(o); cx=int(round(256-c.ex*3)); w=o&(np.abs(uu-cx)<16); cy=int(np.median(np.where(w)[0])); return o,(cx,cy),None
BOCAF={}
def iris7(b,id,dp):
    h=b.A[512:,:256,:3].astype(np.float32); L=labf(h); yy,xx=np.mgrid[0:512,0:256]; cx=256+b.ojo[0]*3; cy=(102-b.ojo[1])*2.25; ch=np.hypot(L[...,1]-128,L[...,2]-128); lp=labf(b.piel[None,None])[0,0]; el=((xx-cx)/(17*3))**2+((yy-cy)/(20*2.25))**2; w=(el<1)&(L[...,0]<lp[0]*.72); w=cv2.GaussianBlur(w.astype(np.float32),(0,0),1.)[...,None]; N=L.copy()
    v=ss(L[...,0],30,110)
    if id=='107n': N[...,1]=128+1*v; N[...,2]=128+2*v
    else: N[...,0]=np.clip(L[...,0]*1.25,0,255); N[...,1]=128+4+8*v; N[...,2]=128+8+36*v*(L[...,0]<175)
    h=h+dp
    return h*(1-w)+rgbf(N)*w
def limpia(c,out,piel,id):
    o,(cx,cy),top=ojo_solo(c,out,piel,id); half=out[:,:256].astype(np.float32); g,sx,sy=GIRO[id[-1]]; g=8. if id in('7n','7m') else g; a=np.clip(cv2.GaussianBlur(nd.binary_dilation(o,structure=np.array([[0,0,0],[1,1,1],[1,1,1]],bool)).astype(np.float32),(0,0),.8),0,1)
    # el ojo se endereza en milímetros (la textura tiene 3 x 2,25 px por mm)
    t=np.radians(g); R_=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]); K=np.diag([3,2.25]); A_=K@R_@np.diag([sx,sy])@np.linalg.inv(K); Mt=np.c_[A_,np.array([cx,cy])-A_@np.array([cx,cy])]
    base=np.empty_like(half); base[:]=piel; col_=cerca(half,o); oj=cv2.warpAffine(col_,Mt,(256,512),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); al=cv2.warpAffine(a,Mt,(256,512),flags=cv2.INTER_LINEAR)
    yy,xx=np.mgrid[0:512,0:256]; ys=np.where(al.max(1)>.5)[0]; y1=ys.max(); c.lid=102-ys.min()/2.25; c.ojo=((cx-256)/3,102-cy/2.25); c.baj=102-y1/2.25
    suc=(labf(half)[...,0]<labf(piel[None,None])[0,0,0]*.62)&~nd.binary_dilation(o,iterations=3)&~((np.abs(xx-256)<20*3)&(np.abs(yy-(102-c.ny)*2.25)<24)); w_=cv2.GaussianBlur(nd.binary_dilation(suc,iterations=5).astype(np.float32),(0,0),1.5)[...,None]; half=half*(1-w_)+piel*w_
    # por debajo del ojo se conserva la piel de la lámina (pecas y nariz); la boca se borra
    b=half.copy(); br=ss(yy,y1-2,y1+4); nar=(xx>256-22*3)*1.; ny=(102-c.ny)*2.25; keepn=ss(xx,256-20*3,256-16*3)*ss(yy,ny-22,ny-14); br=np.maximum(br,keepn*(1-al))
    my_=(102-c.my)*2.25; bo=(((xx-256)/72.)**2+((yy-my_-6)/36.)**2<1)*1.; bo=cv2.GaussianBlur(bo.astype(np.float32),(0,0),2.5); br=br*(1-bo); fl=np.linalg.norm(labf(half)-labf(piel[None,None])[0,0],axis=-1); 
    h=base*(1-br[...,None])+b*br[...,None]; h=h*(1-al[...,None])+oj*al[...,None]
    r=h[:,::-1].copy(); R0=out[:,256:].astype(np.float32); kr=(ss(256-1-xx,0,1)*0+ (1-ss(xx,16*3,20*3))*ss(yy,ny-22,ny-14))[...,None]*(1-bo[:,::-1])[...,None]*.8; r=r*(1-kr)+R0*kr; r=np.where(((yy>my_-26)&(xx<60))[...,None],np.where((bo[:,::-1]>.02)[...,None],r*0+h[:,::-1],r),r)
    return np.hstack([h,r])
SOLO=False; FA=30
disco=lambda r:(lambda a:(a[0]**2+a[1]**2)<=r*r)(np.mgrid[-r:r+1,-r:r+1])
def lisa(m,r):   # silueta sin puntas
    g=np.pad(m,40,mode='edge') if 0 else np.pad(m,40); d=nd.distance_transform_edt(g)>r; o=nd.distance_transform_edt(~d)<=r; return o[40:-40,40:-40]
def cola_en(c,D,M,t):   # zona del recogido vista desde una cámara
    q=np.array([[0,y,z] for z,y in D['cola']],float)@M.T+t; m=np.zeros((512,512),np.uint8); cv2.fillPoly(m,[np.array([(int(a[0]*1.5+256),int((200-a[1])*1.5)) for a in q],np.int32)],1); return m>0
MF=np.eye(3); MS=np.array([[0,0,1],[0,1,0],[-1,0,0]],float); TS_=np.array([35.,0,0])
def silueta(c,id,H0,Hv,cz):
    fz=np.load(C+'fs_'+id+'.npz'); D=CB[id]; esc=c.q[3]; els=np.linspace(90,-90,NE+1); O=np.array([0,CY,cz])
    def radio(m,M,t,k):   # radio de la silueta por ángulo: derecha e izquierda
        o=(O@M.T+t)[:2]; r=np.arange(0,260,.5); R=[]
        for sg in (1,-1):
            a=np.radians(els)[:,None]; X=(o[0]+sg*np.cos(a)*r)*1.5+256; Y=(200-(o[1]+np.sin(a)*r))*1.5; v=cv2.remap(m.astype(np.float32),X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR)>.5; R.append(np.where(v.any(1),(v*r).max(1),0)/k)
        return R
    lim=lambda m,cx_:m
    mQ=c.pelo|(c.cara&(np.mgrid[0:512,0:512][0]<(200-c.pro([[0,20,0]])[0,1])*1.5)); mF=fz['F'].copy(); mS=fz['S'].copy(); cu=np.zeros((512,512),bool)
    f=src(id)[:512,:512,3]>128; yy=np.mgrid[0:512,0:512][0]; mF|=f&(yy<270); mS|=(fz['Sm'])&(yy<270)
    if 'cola' in D: mQ&=~nd.binary_dilation(cola_en(c,D,c.M,c.t),iterations=9); mS&=~nd.binary_dilation(cola_en(c,D,MS,TS_),iterations=7)
    rr=15 if id[:-1] in('7','14','4','9','11') else 7
    mQ,mF,mS=[lisa(nd.binary_fill_holes(nd.binary_closing(np.pad(x,20),iterations=4))[20:-20,20:-20],rr) for x in (mQ,mF,mS)]
    qd,qi=radio(mQ,c.M,c.t,esc); fd,fi=radio(mF,MF,np.zeros(3),1); sd_,si=radio(mS,MS,TS_,1); fm=(fd+fi)/2 if not isinstance(fd,list) else fd; fm=(np.array(fd)+np.array(fi))/2; tq=(np.mean(qd[:6])+np.mean(qi[:6]))/2; kF=np.clip(tq/max(1,np.mean(fm[:6])),.85,1.2); kS=np.clip(tq/max(1,(np.mean(sd_[:6])+np.mean(si[:6]))/2),.85,1.2)
    psi=np.degrees(c.q[0]); a1=90-psi; a2=90+psi   # derecha y espalda-izquierda del retrato
    if 'cola' in D:   # con recogido, detrás manda el volumen anterior, a la escala del retrato
        r0=np.array([np.interp(a1,np.arange(NA+1)/NA*360-180,Hv[i]) for i in range(NE+1)]); k=np.median((qd/np.maximum(r0,1))[6:38]); k=np.clip(k,.95,1.2); c.kH=k; return Hv*k*.99
    az=np.abs(np.arange(NA+1)/NA*360-180); out=np.zeros((NE+1,NA+1)); el=els
    for i in range(NE+1):
        lat=.5*fm[i]*kF+.25*(qd[i]+qi[i]); fr=sd_[i]*kS; at=.6*si[i]*kS+.4*qi[i]
        k=np.array([0,a1,90 if a1<78 else a1+6,a2 if a2>98 else 100,180.]); v=np.array([fr,qd[i],lat,qi[i],at]); 
        if el[i]<8: v[0]=v[1]=0 ; v[2]=lat if i<50 else Hv[i][NA//4]
        k,ix=np.unique(k,return_index=True); out[i]=np.interp(az,k,v[ix])
    bajo=(el<8)[:,None]; tr=np.clip((el-(-6))/22,0,1)[:,None]; 
    largo=id[:-1] in('107','5')
    d_=np.where(az[None]<62,Hv,np.where(out>0,out,Hv)); w=ss(az,58,84)[None]; low=Hv*(1-w)+np.maximum(d_,Hv*.8)*w; out=out*tr+low*(1-tr)
    out=np.where(el[:,None]>76,out*(1-ss(el,76,88)[:,None])+out[:7].mean()*ss(el,76,88)[:,None],out); G3=np.hstack([out[:,:-1]]*3); G3=nd.gaussian_filter(np.pad(G3,((8,8),(0,0)),mode='edge'),(2.2,3.2))[8:-8][:,NA:2*NA+1]; c.kH=1.
    for i in range(NE+1):
        if els[i]>52: w=ss(els[i],52,84); G3[i]=G3[i]*(1-w)+nd.gaussian_filter1d(np.r_[G3[i,:-1],G3[i,:-1],G3[i,:-1]],12)[NA:2*NA+1]*w
    return G3*.975
def corona(tx,el,az,med):   # rizos de la coronilla: mechones curvos limpios que salen del remolino, con los tonos de la lámina
    H,W=tx.shape[:2]; k=ss(el,46,60)[...,None]; r=90-el; a=np.radians(az); x=r*np.sin(a); y=r*np.cos(a); L=labf(tx); base=np.empty_like(L); base[:]=med; rs=np.random.RandomState(5); o=np.zeros((900,900,3),np.float32); o[:]=med; S=10
    for i in range(46):   # del borde al centro, como tejas
        ro=46-i*.92; t=i*2.399; c=np.array([450+ro*np.sin(t)*S,450+ro*np.cos(t)*S]); d=t+1.0; P=[]; n=16; w0=62+rs.rand()*22; l=150+rs.rand()*50
        for s_ in (1,-1):
            q=[]
            for j in range(n+1):
                u=j/n; g=d+u*1.5; m=c+np.array([np.sin(d+u*.75),np.cos(d+u*.75)])*l*u; q.append(m+s_*np.array([np.cos(g),-np.sin(g)])*w0*.5*np.sin(np.pi*min(1,.25+u*.75))**.8)
            P+=q if s_>0 else q[::-1]
        P=np.array(P,np.int32); f=.93+rs.rand()*.13; cv2.fillPoly(o,[P],(float(med[0]*f),float(med[1]),float(med[2])),cv2.LINE_AA); cv2.polylines(o,[P[:n+1]],False,(float(med[0]*.42),float(med[1]+4),float(med[2]-4)),5,cv2.LINE_AA)
        q=(P[3:n-3]*.35+P[::-1][3:n-3]*.65).astype(np.int32); cv2.polylines(o,[q],False,(float(min(255,med[0]*1.17)),float(med[1]-1),float(med[2])),9,cv2.LINE_AA)
    N=cv2.remap(o,(450+x*S).astype(np.float32),(450+y*S).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return tx*(1-k)+rgbf(N)*k
def coleta(co):
    q=np.array(co,float); o_=q.min(0)-20; m=np.zeros((900,900),np.uint8); cv2.fillPoly(m,[((q-o_)*2).astype(np.int32)],1); m=nd.binary_opening(nd.binary_closing(m>0,structure=disco(12)),structure=disco(8)); l,k_=nd.label(m); j=np.bincount(l.ravel()); j[0]=0; m=cv2.GaussianBlur((l==j.argmax()).astype(np.float32),(0,0),6)>.5; cc=max(cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0]; return [[round(float(v),1) for v in p_/2+o_] for p_ in cc[::max(1,len(cc)//70)]]
def hornea(id):
    c=Cab5(id); B=np.asarray(Image.open(VJ+'q'+id+'.webp').convert('RGBA')).astype(np.float32).copy(); A=B.copy(); org=c.D['rgb'].astype(np.float32)
    toma=lambda img,V,o=cv2.INTER_CUBIC:(lambda q:cv2.remap(img.astype(np.float32),(q[...,0]*1.5+256).astype(np.float32),((200-q[...,1])*1.5).astype(np.float32),o,borderMode=cv2.BORDER_REPLICATE))(c.pro(V))
    # --- piel
    vv,uu=np.mgrid[0:512,0:512]; x=(uu+.5-256)/3; y=102-(vv+.5)/2.25; ya=np.clip(y,c.P[-1,0],150); nzy=c.F[2][1]; cen=ss(nzy-9-y,0,4)*(1-ss(x,20,30)); xm=np.where(x>0,-x,x)
    ojos=np.zeros((512,512),bool); yy,xx=np.mgrid[0:512,0:512]; mx,my=(xx-256)/1.5,200-yy/1.5
    q=c.pro([(-c.ex,0,c.zs(-c.ex,0)),(c.ex,0,c.zs(c.ex,0)),(0,c.F[3][1],c.zs(0,c.F[3][1])),(1,nzy,c.zs(1,nzy))])[:,:2]
    n_=id[-1]=='n'; oj=lambda k:((mx-q[k,0])/(27 if n_ else 23))**2+((my-q[k,1]-4)/(27 if n_ else 23))**2<1
    piel=np.median(c.rgb[nd.binary_erosion(c.cara,iterations=6)&(((mx-q[0,0]+4)/18)**2+((my-q[2,1])/14)**2<1)],0)
    buena=nd.binary_erosion(c.cara,iterations=3); L=labf(c.rgb)[...,0]; Lp=labf(piel[None,None])[0,0,0]
    zona=oj(0)|oj(1)|(((mx-q[0,0]-3)/32)**2+((my-q[0,1]-14)/24)**2<1)|(((mx-q[1,0]-1)/24)**2+((my-q[1,1]-13)/22)**2<1)|(((mx-q[2,0])/30)**2+((my-q[2,1])/12)**2<1)|(((mx-q[3,0])/16)**2+((my-q[3,1]-6)/22)**2<1)
    ojc=nd.binary_dilation(np.load(C+'ojo_'+id+'.npy')>60,iterations=3); zona|=ojc; buena|=ojc&c.m
    osc=nd.binary_dilation((L<Lp*.80)&~zona,iterations=4); buena&=~osc
    w=np.clip(cv2.GaussianBlur((nd.distance_transform_edt(buena)>1).astype(np.float32),(0,0),1.3),0,1); w=np.where(buena,w,w*.0+0)
    img=c.rgb*w[...,None]+piel*(1-w[...,None])
    c.img=img; pt=lambda X:toma(img,np.stack([X,ya,zcara(c,X,ya)],-1))
    pn=toma(img,np.stack([x,ya,np.full_like(x,c.zs(2,nzy))],-1)); pn=np.where((labf(pn)[...,0]>Lp-9)[...,None],piel,pn); a=pt(xm); b=pt(x); lm=np.where(x>0,np.where(ya>nzy+5,5,14),15); kn=((1-ss(np.abs(x)-lm,0,4))*ss(ya,nzy-15,nzy-12)*(1-ss(ya,nzy+20,nzy+25)))[...,None]; b=b*(1-kn)+pn*kn; a=a*(1-kn)+pn*kn; kc=(ss(np.abs(x),2.5,8)*(ya>nzy+16)+(ya<=nzy+16))[...,None]; a=a*kc+piel*(1-kc); s_=np.where(x>0,cen,0)[...,None]; out=a*(1-s_)+b*s_; wd=np.interp(-ya,-c.P[:,0],c.P[:,1]); k=ss(np.abs(x),wd-9,wd-3)[...,None]; out=out*(1-k)+piel*k; k=ss(-(y-c.chin),-7,-3)[...,None]; out=out*(1-k)+piel*k
    if SOLO: c.cruda=out; c.piel=piel; return c
    out=limpia(c,out,piel,id)
    A[512:,:512,:3]=np.clip(out,0,255); A[512:,:512,3]=255
    if id in ('107n','10n'):   # su lámina de 7 años no trae retrato grande: los ojos salen de la de 12, más redondos
        b=hornea(id[:-1]+'m'); b0=b; b=hornea('5n' if id=='107n' else '3n'); hm=iris7(b,id,piel-b.piel); sx_,sy_=1.,1.; yy,xx=np.mgrid[0:512,0:256].astype(np.float32); cxn,cxm=256-c.ex*3,256+b.ojo[0]*3; cy=102*2.25; cym=(102-b.ojo[1])*2.25; mapa=cv2.remap(hm.astype(np.float32),((xx-cxn)/sx_+cxm).astype(np.float32),((yy-cy)/sy_+cym).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); y1=cy+((102-b.ojo[1])*0+27)*sy_; q_=(1-ss(yy,y1-4,y1+6))[...,None]; g_=A[512:,256:512,:3]; h_=A[512:,:256,:3]; ny=(102-c.ny)*2.25; zz=ss(yy,cy+16,cy+34)[...,None]*0; lim=np.where(yy<y1,1,0)[...,None]; base=np.ones_like(h_)*piel; h_=mapa*q_+(h_ if 0 else base)*(1-q_); nz_=((((xx+0-0)/(18*3))<1)&(np.abs(yy-ny)<20))[...,None]; gg=mapa[:,::-1]*q_[:,::-1]+base*(1-q_); A[512:,:256,:3]=h_; A[512:,256:512,:3]=np.where(nz_,np.minimum(g_,gg),gg); A[:]=np.clip(A,0,255); c.lid=(b.lid-b.ojo[1])*sy_; c.ojo=(-c.ex,0.); c.baj=(b.baj-b.ojo[1])*sy_; b=b0
    c.oreja=None
    if id=='10n':
        z0,z1,y0,y1=b.oreja; vv,uu=np.mgrid[0:512,0:512]; Z_=(uu+.5-256)/1.5-35; Y_=200-(vv+.5)/1.5; r_=(Z_>-86)&(Z_<0)&(Y_<40)&(Y_>-60); A[512:,512:,3]=np.where(r_,12,A[512:,512:,3]); r_=(Z_>z0-9)&(Z_<z1+9)&(Y_>y0-9)&(Y_<y1+9); A[512:,512:,3]=np.where(r_,b.A[512:,512:,3],A[512:,512:,3]); A[512:,512:,:3]=np.where(r_[...,None],b.A[512:,512:,:3]+(piel-b.piel)*.8,A[512:,512:,:3]); A[:]=np.clip(A,0,255); ec=np.array(c.p['Q'][5],float); c.mo=((mx-ec[0])/20)**2+((my-ec[1])/28)**2<1; c.oreja=b.oreja; c.oe=max(r[1] for r in c.P if y0<r[0]<y1)+b.oe-max(r[1] for r in b.P if y0<r[0]<y1)
    if id!='10n':   # oreja: la del retrato, en su sitio
        ec=np.array(c.p['Q'][5],float); ec=ec+c.w(ec[None])[0]; rx,ry=(24,32) if n_ else (20,28); e_=((mx-ec[0])/rx)**2+((my-ec[1])/ry)**2<1; m=nd.binary_opening(nd.binary_fill_holes(nd.binary_closing(c.cara&e_,iterations=3))&e_,iterations=2); l,k=nd.label(m); j=np.bincount(l.ravel(),minlength=k+1); j[0]=0; m=l==j.argmax(); c.mo=m
        yy,xx=np.where(m); u=(xx-256)/1.5; v=200-yy/1.5; u0,u1=np.percentile(u,[.3,99.7]); v0,v1=np.percentile(v,[.3,99.7]); Lz=38. if n_ else 33.; y0,y1=v0,v1; oe=80.
        for _ in range(6):   # la oreja sale hacia fuera: pegada delante, algo despegada detrás
            w_=max(r[1] for r in c.P if y0<r[0]<y1); ym=(y0+y1)/2; f=lambda x,z:c.M[0]@np.array([x,ym,z])+c.t[0]; z1=(u1-f(-(w_-5),0))/c.M[0,2]; k=np.sin(1.35); de=np.clip((f(-(w_-5),z1-Lz)-u0)/(c.M[0,0]*k),11,19); Lz=float(np.clip(((u1-u0)-de*k*c.M[0,0])/c.M[0,2],26,46)); oe=w_-5+de; g=lambda v_,x,z:(v_-c.t[1]-c.M[1,0]*x-c.M[1,2]*z)/c.M[1,1]; y0,y1=g(v0,-(oe+w_)/2,z1-Lz/2),g(v1,-(oe+w_)/2,z1-Lz/2)
        y0-=2; y1+=2; z0=z1-Lz-1; z1+=1; dz=10. if n_ else 0.; z0-=dz; z1-=dz; c.oreja=[z0,z1,y0,y1]; c.oe=oe
        vv,uu=np.mgrid[0:512,0:512]; Z_=(uu+.5-256)/1.5-35; Y_=200-(vv+.5)/1.5; p_=(z1-Z_)/(z1-z0); X_=-(w_-5+(oe-w_+5)*np.sin(np.clip(np.maximum(0,p_)*1.45,0,1.35))); so=np.clip(sdf(nd.binary_dilation(m,iterations=2)),-9,9); so1=np.clip(sdf(m),-9,9); V_=np.stack([X_,Y_,Z_+dz],-1); co=toma(c.rgb,V_); ao=toma(so,V_,cv2.INTER_LINEAR); fd=ss(Z_,z1-20,z1-13)*(1-ss(Y_,y1-14,y1-6)); a1=toma(so1,V_,cv2.INTER_LINEAR); ao=np.where(fd>.5,np.where(a1>0,a1*4,a1*60-2),ao); r_=(Z_>z0-9)&(Z_<z1+9)&(Y_>y0-9)&(Y_<y1+9)
        A[512:,512:,:3]=np.where(r_[...,None],co,A[512:,512:,:3]); A[512:,512:,3]=np.where(r_,np.clip(128+ao*13,12,255),A[512:,512:,3])
    if id in('10n','10m','10j'):   # el mechón le tapa la oreja en su retrato: se usa la suya de adulta
        o_=hornea('10a'); a0,a1,b0,b1=o_.oreja; z0,z1,y0,y1=c.oreja; vv,uu=np.mgrid[0:512,0:512]; Z_=(uu+.5-256)/1.5-35; Y_=200-(vv+.5)/1.5; r_=(Z_>z0-9)&(Z_<z1+9)&(Y_>y0-9)&(Y_<y1+9); zz=a0+(Z_-z0)/(z1-z0)*(a1-a0); yy_=b0+(Y_-y0)/(y1-y0)*(b1-b0); q4=cv2.remap(o_.A[512:,512:].astype(np.float32),((zz+35)*1.5+256-.5).astype(np.float32),((200-yy_)*1.5-.5).astype(np.float32),cv2.INTER_LINEAR); q4[...,:3]+=(piel-o_.piel); A[512:,512:]=np.where(r_[...,None],np.clip(q4,0,255),A[512:,512:])
    if 'cola' in CB[id]:   # trasera de la coleta: cambia de sitio
        A[512:656,826:1022]=cv2.resize(B[512:656,:256],(196,144),interpolation=cv2.INTER_AREA)
    # --- pelo: volumen liso; las puntas van aparte
    D=CB[id]; H=np.frombuffer(base64.b64decode(D['h']),np.uint8).reshape(NE+1,NA+1).astype(float); cz=D['cz']; W3=np.hstack([H[:,:-1]]*3); W3=nd.gaussian_filter(nd.grey_opening(np.pad(W3,((6,6),(0,0)),mode='edge'),size=(9,9) if id.rstrip('nmja') in ('7','14','4','9','11') else (7,7)),(1.1,1.2))[6:-6]*(.985 if id.rstrip('nmja') in ('7','14','4','9','11') else 1); Hs=silueta(c,id,H,W3[:,NA:2*NA+1].copy(),cz)
    V,I=c.malla(); 
    d=V-[0,CY,cz]; TW,TH=1024,512; r=np.linalg.norm(d,axis=1); 
    # radio de la piel visto desde el centro del pelo
    Yd=np.linspace(c.P[0,0],c.P[-1,0],400); G=np.zeros((NE+1,NA+1)); rows=np.stack([np.interp(-Yd,-c.P[:,0],c.P[:,k_]) for k_ in range(6)],1); ee=np.interp(-Yd,-c.P[:,0],c.e)
    for r_,e_ in zip(rows,ee):
        xs,zs_=sec(r_,np.linspace(-np.pi,np.pi,361),e_); dx,dy,dz=xs,r_[0]-CY,zs_-cz; rr=np.sqrt(dx*dx+dy*dy+dz*dz); i=np.clip(np.round((90-np.degrees(np.arcsin(dy/rr)))/180*NE).astype(int),0,NE); j=np.round((np.arctan2(dx,dz)+np.pi)/(2*np.pi)*NA).astype(int); np.maximum.at(G,(i,j),rr)
    G=np.maximum(G,nd.grey_dilation(G,size=(3,3))*(G==0)); els=np.radians(np.linspace(90,-90,NE+1)); 
    c.Hraw=Hs; ylim=(CY+Hs*np.sin(els)[:,None])>c.chin+22; Hs=np.where(ylim&(G>0),np.maximum(Hs,G+3.5),Hs); azg=np.degrees(np.arange(NA+1)/NA*2*np.pi-np.pi)[None]; eg=np.linspace(90,-90,NE+1)[:,None]; kf=(1-ss(np.abs(azg),50,74))*(1-ss(eg,12,44))*(G>0)*ylim; Gs=nd.gaussian_filter(np.where(G>0,G,Hs),(1.5,1.5)); Hs=Hs*(1-kf)+(np.maximum(Gs,G)+4.5)*kf; H2=np.minimum(Hs,250); largo=id.rstrip('nmja') in ('107','5'); azg=np.degrees(np.arange(NA+1)/NA*2*np.pi-np.pi)[None]; yg=CY+H2*np.sin(els)[:,None]
    if not largo: k_=ss(np.abs(azg),42,58)*(1-ss(np.abs(azg),112,135))*(1-ss(yg,28,58))*(yg>-34)*(G>0); H2=H2*(1-k_)+np.minimum(H2,G+7)*k_
    H2=nd.gaussian_filter(np.hstack([H2[:,:-1]]*3),(.7,.7))[:,NA:2*NA+1]
    Gd=nd.grey_dilation(G,size=(5,5)); H2=np.where((eg>25)&(Gd>0),np.maximum(H2,Gd+3),H2)
    AX=(np.arange(TW)+.5)/TW*2*np.pi-np.pi; EY=np.pi/2-(np.arange(TH)+.5)/TH*np.pi; aX,eY=np.meshgrid(AX,EY)
    hh=cv2.remap(H2.astype(np.float32),((aX+np.pi)/(2*np.pi)*NA).astype(np.float32),((np.pi/2-eY)/np.pi*NE).astype(np.float32),cv2.INTER_CUBIC); P3=np.stack([hh*np.cos(eY)*np.sin(aX),CY+hh*np.sin(eY),cz+hh*np.cos(eY)*np.cos(aX)],-1)
    du=np.roll(P3,-1,1)-np.roll(P3,1,1); dv=np.gradient(P3,axis=0); N=np.cross(dv,du); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9; N=np.where((N*(P3-[0,CY,cz])).sum(-1,keepdims=True)<0,-N,N); cara_=(N@c.M.T)[...,2]/c.q[3]
    pel=c.pelo.copy(); dk=lambda r:(lambda a:(a[0]**2+a[1]**2)<=r*r)(np.mgrid[-r:r+1,-r:r+1])
    if c.oreja: zo=nd.binary_dilation(c.mo,iterations=26)&(my<np.where(c.mo.any(1))[0].mean()*-1/1.5+206); po=nd.binary_opening(pel,dk(6)); pel=np.where(zo,po,pel)
    lp,kp=nd.label(pel); jp=np.bincount(lp.ravel(),minlength=kp+1); jp[0]=0; pel=np.isin(lp,np.where(jp>400)[0]); dm=nd.binary_erosion(c.m,iterations=5); lab_=cerca(pel.astype(np.uint8)[...,None],dm)[...,0]>0; sd=np.clip(sdf(lab_),-9,9)
    dentro=nd.binary_erosion(pel,iterations=3); borde=~nd.binary_erosion(c.m,iterations=7); Lh=labf(c.rgb)[...,0]; dentro&=~(borde&(Lh<np.median(Lh[dentro])*.8)); col=cerca(c.rgb,dentro)
    med=np.median(labf(c.rgb)[nd.binary_erosion(pel,iterations=5)],0); hv=B[:512]; mv=np.median(labf(hv[...,:3])[hv[...,3]>200],0)
    if id[:2]=='11' : Lc=labf(col); f=mv[0]/med[0]; Lc[...,0]=np.clip(mv[0]+(Lc[...,0]-med[0])*1.35,0,255); Lc[...,1:]=mv[1:]+(Lc[...,1:]-med[1:])*.6; col=rgbf(Lc); med=mv
    vie=rgbf(labf(hv[...,:3])+(med-mv)*[.8,1,1]); sv=(hv[...,3]-128)/13
    sn=toma(sd,P3,cv2.INTER_LINEAR); az=np.degrees(aX); el=np.degrees(eY); Yh=P3[...,1]; lim_=-104.; amp=.12+.5*ss(Yh,5,45); azr=np.where(az<lim_,lim_+(lim_-az)*amp,az); elr=np.where(el>76,76-(el-76)*.8,el)
    near=cv2.remap(toma(col,P3).astype(np.float32),((azr+180)/360*TW-.5).astype(np.float32),((90-elr)/180*TH-.5).astype(np.float32),cv2.INTER_LINEAR); fz=np.load(C+'fs_'+id+'.npz'); Lq=labf(c.rgb)[nd.binary_erosion(pel,iterations=5)]; qs=[5,25,50,75,95]
    def vista(rgb,h,m,no,S_=False):   # pelo de otra vista de la lámina con los tonos del retrato
        r=rgb.astype(np.float32); Lb=labf(r); q0=Lb[nd.binary_erosion(h,iterations=8)]; mb=np.median(q0,0); g=nd.binary_erosion(h,iterations=4)&~nd.binary_dilation(no,iterations=6); fuera=nd.binary_dilation(~m|no,iterations=13); g&=~(fuera&(Lb[...,0]<mb[0]*.75)); gr=(np.ptp(r,-1)<30)&(r[...,2]>r[...,0]-6)&(np.abs(mb[1:]-128).sum()>12); g&=~nd.binary_dilation(gr,iterations=2); a_=np.percentile(q0[:,0],qs); b_=np.percentile(Lq[:,0],qs); Lb[...,0]=np.interp(Lb[...,0],np.r_[0,a_+np.arange(5)*.01,255],np.r_[0,b_,255]); Lb[...,1:]+=np.median(Lq,0)[1:]-mb[1:]
        if id[:2]=='11': Lb[...,0]=np.clip(mv[0]+(Lb[...,0]-np.median(Lq,0)[0])*1.35,0,255); Lb[...,1:]=mv[1:]+(Lb[...,1:]-np.median(Lq,0)[1:])*.6
        fi=cerca(rgbf(Lb),g); 
        if S_: k=cv2.GaussianBlur(nd.binary_dilation(no&~h,iterations=22 if id=='10n' else 9).astype(np.float32),(0,0),4)[...,None]; fi=fi*(1-k)+cv2.GaussianBlur(fi.astype(np.float32),(0,0),9)*k
        return fi
    nada=np.zeros((512,512),bool); orB=(np.abs(mx)>50)&(my<16)&(labf(fz['Brgb'])[...,0]>1.25*np.median(labf(fz['Brgb'])[...,0][nd.binary_erosion(fz['B'],iterations=8)])); cb_=vista(fz['Brgb'],fz['B']&~nd.binary_dilation(orB,iterations=5),fz['Bm'],nada); cs_=vista(fz['Srgb'],fz['S'],fz['Sm'],nd.binary_dilation(fz['Sno'],iterations=20 if id=='10n' else 9) if id in('10n','10m','10j') else fz['Sno'],True); R_=lambda im,h_: cv2.remap(im.astype(np.float32),h_.astype(np.float32),((200-Yh)*1.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    tr=R_(cb_,-P3[...,0]*1.5+256); ts=R_(cs_,(P3[...,2]+35)*1.5+256); wb=(1-ss(az,-146,-134))[...,None]; wl=(1-ss(az,-108,-98))[...,None]; tx=near*(1-wl)+ts*wl; tx=tx*(1-wb)+tr*wb; ks=((1-ss(np.maximum(cara_,np.maximum(np.abs(N[...,0])*.9,-N[...,2])),.22,.42))*ss(el,38,50))[...,None]; tx=tx*(1-ks)+cv2.GaussianBlur(tx.astype(np.float32),(0,0),16)*ks; tx=corona(tx,el,az,med) if id[:-1]=='14' else tx; al=sn*ss(az,-124,-108)+sv*(1-ss(az,-124,-108))
    al=np.where((Yh<c.chin+32)&(np.abs(P3[...,0])<46)&(np.abs(az)<80),-9,al)
    if c.oreja and not largo: al=np.where((az<-80)&(P3[...,2]<c.oreja[0]+5)&(Yh>c.oreja[2]+(16 if n_ else 10)),np.maximum(al,6),al)
    if c.oreja and not largo: al=np.where((Yh<c.oreja[2]+2)&(P3[...,2]>c.oreja[0]-14)&(az<-30)&((P3[...,2]<c.oreja[1]) if id[:-1] in('3','10') else True),-9,al)
    al=np.where((Yh<c.chin+(16 if largo else 26))&(P3[...,2]>cz-55),-9,al)
    top=ss(np.degrees(eY),66,80); al=al*(1-top)+9*top
    if c.oreja: al=np.where((el>24)&(az<-62),np.maximum(al,7),al)
    Lt=labf(tx); cm=np.hypot(*(med[1:]-128)); 
    if cm>13: ch_=np.hypot(Lt[...,1]-128,Lt[...,2]-128); kg=ss(.62-ch_/cm,0,.18)*ss(Lt[...,0],55,85); kg=cv2.GaussianBlur(kg.astype(np.float32),(0,0),1.5)[...,None]; Lt[...,1:]=Lt[...,1:]*(1-kg)+med[1:]*kg; Lt[...,:1]=Lt[...,:1]*(1-kg)+np.maximum(Lt[...,:1],med[0]*.86)*kg; tx=np.where(kg>.02,rgbf(Lt),tx)
    # el otro lado: espejo; y por delante, el flequillo de la vista frontal, que no es simétrico
    m_=np.where(az<=0,az,-az); mu=((m_+180)/360*TW-.5).astype(np.float32); mv_=np.mgrid[0:TH,0:TW][0].astype(np.float32)
    tx=cv2.remap(tx.astype(np.float32),mu,mv_,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); al=cv2.remap(al.astype(np.float32),mu,mv_,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    fc=src(id)[:512,:512]; Fm=fc[...,3]>128; Frgb=fc[...,:3]; noF=Fm&~fz['F']; cf_=vista(Frgb,fz['F'],Fm,noF); lF=cerca(fz['F'].astype(np.uint8)[...,None],nd.binary_erosion(Fm,iterations=5))[...,0]>0; sF=np.clip(sdf(lF),-9,9)
    tf=R_(cf_,P3[...,0]*1.5+256); af=cv2.remap(sF.astype(np.float32),(P3[...,0]*1.5+256).astype(np.float32),((200-Yh)*1.5).astype(np.float32),cv2.INTER_LINEAR); af=np.where((Yh<c.chin+32)&(np.abs(P3[...,0])<46),-9,af)
    nz_=N[...,2]; wf=(1-ss(np.abs(az),FA,FA+15))*ss(nz_,.12,.3); wt=ss(el,60,74); wfa=(1-ss(np.abs(az),FA,FA+15)); tx=tx*(1-wf[...,None])+tf*wf[...,None]; al=al*(1-wfa*(1-wt))+af*wfa*(1-wt)
    wy=np.interp(-np.clip(Yh,c.chin*.6,20),-c.P[:,0],c.P[:,1]); al=np.where((Yh<-12)&(np.abs(P3[...,0])<wy*1.02)&(P3[...,2]>-6),-9,al) if id[:-1] not in('107','5','3','10') else al
    lh,nh_=nd.label(al>0); bh=np.bincount(lh.ravel(),minlength=nh_+1); bh[0]=0; al=np.where((al>0)&(lh!=bh.argmax())&(bh[lh]<9000)&(az>-150)&(az<150),-9,al)
    ob=c.oreja or CB[id].get('or') or [0,0,0,0]
    if 'me' in D:
        me=np.array(D['me']); vv,uu=np.mgrid[0:512,0:512]; Z_=(uu+.5-256)/1.5-35; Y_=200-(vv+.5)/1.5; ip=lambda k:np.interp(-Y_,-me[:,0],me[:,k]); u_=(Z_-ip(1))/np.maximum(ip(2)-ip(1),.5); X_=-(ip(3)+(ip(4)-ip(3))*np.clip(u_,0,1)**2); r_=(u_>-.25)&(u_<1.25)&(Y_<me[0,0]+6)&(Y_>me[-1,0]-6); r_&=~((A[512:,512:,3]>110)&(Z_<ob[1]+3)&(Z_>ob[0]-3)&(Y_>ob[2]-3)&(Y_<ob[3]+3)); Vm=np.stack([X_,Y_,Z_],-1); wm=np.clip(toma(cv2.GaussianBlur(dentro.astype(np.float32),(0,0),1.5),Vm,cv2.INTER_LINEAR)*1.6-.3,0,1)[...,None]; tono=np.median(col[dentro],0) if id[:2]!='11' else med; A[512:,512:,:3]=np.where(r_[...,None],toma(col,Vm)*wm+tono*(1-wm) if id[:-1]!='10' or id=='10a' else np.ones_like(A[512:,512:,:3])*rgbf((med*[.97,1,1])[None,None])[0,0],A[512:,512:,:3])
    if 'cola' in D: vv,uu=np.mgrid[0:512,0:512]; zc_=((uu+.5-256)/1.5-35<ob[0]-6)|((200-vv/1.5)>ob[3]+10); A[512:,512:,3]=np.where(zc_&(A[512:,512:,3]>96),255,A[512:,512:,3])
    if id[:-1]=='3':
        q=np.array(coleta(D['cola'])); m=np.zeros((512,512),np.uint8); cv2.fillPoly(m,[np.c_[(q[:,0]+35)*1.5+256,(200-q[:,1])*1.5].astype(np.int32)],1); me_=np.pad(m>0,2,mode='edge'); sd_=np.clip(sdf(me_)[2:-2,2:-2],-9,9); zc2=zc_&(nd.distance_transform_edt(m==0)<40); vis=(A[512:,512:,3]>200)&zc_&(m>0); A[512:,512:,:3]=np.where((zc2&~nd.binary_erosion(vis,iterations=2))[...,None],cerca(A[512:,512:,:3],nd.binary_erosion(vis,iterations=2)),A[512:,512:,:3]); A[512:,512:,3]=np.where(zc2,np.clip(128+13*cv2.GaussianBlur(sd_.astype(np.float32),(0,0),1.),0,255),A[512:,512:,3])
        bo=(nd.distance_transform_edt(m)<3.2)&(m>0)&zc_; A[512:,512:,:3]=np.where(bo[...,None],A[512:,512:,:3]*.42,A[512:,512:,:3])
    if id[:-1]=='10':   # moño sin manchas duras
        qm=cola_en(c,D,MS,TS_); qm=nd.binary_dilation(qm,iterations=6); R4=A[512:,512:,:3]; lb=labf(R4); u4=np.median(lb[qm],0); lb[...,0]=np.where(qm,np.clip(lb[...,0],u4[0]*.93,u4[0]*1.12),lb[...,0]); A[512:,512:,:3]=np.where(qm[...,None],cv2.GaussianBlur(rgbf(lb),(0,0),1.2),R4)
    if id[:-1] not in('14','10','4','8'):   # restos de piel o de ceja entre mechones
        Lt=labf(tx); lp=labf(piel[None,None])[0,0]; ch_=np.hypot(Lt[...,1]-128,Lt[...,2]-128); w_=((np.linalg.norm(Lt-lp,axis=-1)<62)&(ch_>17)&(Lt[...,0]>(med[0]*1.45 if med[0]<100 else 172))&(el<45)); w_=cv2.GaussianBlur(nd.binary_dilation(w_,iterations=4).astype(np.float32),(0,0),1.5)[...,None]; tx=tx*(1-w_)+rgbf((med*[.92,1,1])[None,None])*w_
    if id[:-1]=='14': Lt=labf(tx); w_=cv2.GaussianBlur(nd.binary_dilation((Lt[...,0]>med[0]*1.36)|((Lt[...,2]<136)&(Lt[...,0]>med[0]*.8)),iterations=3).astype(np.float32),(0,0),1.2)[...,None]*(el<60)[...,None]*(np.abs(az)>70)[...,None]; tx=tx*(1-w_)+rgbf((med*[1.04,1,1])[None,None])*w_
    # sin pelo donde estaría el cuello o la boca
    al=cv2.GaussianBlur(np.clip(al,-9,9).astype(np.float32),(0,0),1.2); A[:512,:,:3]=np.clip(tx,0,255); A[:512,:,3]=np.clip(128+al*13,0,255)
    Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(OUT+'q'+id+'.webp',quality=92,method=4,exact=True)
    c.H=np.clip(np.round(H2),4,250).astype(np.uint8); c.H[:,-1]=c.H[:,0]; c.cz=cz; c.A=A; c.piel=piel; c.med=med; c.ph=np.median(tx[al>4],0); return c
def puntas(c,id):
    if id[:-1]=='10': return mono(c,id)
    if id[:-1] in('3','8'): Image.fromarray(np.zeros((8,8,4),np.uint8)).save(OUT+'p'+id+'.webp'); return []
    D=CB[id]; fz=np.load(C+'fs_'+id+'.npz'); T=np.zeros((1024,1024,4),np.float32); L=[]; yy,xx=np.mgrid[0:512,0:512]; Q0=c.D['rgb'].astype(np.float32); pel=nd.binary_opening(c.pelo,iterations=1); m=c.D['m']
    def tono(rgb,h,ref):   # mismos tonos que el pelo de la malla, conservando la línea de tinta
        Lb=labf(rgb); q=Lb[nd.binary_erosion(h,iterations=8)]; a_=np.percentile(q[:,0],[5,25,50,75,95]); b_=np.percentile(ref[:,0],[5,25,50,75,95]); n0=np.median(q,0); osc=ss(Lb[...,0],a_[0]*.5,a_[0]*.95)[...,None]; o=Lb.copy(); o[...,0]=np.interp(Lb[...,0],np.r_[0,a_[0]*.45,a_+np.arange(5)*.01,255],np.r_[0,min(a_[0],b_[0])*.45,b_,255]); o[...,1:]=128+(Lb[...,1:]-128)*osc+(np.median(ref,0)[1:]-n0[1:])*osc; return rgbf(o)
    ref=labf(c.A[:512,:,:3])[c.A[:512,:,3]>200]
    def suelto(h):   # solo lo que está unido al pelo
        l,n=nd.label(h); b=np.bincount(l.ravel(),minlength=n+1); b[0]=0; return l==b.argmax()
    els_=np.radians(np.linspace(90,-90,NE+1)); azs_=np.arange(NA+1)/NA*2*np.pi-np.pi; hc=c.H.astype(float); E_,A_=np.meshgrid(els_,azs_,indexing='ij'); VH=np.stack([hc*np.cos(E_)*np.sin(A_),CY+hc*np.sin(E_),c.cz+hc*np.cos(E_)*np.cos(A_)],-1).reshape(-1,3); IH=[]; al_=cv2.resize(c.A[:512,:,3].astype(np.float32),(NA,NE),interpolation=cv2.INTER_AREA)
    for i in range(NE):
        for j in range(NA):
            if al_[i,j]>128: a=i*(NA+1)+j; IH+=[[a,a+NA+1,a+1],[a+1,a+NA+1,a+NA+2]]
    VS_,IS_=c.malla(); VV=np.r_[VH,VS_]; II=np.r_[np.array(IH),IS_+len(VH)]
    def solopuntas(h,M,t,entero=False):   # se queda lo que de verdad asoma del volumen, con su raíz metida dentro
        if entero: return h
        q=VV@M.T+t; Z,Tr,B=ras(np.c_[q[:,0]*1.5+256,(200-q[:,1])*1.5,q[:,2]],II,512,512); sil=nd.binary_closing(np.pad(Tr>=0,10),iterations=4)[10:-10,10:-10]; d=nd.distance_transform_edt(~sil)/1.5; di=nd.distance_transform_edt(sil)/1.5
        l,n=nd.label(h&(d>3.2)); k=np.zeros_like(h); b=nd.maximum(d,l,np.arange(n+1)) if n else []
        for i in range(1,n+1):
            if b[i]>6.5 and (l==i).sum()>30: k|=l==i
        return nd.binary_dilation(k,structure=disco(1),iterations=11,mask=h&(di<9))|k
    def gordo(h):   # fuera las rayas de tinta sueltas; las puntas se recuperan desde su raíz
        o=nd.binary_opening(np.pad(h,8,mode='edge'),structure=disco(5))[8:-8,8:-8]; return nd.binary_dilation(o,structure=disco(1),iterations=12,mask=nd.binary_opening(h,structure=disco(1)))
    def mete(cel,rgb,h,M,t,O,dos,entero=False):
        h=h if entero else suelto(gordo(h))
        h=solopuntas(h,M,t,entero)
        if h.sum()<60: return
        if not entero:   # si el dibujo original llega al borde de la hoja, el corte recto no se copia
            co=np.zeros_like(h); co[:4]=h[:4]; co[:,:4]|=h[:,:4]; co[:,-4:]|=h[:,-4:]
            if co.any():
                q=VV@M.T+t; Z,Tr,B=ras(np.c_[q[:,0]*1.5+256,(200-q[:,1])*1.5,q[:,2]],II,512,512); d=nd.distance_transform_edt(~nd.binary_closing(np.pad(Tr>=0,10),iterations=4)[10:-10,10:-10])/1.5; h=h&~((nd.distance_transform_edt(~co)<34)&(d>2.5)); h=nd.binary_opening(h,structure=disco(2))
                if h.sum()<60: return
        if not entero:
            q=VV@M.T+t; Z,Tr,B=ras(np.c_[q[:,0]*1.5+256,(200-q[:,1])*1.5,q[:,2]],II,512,512); d=nd.distance_transform_edt(~nd.binary_closing(np.pad(Tr>=0,10),iterations=4)[10:-10,10:-10])/1.5; lb=labf(rgb); mr=np.median(ref,0); k=((1-ss(d,1.5,7))*ss(mr[0]*.8-lb[...,0],0,8))[...,None]; rgb=rgbf(lb*(1-k)+mr*[.86,1,1]*k)
        lb=labf(rgb); mr=np.median(ref,0); cm=np.hypot(*(mr[1:]-128)); gr=(np.hypot(lb[...,1]-128,lb[...,2]-128)<cm*.55)&(lb[...,0]>70)&(cm>13); gr=nd.binary_dilation(gr,iterations=2)&(lb[...,0]>60); lb[gr]=mr*[.86,1,1]; rgb=np.where(gr[...,None],rgbf(lb),rgb)
        u0,v0=(cel%2)*512,(cel//2)*512; h=h.copy(); h[:3]=h[-3:]=False; h[:,:3]=h[:,-3:]=False; T[v0:v0+512,u0:u0+512,:3]=cerca(rgb,nd.binary_erosion(h,iterations=1)); T[v0:v0+512,u0:u0+512,3]=np.clip(128+cv2.GaussianBlur(np.clip(sdf(h),-9,9).astype(np.float32),(0,0),.7)*13,0,255)
        ys,xs=np.where(h); x0,x1,y0,y1=xs.min()-3,xs.max()+4,ys.min()-3,ys.max()+4; s2=np.linalg.norm(M[0])**2; z=(np.array(O,float)@M.T+t)[2]; P=lambda px,py:(np.array([(px-256)/1.5,200-py/1.5,z])-t)@M/s2; p=P(x0,y0); U=P(x1,y0)-p; W=P(x0,y1)-p
        L.append([round(float(v),2) for v in (*p,*U,*W,(u0+x0)/1024*1000,(v0+y0)/1024*1000,(x1-x0)/1024*1000,(y1-y0)/1024*1000)]+[dos])
    O=[0,CY,c.cz]; Qr=tono(Q0,c.pelo,ref); hQ=suelto(pel); nuca=c.pro([[0,-40,c.cz-40]])[0,1]
    cQ=None
    if 'cola' in D: cQ=nd.binary_dilation(cola_en(c,D,c.M,c.t),iterations=16); 
    # en la cara lejana, los mechones que caen junto a la mejilla se quedan; por debajo del cuello, no
    baj=yy<(200-c.pro([[0,c.chin-(26 if id[:-1] in('107','5') else 6),0]])[0,1])*1.5
    ce=c.pro([[0,40,c.P[len(c.P)//3,2]]])[0]; yc=36. if id[:-1] not in('107','5') else 20.; my_=200-yy/1.5; vy=c.pro([[0,yc,40]])[0,1]; hh=hQ&baj; dh=nd.distance_transform_edt(hh)/1.5; hh&=~((xx>(ce[0]-26)*1.5+256)&(my_<vy)&((dh<(vy-my_)*.42)|(my_<vy-40))); hh=hh if cQ is None else hh&~cQ; 'cola' in D or mete(0,Qr,suelto(hh),c.M,c.t,O,2)
    F=src(id)[:512,:512]; hF=nd.binary_opening(fz['F'],iterations=1); 
    dh=nd.distance_transform_edt(hF)/1.5; hF&=~((np.abs(xx-256)/1.5<c.P[:,1].max()+3)&(my_<92)&(dh<(92-my_)*1.))
    if 'cola' in D: q=cola_en(c,D,MF,np.zeros(3)); hF&=~((np.abs(xx-256)/1.5>c.P[:,1].max()+16)|(yy<(200-(CY+c.H[0,0]+4))*1.5))
    'cola' in D or mete(1,tono(F[...,:3].astype(np.float32),fz['F'],ref),suelto(hF),MF,np.zeros(3),O,1)
    hS=nd.binary_opening(fz['S'],iterations=1)
    if id in('5a','107j','107a','5j'): hS&=~((my_<c.chin+34)&(xx>(c.cz-85+35)*1.5+256))
    dh=nd.distance_transform_edt(hS)/1.5; hS&=~((xx>(c.cz+10+35)*1.5+256)&(my_<96)&(dh<(96-my_)*.5)); 'cola' in D or mete(2,tono(fz['Srgb'].astype(np.float32),fz['S'],ref),suelto(hS),MS,TS_,O,1)
    if cQ is not None and id[:-1]=='10':
        yz=np.array(D['cola']); O2=[0,float(np.mean([p[1] for p in D['cola'] if p[1]>60] or [90])),float(np.mean([p[0] for p in D['cola'] if p[1]>60] or [c.cz-70]))]; t_=hQ&cQ
        if t_.sum()>800: mete(3,Qr,suelto(t_),c.M,c.t,O2,2,True)
    Image.fromarray(np.clip(T,0,255).astype(np.uint8)).save(OUT+'p'+id+'.webp',quality=88,method=4,exact=True); return L
MONO={'10n':((100,140,48),(128,135,50),(261,118,52),(257,150,56),114),'10m':((118,95,54),(148,85,72),(226,62,62),(259,88,84),None),'10j':((118,110,54),(151,103,72),(226,72,64),(259,98,82),None),'10a':((108,165,54),(135,150,62),(251,130,60),(264,162,74),None)}
def mono(c,id):   # el moño: una bola con el dibujo de cada vista y, en su plano, los rizos sueltos tal como están dibujados
    fz=np.load(C+'fs_'+id+'.npz'); T=np.zeros((1024,1024,4),np.float32); yy,xx=np.mgrid[0:512,0:512]; q,s_,f,b,zz=MONO[id]; ref=labf(c.A[:512,:,:3])[c.A[:512,:,3]>200]; mr=np.median(ref,0); mt,tt=c.M,c.t
    y=200-s_[1]/1.5; z=(s_[0]-256)/1.5-35 if zz is None else -zz; yq=130. if id=='10n' else y+(c.pro([[0,y,z]])[0,1]*0+(200-q[1]/1.5)-c.pro([[0,y,z]])[0,1])*.5; O=np.array([0,yq,z]); R0=(q[2]/1.5/c.q[3]+s_[2]/1.5)/2
    MB=np.array([[-1,0,0],[0,1,0],[0,0,-1]],float); els=np.radians(np.linspace(90,-90,NE+1)); azs=np.arange(NA+1)/NA*2*np.pi-np.pi; hc=c.H.astype(float); E_,A_=np.meshgrid(els,azs,indexing='ij'); VH=np.stack([hc*np.cos(E_)*np.sin(A_),CY+hc*np.sin(E_),c.cz+hc*np.cos(E_)*np.cos(A_)],-1).reshape(-1,3); I0=np.arange(NE*8//9)[:,None]*(NA+1)+np.arange(NA); I0=I0.ravel(); IH=np.r_[np.c_[I0,I0+NA+1,I0+1],np.c_[I0+1,I0+NA+1,I0+NA+2]]; VS,IS=c.malla(); VV=np.r_[VH,VS]; II=np.r_[IH,IS+len(VH)]
    fc=src(id)[:512,:512]; vs=[(c.D['rgb'],c.pelo,c.D['m'],mt,tt,q,3),(fz['Srgb'],fz['S'],fz['Sm'],MS,TS_,s_,2),(fc[...,:3],fz['F'],fc[...,3]>128,MF,np.zeros(3),f,1),(fz['Brgb'],fz['B'],fz['Bm'],MB,np.zeros(3),b,None)]; L=[]; tx=[]
    for rgb,h,m,M,t,(cx,cy,r),cel in vs:
        rgb=rgb.astype(np.float32); Lb=labf(rgb); h=nd.binary_closing(m,iterations=1)&(nd.binary_dilation(h,iterations=7)|((xx-cx)**2+(yy-cy)**2<(r*1.7)**2)); hue=(Lb[...,2]-128); hueco=(hue<9)&(Lb[...,0]>62); piel_=(Lb[...,0]>205)&(hue<34)&(yy>cy+r*1.1); h&=~nd.binary_dilation(hueco,iterations=2)
        q0=Lb[nd.binary_erosion(h,iterations=6)&(yy<cy+r)]; n0=np.median(q0,0); N=Lb.copy(); osc=ss(Lb[...,0],40,100)[...,None]; N[...,0]=np.clip(Lb[...,0]*np.where(Lb[...,0]<n0[0]*.6,1,mr[0]/n0[0]),0,255); N[...,1:]+=(mr[1:]-n0[1:])*osc; col=rgbf(N)
        dis=((xx-cx)**2+(yy-cy)**2)<(r*1.02)**2; tx.append((cerca(col,h&~nd.binary_dilation(hueco,iterations=3)),cx,cy,r))
        if cel is None: continue
        v=VV@M.T+t; Z,Tr,B=ras(np.c_[v[:,0]*1.5+256,(200-v[:,1])*1.5,v[:,2]],II,512,512); sil=nd.binary_closing(np.pad(Tr>=0,10),iterations=4)[10:-10,10:-10]; di=nd.distance_transform_edt(sil)/1.5
        g=h&((di<5)|dis)&(yy<cy+r*3.6); o3=(O@M.T+t); px,py=o3[0]*1.5+256,(200-o3[1])*1.5
        if cel==1: g&=(yy<cy+r*1.15)
        else: g&=(xx<cx+r*1.6)
        g[:5]=False; g[:,:5]=False; g[:,-5:]=False; l,n=nd.label(nd.binary_opening(g,iterations=1)); w=np.bincount(l[dis&(l>0)],minlength=n+1); w[0]=0; g=l==w.argmax()
        u0,v0=(cel%2)*512,(cel//2)*512; T[v0:v0+512,u0:u0+512,:3]=cerca(col,g); T[v0:v0+512,u0:u0+512,3]=np.clip(128+cv2.GaussianBlur(np.clip(sdf(g),-9,9).astype(np.float32),(0,0),.7)*13,0,255)
        k=(R0*np.linalg.norm(M[0]))/(r/1.5); ys,xs=np.where(g); x0,x1,y0,y1=xs.min()-3,xs.max()+4,ys.min()-3,ys.max()+4; s2=np.linalg.norm(M[0])**2; P=lambda a,b_:O+np.array([(a-cx)/1.5*k,-(b_-cy)/1.5*k,0])@M/s2; p=P(x0,y0); U=P(x1,y0)-p; W=P(x0,y1)-p
        L.append([round(float(v),2) for v in (*p,*U,*W,(u0+x0)/1024*1000,(v0+y0)/1024*1000,(x1-x0)/1024*1000,(y1-y0)/1024*1000)]+[1 if cel==1 else 2])
    # bola: por rumbo, la vista que toca (0 frente, retrato, perfil, espalda), con un fundido corto
    ey=np.pi/2-(yy+.5)/512*np.pi; ax=(xx+.5)/512*np.pi; psi=np.degrees(c.q[0]); D3=np.stack([-np.cos(ey)*np.sin(ax),np.sin(ey),np.cos(ey)*np.cos(ax)],-1); a=np.degrees(ax); S=[]
    for (img,cx,cy,r),M in zip(tx,[mt/np.linalg.norm(mt[0]),MS,MF,MB]): d=D3@M.T; S.append(cv2.remap(img.astype(np.float32),(cx+d[...,0]*r*.97).astype(np.float32),(cy-d[...,1]*r*.97).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
    m=lambda e:ss(a,e-7,e+7)[...,None]; o=S[2]*(1-m(psi*.5)); o=o+S[0]*m(psi*.5)*(1-m((psi+90)/2)); o=o+S[1]*m((psi+90)/2)*(1-m(135)); o=o+S[3]*m(135); kt=ss(np.degrees(ey),42,62)[...,None]; o=o*(1-kt)+rgbf((mr*[1.02,1,1])[None,None])*kt; T[:512,:512,:3]=o; T[:512,:512,3]=255
    c.mono=[round(float(v),1) for v in (O[1],O[2],R0*.985)]; Image.fromarray(np.clip(T,0,255).astype(np.uint8)).save(OUT+'p'+id+'.webp',quality=90,method=4,exact=True); return L
CEJ={'7':('#201e22',5.4),'14':('#6b5130',5.4),'4':('#9a4832',4.8),'9':('#3b2627',5.2),'11':('#4a2e1a',5.4),'107':('#2a262a',3.9),'3':('#2f2424',3.9),'8':('#9b4526',4.2),'10':('#8b6636',3.4),'5':('#2c2627',3.9),'1':('#211d1f',5.6)}
def afina(L):   # los mechones que caen acaban en punta
    n=len(L); o=[]
    for i,(y,a,z,xb,xf) in enumerate(L):
        t=i/(n-1); k=1-.96*max(0,(t-.5)/.5)**1.4; h=10*max(0,1-t/.2); xb-=h; xf-=h; m=a*.45+z*.55; o.append([round(float(v),1) for v in (y,m+(a-m)*k,m+(z-m)*k,xb,xf)])
    return o
def datos(id):
    c=hornea(id); b=id[:-1]; D=dict(CB[id]); D['p']=[[round(float(v),1) for v in r]+[round(float(e),2)] for r,e in zip(c.P,c.e)]; D['h']=base64.b64encode(c.H.tobytes()).decode(); D['nv']=1; D['k']={'n':[1.03,.88,7],'m':[1.03,.92],'j':[1.04,.94],'a':[1.0,1.05] if b in('7','14','4','9','11') else [.99,1.03]}[id[-1]]; D.pop('mc',None)
    if c.oreja: D['or']=[round(float(v),1) for v in c.oreja]; D['oe']=round(float(c.oe),1)
    D['ph']='#%02x%02x%02x'%tuple(int(v) for v in rgbf(c.med[None,None])[0,0])
    n_sen=id!='10a'
    if id in('10m','10j'): D.pop('me',None)
    if b in('7','14','4','9','11','8'): D.pop('me',None)
    elif 'me' in D and c.oreja: D['me']=[[y,min(max(a,c.oreja[1]-2.5),z-1.5) if c.oreja[2]-4<y<c.oreja[3]+4 else a,z,min(xb,float(np.interp(-max(y,c.chin*.6),-c.P[:,0],c.P[:,1]))+7),min(xf,float(np.interp(-max(y,c.chin*.6),-c.P[:,0],c.P[:,1]))+5)] for y,a,z,xb,xf in D['me']]; D['me']=afina([[y,a,z,xb+(5 if b=='10' and n_sen else 0),xf+(5 if b=='10' and n_sen else 0)] for y,a,z,xb,xf in D['me'] if b!='10' or y>c.chin+8])
    n=id[-1]=='n'; co,g=CEJ[b]; D['cj']=[round(float(v),1) for v in (abs(c.ojo[0]),c.ojo[1],c.lid,c.baj,c.my,g*(1.12 if n else (1.34 if b in('7','14','4','9','11') else 1.2) if id[-1]=='a' else 1))]+[co,'#%02x%02x%02x'%tuple(int(v) for v in c.piel)]; D['pl']=puntas(c,id)
    if id[-1]=='a': D['cj'].append(1)
    if b=='3':   # coleta sin dientes: contorno liso
        D['cola']=coleta(D['cola'])
    if b=='10': D['mo']=c.mono; D.pop('cola',None)
    return D
if __name__=='__main__' and len(sys.argv)<2:
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(2) as p: r=p.map(datos,IDS,1)
    json.dump(dict(zip(IDS,r)),open(C+'nuevo5.json','w'),separators=(',',':')); print('ok',len(r))
