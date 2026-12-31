# plantillas devueltas por ChatGPT -> d<id> (cabeza en 5 vistas), y<id> (12 gestos en 3 vistas) y datos `dib`
# uso: dib2.py <id> <giro.png> <frente.png> <trescuartos.png> <perfil.png>
import sys,json,cv2,os,numpy as np
from PIL import Image
from scipy import ndimage as N
import plantillas as pl
id=sys.argv[1]; G=np.array([0,177,64],np.float32); L=lambda f,wh:np.array(Image.open(f).convert('RGB').resize(wh,Image.LANCZOS)).astype(np.float32)
gir=L(sys.argv[2],(2172,724)); HJ={v:L(f,(1536,1024)) for v,f in zip('FQS',sys.argv[3:6])}; S1=1.6; XN=['serio','ojos','medio','sonrisa','feliz','grito','foco','fuerza','susto','rabia','pena','guino']
gr=lambda a,z=1.2:cv2.GaussianBlur(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY),(0,0),z).astype(np.float32)
def lim(f): k=f[...,1]-np.maximum(f[...,0],f[...,2]); al=np.clip(1-(k-8)/95,0,1); i=N.distance_transform_edt(al<=.97,return_distances=False,return_indices=True); return f[i[0],i[1]],al.astype(np.float32)
def casa(t,im,x,y,modo=cv2.MOTION_TRANSLATION,z=1.5):   # t: recorte de referencia; im: hoja; x,y: dónde debería estar
    q=np.array([[1,0,x],[0,1,y]],np.float32); cc,q=cv2.findTransformECC(gr(t,z),gr(im,z),q,modo,(3,300,1e-7)); return cc,q
def sdf(a): b=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)>.5; d=N.distance_transform_edt(b)-N.distance_transform_edt(~b); return np.clip(128+cv2.resize(d.astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)/4*12,0,255)
def isla(a): l,n=N.label(a>.02); z=N.sum(a>.02,l,range(1,n+1)); return np.where(l==1+int(np.argmax(z)),a,0).astype(np.float32)
def sangra(c,a): i=N.distance_transform_edt(a<.98,return_distances=False,return_indices=True); return c[i[0],i[1]]
def mm(cx,cy,n): y,x=np.mgrid[0:n,0:n].astype(np.float32); return cx+(x-n/2)/S1,cy-(y-n/2)/S1
H=np.zeros((1024,1536,4),np.float32); D={'c':{},'e':{}}; CO=['F','Q','S','D','B']; V={}
# --- vistas con gestos: la cabeza entera sale de la casilla neutra de su hoja
for v in 'FQS':
    b=pl.caja(id,v,0,None); s=min((1536/4-26)/(b[1]-b[0]),(1024/3-22)/(b[3]-b[2])); X,Y=pl.malla(*b,s); t=pl.vista(id,v,X,Y,s,0,None); h,w=t.shape[:2]; pos=[(int((j%4+.5)*384-w/2),int((j//4+.5)*1024/3-h/2)) for j in range(12)]
    cc,q=casa(t,HJ[v],*pos[0]); print(v,'plantilla',round(cc,3),np.round(q[:,2]-pos[0],1),'escala',round(float(s),3)); V[v]=dict(b=b,s=s,q=q,pos=pos,hw=(h,w))
# --- giro: D y B salen de la hoja de giro
B={v:pl.caja(id,v,1) for v in 'FQSB'}; B['D']=B['S']; O='FQSDB'; an=[B[v][1]-B[v][0] for v in O]; y0=min(b[2] for b in B.values()); y1=max(b[3] for b in B.values()); sg=min((2172-44*6)/sum(an),(724-60)/(y1-y0)); gp=(2172-sg*sum(an))/6; x=gp; ty=int((724-(y1-y0)*sg)/2); PX={}
for v,a in zip(O,an): PX[v]=int(x); x+=a*sg+gp
X,Y=pl.malla(B['B'][0],B['B'][1],y0,y1,sg); t=pl.vista(id,'B',X,Y,sg); cc,qB=casa(t,gir,PX['B'],ty); print('B plantilla',round(cc,3),np.round(qB[:,2]-[PX['B'],ty],1))
gc,ga=lim(gir); l,n=N.label(ga>.02); z=N.sum(ga>.02,l,range(1,n+1)); fo=N.find_objects(l); g5=sorted([fo[i]+(int(i)+1,) for i in np.argsort(z)[-5:]],key=lambda o:o[1].start); print('cabezas',[(o[1].start,o[1].stop,o[0].start,o[0].stop) for o in g5])
def medio(v,yy=60):
    X,Y=pl.malla(-250,250,yy,yy+3,1); a=np.where(np.abs(pl.vista(id,v,X,Y,1,0)-G).max(2)[0]>30)[0]; return -250+(a[0]+a[-1])/2
eyD=ty+(y1)*sg+(qB[1,2]-ty); row=int(eyD-60*sg); r=np.where(l[row]==g5[3][2])[0]; exD=(r[0]+r[-1])/2-.5*medio('S')*sg; print('eje D',round(exD,1),'S medio',medio('S'))
OR={v:(V[v]['q'][0,2]-V[v]['b'][0]*V[v]['s'],V[v]['q'][1,2]+V[v]['b'][3]*V[v]['s'],V[v]['s']) for v in 'FQS'}; OR['B']=(qB[0,2]-B['B'][0]*sg,qB[1,2]+y1*sg,sg); OR['D']=(exD,eyD,sg)
def saca(v,C,A,cx,cy,n):
    X,Y=mm(cx,cy,n); ex,ey,s=OR[v]; u=(ex+X*s).astype(np.float32); w=(ey-Y*s).astype(np.float32); return cv2.remap(C,u,w,cv2.INTER_LANCZOS4),cv2.remap(A,u,w,cv2.INTER_LINEAR,borderValue=0),u,w
nit=lambda c:np.clip(c+.4*(c-cv2.GaussianBlur(c,(0,0),1.4)),0,255)
CA={}
for i,v in enumerate(CO):
    if v in 'FQS':
        c0,a0=lim(HJ[v]); x_,y_=V[v]['q'][:,2]; h,w=V[v]['hw']; m=np.zeros_like(a0); m[max(0,int(y_-9)):int(y_+h+9),max(0,int(x_-14)):int(x_+w+14)]=1; a0=isla(a0*m)
    else: c0=gc; a0=np.where(l==g5[3 if v=='D' else 4][2],ga,0).astype(np.float32)
    CA[v]=(c0,a0); ys,xs=np.where(a0>.5); ex,ey,s=OR[v]; cx=((xs.min()+xs.max())/2-ex)/s; cy=(ey-(ys.min()+ys.max())/2)/s; c,a,_,_=saca(v,c0,a0,cx,cy,512); o=((i%3)*512,(i//3)*512); H[o[1]:o[1]+512,o[0]:o[0]+512]=np.dstack([nit(sangra(c,a)),sdf(a)]); D['c'][v]=[round(float(cx),2),round(float(cy),2)]; print(v,'mm x',round((xs.min()-ex)/s),round((xs.max()-ex)/s),'y',round((ey-ys.min())/s),round((ey-ys.max())/s))
# --- gestos: se sustituye lo que de verdad cambia entre las 12 caras (ojos, cejas, boca), nunca el contorno
P=224; Yt=np.zeros((896,2016,4),np.float32); n=0; EL=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
for v in 'FQS':
    c0,a0=CA[v]; ex,ey,s=OR[v]; r_,g_,b_=c0[...,0],c0[...,1],c0[...,2]; cen=c0[int(ey+45*s):int(ey+60*s),int(ex+(10 if v!='S' else 40)*s):int(ex+(25 if v!='S' else 55)*s)].reshape(-1,3); pi=np.median(cen,0); sk=((np.abs(c0-pi).max(2)<38)&(a0>.9)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); ll,nn=N.label(sk); z=N.sum(sk,ll,range(1,nn+1)); sk=(ll==1+int(np.argmax(z))).astype(np.uint8)
    R=int(26*s); pad=R+4; f=cv2.morphologyEx(np.pad(sk,pad),cv2.MORPH_CLOSE,EL(R))[pad:-pad,pad:-pad]; f=N.binary_fill_holes(f)&(a0>.9); f=N.binary_dilation(f,iterations=int(5*s))&(N.distance_transform_edt(a0>.5)>3.4*s+.6)
    ys,xs=np.where(f); hi=(xs.max()-ex)/s; lo=(xs.min()-ex)/s; cx=float((hi+lo)/2 if v=='F' else hi-62); cy=float((ey-ys.max())/s+66); D['e'][v]=[round(cx,2),round(cy,2)]; print(v,'piel',pi.round(),'cara mm',round(lo),round(hi),round((ey-ys.min())/s),round((ey-ys.max())/s))
    x_,y_=V[v]['q'][:,2]; h,wd=V[v]['hw']; hp=int(h*.42); xi,yi=max(0,int(round(x_))),max(0,int(round(y_))); ref=HJ[v][yi:yi+hp,xi:xi+wd]; cs=[]; DE=[]
    for j in range(12):
        dx,dy=V[v]['pos'][j][0]-V[v]['pos'][0][0],V[v]['pos'][j][1]-V[v]['pos'][0][1]
        if j: cc,q=casa(ref,HJ[v],xi+dx,yi+dy,z=1.); dx,dy=float(q[0,2]-xi),float(q[1,2]-yi); cs.append(round(cc,3))
        DE.append((dx,dy))
    u0,w0=np.meshgrid(np.arange(a0.shape[1],dtype=np.float32),np.arange(a0.shape[0],dtype=np.float32)); mv=np.zeros(a0.shape,np.float32); bz=cv2.GaussianBlur(HJ[v],(0,0),1.)
    for dx,dy in DE[1:]: mv=np.maximum(mv,np.abs(cv2.remap(bz,u0+dx,w0+dy,cv2.INTER_LINEAR)-bz).max(2))
    ba=N.distance_transform_edt(a0>.5).astype(np.float32); LIN=3.3; mv=(mv>24)&(ba>LIN)&(w0>ey-58*s)&(w0<ey+96*s)&(u0>ex+(lo+(12 if v=='F' else 26))*s)
    ll,nn=N.label(mv); z=N.sum(mv,ll,range(1,nn+1)); mv=np.isin(ll,[i+1 for i,k in enumerate(z) if k>14]); mv=N.binary_fill_holes(cv2.morphologyEx(mv.astype(np.uint8),cv2.MORPH_CLOSE,EL(5))>0); mv=N.binary_dilation(mv,iterations=3)
    df=(N.distance_transform_edt(mv)).astype(np.float32); _,mk,u,w=saca(v,c0,df,cx,cy,P); y,x=np.mgrid[0:P,0:P].astype(np.float32); al=np.clip(mk/2.6,0,1)*np.minimum(np.clip((P/2-abs(x-P/2)-1)/9,0,1),np.clip((P/2-abs(y-P/2)-1)/9,0,1)); al=al*np.clip((cv2.remap(ba,u,w,cv2.INTER_LINEAR)-LIN)/1.2,0,1)
    base=cv2.remap(HJ[v],u,w,cv2.INTER_LANCZOS4); ca=lim(HJ[v])[1]; cd=N.distance_transform_edt(ca>.5).astype(np.float32)
    for j,(dx,dy) in enumerate(DE):
        uu,ww=(u+dx).astype(np.float32),(w+dy).astype(np.float32); c=cv2.remap(HJ[v],uu,ww,cv2.INTER_LANCZOS4); ae=al*np.clip((cv2.remap(cd,uu,ww,cv2.INTER_LINEAR)-LIN-.4)/1.2,0,1); sp=(np.abs(base-pi).max(2)<25)&(np.abs(c-pi).max(2)<25)&(ae>.5); c=nit(c)+(np.median(base[sp]-c[sp],0) if sp.sum()>50 else 0); Yt[(n//9)*P:(n//9)*P+P,(n%9)*P:(n%9)*P+P]=np.dstack([np.clip(c,0,255),ae*255]); n+=1
    print(v,'casillas',min(cs),max(cs))
os.makedirs('dib',exist_ok=True)
def guarda(a,f): Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8)).save(f,quality=92,method=6,alpha_quality=100,exact=True)
guarda(H,f'dib/d{id}.webp'); guarda(Yt,f'dib/y{id}.webp'); json.dump(D,open(f'dib/{id}.json','w')); print(D)
ve=lambda a:a[...,:3]*(q:=np.clip((a[...,3:]-128)/6+.5,0,1))+np.array([255,0,255.])*(1-q); Image.fromarray(ve(H).astype(np.uint8)).save('dib/ver1.png'); fl=[]
for i,v in enumerate('FQS'):
    fi=[]
    for j in range(12):
        c=ve(H[:512,i*512:i*512+512]).copy(); k=i*12+j; p=Yt[(k//9)*P:(k//9)*P+P,(k%9)*P:(k%9)*P+P]; X0=int(round((D['e'][v][0]-D['c'][v][0])*S1+256-112)); Y0=int(round((D['c'][v][1]-D['e'][v][1])*S1+256-112)); t=np.zeros((700,700,4),np.float32); t[Y0:Y0+P,X0:X0+P]=p; t=t[:512,:512]; a=t[...,3:]/255; fi.append(c*(1-a)+t[...,:3]*a)
    fl+=[np.hstack(fi[:6]),np.hstack(fi[6:])]
im=Image.fromarray(np.vstack(fl).astype(np.uint8)); im.save('dib/ver2g.png'); im.resize((1900,1900)).save('dib/ver2.png')
