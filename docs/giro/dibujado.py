# láminas nuevas (giro de 5 vistas + 12 gestos en 3 vistas) -> atlas de cabeza (d), melena (e) y gestos (y)
import cv2,json,sys,numpy as np
from PIL import Image
from scipy import ndimage as N
ID='12615j'; U='/mnt/user-data/uploads/'; R='/home/claude/hero-stick/'; L=lambda f:np.array(Image.open(U+f+'-image.png').convert('RGB'))
G=L('848447f2'); BB=dict(F=(31,126,432,627),Q=(468,130,835,623),S=(895,132,1277,624),D=(1331,129,1694,625),B=(1769,128,2140,630)); GS=dict(F='9d49702b',Q='00d0749f',S='3a017157')
XN=['serio','ojos','medio','sonrisa','feliz','grito','foco','fuerza','susto','rabia','pena','guino']
def lim(a):   # recorte del verde: alfa y color sin verde
    f=a.astype(np.float32); k=f[...,1]-np.maximum(f[...,0],f[...,2]); al=np.clip(1-(k-8)/95,0,1); ok=al>.97; i=N.distance_transform_edt(~ok,return_distances=False,return_indices=True); return f[i[0],i[1]],al
C,A=lim(G); k0=1.527
def piel(c,al):
    s=((c[...,0]>222)&(c[...,1]>160)&(c[...,2]>105)&(c[...,0]-c[...,2]>60)|(c[...,0]>190)&(c[...,1]>88)&(c[...,0]-c[...,1]>68))&(al>.9); s=N.binary_opening(s,iterations=1); l,n=N.label(s); z=N.sum(s,l,range(1,n+1)); m=np.isin(l,[i+1 for i,v in enumerate(z) if v>350]); return m
# ejes: el dibujo nuevo se coloca donde estaba el viejo de la misma vista
J=json.load(open(R+'cab/fiel.json'))[ID]; h=np.array(Image.open(R+f'cab/h{ID}.webp').convert('RGBA')).astype(np.float32); ha=np.clip((h[...,3]-128)/6+.5,0,1); hc=(h[...,:3]*ha[...,None]+np.array([0,177,64])*(1-ha[...,None])).astype(np.float32)
O={}
for v,(ox,oy) in dict(F=(0,0),Q=(512,0),S=(0,512),B=(512,512)).items():
    s=k0/1.6; T=cv2.resize(cv2.cvtColor(hc[oy:oy+512,ox:ox+512],cv2.COLOR_RGB2GRAY),None,fx=s,fy=s,interpolation=cv2.INTER_AREA); M=(cv2.resize(ha[oy:oy+512,ox:ox+512],(T.shape[1],T.shape[0]))>.9).astype(np.float32); ys,xs=np.where(M>0); a,b,c,d=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    x0,y0,x1,y1=BB[v]; X0,Y0=max(0,x0-70),max(0,y0-70); I=cv2.cvtColor(G[Y0:y1+70,X0:x1+70],cv2.COLOR_RGB2GRAY).astype(np.float32); q=cv2.matchTemplate(I,T[a:b,c:d],cv2.TM_CCOEFF_NORMED,mask=M[a:b,c:d]); q[~np.isfinite(q)]=-1; _,m,_,p=cv2.minMaxLoc(q)
    cx,cy=J['cel'][v]; O[v]=(X0+p[0]-c+(256-cx*1.6)*s, Y0+p[1]-a+(256+cy*1.6)*s); print(v,round(m,3),'eje',np.round(O[v],1))
def medio(v,yy=60):   # centro del cráneo a 60 mm sobre los ojos
    y=int(ey-yy*k0); x0,_,x1,_=BB[v]; w=np.where(A[y,x0-5:x1+5]>.5)[0]; return x0-5+(w[0]+w[-1])/2
ey=float(sys.argv[1]) if len(sys.argv)>1 else O['F'][1]
for v in 'FQSDB': print(v,'centro cráneo (mm)', round((medio(v)-O[v][0])/k0,1) if v in O else medio(v))
json.dump({v:[float(x) for x in O[v]] for v in O},open('dib/ejes.json','w'))
EY=332.; EJ={v:O[v][0] for v in O}; EJ['D']=1535.; EJ['B']=1955.
S1=1.6; S2=1.6; CUT=-50; CO=['F','Q','S','D','B']
def malla(cx,cy,s,n=512):   # px de la celda -> px de la lámina
    y,x=np.mgrid[0:n,0:n].astype(np.float32); return (cx+(x-256)/s), (cy-(y-256)/s)
def muestra(img,v,cx,cy,s,n=512,ss=1):
    X,Y=malla(cx,cy,s,n); return cv2.remap(img,(EJ[v]+X*k0).astype(np.float32),(EY-Y*k0).astype(np.float32),cv2.INTER_LANCZOS4 if img.dtype==np.float32 and img.ndim==3 else cv2.INTER_LINEAR,borderValue=0),X,Y
LB,_=N.label(A>.02); DU={v:LB[BB[v][1]+150,(BB[v][0]+BB[v][2])//2] for v in BB}; print('islas',DU); AV={v:np.where(LB==DU[v],A,0).astype(np.float32) for v in BB}
def sdf(a):   # alfa -> distancia al borde (128 = contorno, 12 por px), con precisión de subpíxel
    b=cv2.resize(a.astype(np.float32),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)>.5; d=N.distance_transform_edt(b)-N.distance_transform_edt(~b); d=cv2.resize(d.astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)/4; return np.clip(128+d*12,0,255)
def sangra(c,al): i=N.distance_transform_edt(al<.98,return_distances=False,return_indices=True); return c[i[0],i[1]]
SK=np.zeros(A.shape,bool); 
for v in 'FQSD': x0,y0,x1,y1=BB[v]; t=piel(C[y0-5:y1+5,x0-5:x1+5],A[y0-5:y1+5,x0-5:x1+5]); SK[y0-5:y1+5,x0-5:x1+5]=N.binary_fill_holes(N.binary_closing(t,iterations=2))
PO=np.zeros(A.shape,np.uint8)
for p in ([(146,298),(152,290),(162,281),(175,275),(216,275),(220,300),(150,303)],[(268,275),(330,277),(340,290),(343,302),(268,302)],[(775,268),(807,268),(811,281),(812,290),(812,308),(811,318),(809,330),(808,345),(809,362),(775,362)]): cv2.fillPoly(PO,[np.array(p,np.int32)],1)
SK|=PO>0
CARA=cv2.GaussianBlur(cv2.dilate(SK.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))).astype(np.float32),(0,0),1.2)
# mechones que caen por delante del hombro, cortados por su propia línea de tinta (el resto de la melena va detrás del cuello)
FR=np.zeros(A.shape,np.uint8)
for p in ([(0,300),(136,300),(136,412),(143,460),(143,488),(141,505),(145,530),(147,552),(149,572),(158,588),(170,603),(180,613),(180,640),(0,640)],[(445,300),(340,300),(324,425),(327,455),(331,475),(336,490),(343,515),(350,535),(355,555),(354,570),(338,590),(338,640),(445,640)],
 [(446,300),(580,300),(580,392),(579,420),(575,450),(567,480),(556,508),(552,535),(554,558),(561,576),(561,640),(446,640)],[(860,440),(790,440),(752,464),(752,472),(757,500),(763,520),(766,545),(763,562),(755,577),(729,594),(729,640),(860,640)]): cv2.fillPoly(FR,[np.array(p,np.int32)],1)
FR=cv2.GaussianBlur(FR.astype(np.float32),(0,0),.7); LI=cv2.GaussianBlur(cv2.polylines(np.zeros(A.shape,np.float32),[np.array([(139,500),(143,530),(145,554)],np.int32)],False,1.,5),(0,0),.7)[...,None]
CF=C*(1-LI)+np.array([8,6,5],np.float32)*LI
H=np.zeros((1024,1536,4),np.float32); T=np.zeros((1024,2048,4),np.float32); D={'v':{},'c':{},'t':{},'e':{}}
for i,v in enumerate(CO):
    x0,y0,x1,y1=BB[v]; o=((i%3)*512,(i//3)*512); mx=((x0+x1)/2-EJ[v])/k0
    top=(EY-y0)/k0; cy=(top-100)/2; cx=mx
    if v in 'FQS' : pass
    c,X,Y=muestra(C,v,cx,cy,S1); a,_,_=muestra(AV[v],v,cx,cy,S1); f,_,_=muestra(CARA,v,cx,cy,S1)
    a=np.minimum(a,np.maximum(np.clip((Y-CUT)*S1+.5,0,1),f if v!='B' else 0)); H[o[1]:o[1]+512,o[0]:o[0]+512]=np.dstack([np.clip(sangra(c,a),0,255),sdf(a)]); D['c'][v]=[round(cx,2),round(cy,2)]
    ty=-94.; c,X,Y=muestra(C,v,cx,ty,S2); a,_,_=muestra(AV[v],v,cx,ty,S2); a=np.minimum(a,np.clip((8-Y)*S2+.5,0,1)); o=((i%4)*512,(i//4)*512)
    if v in 'FQ':
        r=(512*(5+'FQ'.index(v)-4),512); T[r[1]:r[1]+512,r[0]:r[0]+512]=np.dstack([np.clip(sangra(c,a),0,255),sdf(a)]); fr,_,_=muestra(FR,v,cx,ty,S2); c,_,_=muestra(CF.astype(np.float32),v,cx,ty,S2); a=np.minimum(a,fr)
    T[o[1]:o[1]+512,o[0]:o[0]+512]=np.dstack([np.clip(sangra(c,a),0,255),sdf(a)]); D['t'][v]=[round(cx,2),ty]
    print(v,'celda',D['c'][v],'mm x',round((x0-EJ[v])/k0),round((x1-EJ[v])/k0),'y',round(top),round((EY-y1)/k0))
# gestos: solo el interior de la cara, sin tocar el contorno
P=224; Yt=np.zeros((1024,2048,4),np.float32); n=0
for v in 'FQS':
    img=L(GS[v]); gc,ga=lim(img); x0,y0,x1,y1=BB[v]; X0,Y0=x0-20 if x0>20 else 0,y0-20; ref=G[Y0:y1+20,X0:x1+20]; bb=dict(F=(50,24,311,346),Q=(52,19,294,349),S=(45,14,297,348))[v]; s=(y1-y0)/(bb[3]-bb[1])
    M=np.array([[1/s,0,bb[0]-(x0-X0)/s],[0,1/s,bb[1]-20/s]],np.float32); g1=lambda q,z:cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_RGB2GRAY),(0,0),z).astype(np.float32)
    sk=SK[Y0:y1+20,X0:x1+20]; m=N.binary_dilation(sk,iterations=9).astype(np.uint8); tb=(bb[1]-8,bb[0]-8); tp=g1(img,1.3)[tb[0]:bb[3]+8,tb[1]:bb[2]+8]; I0=cv2.invertAffineTransform(M.astype(np.float64)); I0=(np.vstack([I0,[0,0,1]])@np.array([[1,0,tb[1]],[0,1,tb[0]],[0,0,1.]]))[:2].astype(np.float32); cc,I0=cv2.findTransformECC(tp,g1(ref,2),I0,cv2.MOTION_AFFINE,(3,500,1e-7),m,5); M=(np.vstack([cv2.invertAffineTransform(I0.astype(np.float64)),[0,0,1]])); M=(np.array([[1,0,tb[1]],[0,1,tb[0]],[0,0,1.]])@M)[:2]; print(v,'casa',round(cc,3),np.round(M,3).tolist())
    ys,xs=np.where(sk); fx=[(xs.min()+X0-EJ[v])/k0,(xs.max()+X0-EJ[v])/k0]
    # ventana de 140 mm: del entrecejo a la barbilla
    cx={'F':0,'Q':(fx[1]-60),'S':(fx[1]-62)}[v]; cy=-22.; D['e'][v]=[round(float(cx),2),cy]
    XX,YY=malla(cx,cy,S1,P); XX=XX-(256-P/2)/S1+0; 
    y,x=np.mgrid[0:P,0:P].astype(np.float32); XX=cx+(x-P/2)/S1; YY=cy-(y-P/2)/S1; px=EJ[v]+XX*k0; py=EY-YY*k0
    # máscara: interior de la piel, 2,5 px por dentro del contorno
    di=N.distance_transform_edt(SK).astype(np.float32); mk=cv2.remap(di,px.astype(np.float32),py.astype(np.float32),cv2.INTER_LINEAR); al=np.clip((mk-1.2)/2.2,0,1)
    # la oreja no cambia
    lab,_=N.label(SK); eye=lab[int(EY),int(EJ[v]+ (45 if v=='F' else 40 if v=='Q' else 60)*k0)]; 
    b=np.minimum(np.clip((P/2-abs(x-P/2)-1)/8,0,1),np.clip((P/2-abs(y-P/2)-1)/8,0,1)); al=al*b
    gd=N.distance_transform_edt(ga>.5).astype(np.float32); base=cv2.remap(G.astype(np.float32),px.astype(np.float32),py.astype(np.float32),cv2.INTER_LANCZOS4); m0=None
    for j,nom in enumerate(XN):
        ox,oy=(j%4)*362,(j//4)*362
        if m0 is None: m0=g1(img,1.0)
        # cada cabeza de la hoja, casada con la neutra por el pelo
        W=np.array([[1,0,ox],[0,1,oy]],np.float32)
        if j: a0=m0[bb[1]-4:bb[1]+110,bb[0]-4:bb[2]+4]; q=np.array([[1,0,bb[0]-4+ox],[0,1,bb[1]-4+oy]],np.float32); cc,q=cv2.findTransformECC(a0,m0,q,cv2.MOTION_TRANSLATION,(3,200,1e-7)); W=np.array([[1,0,q[0,2]-bb[0]+4],[0,1,q[1,2]-bb[1]+4]],np.float32)
        u=M[0,0]*(px-X0)+M[0,1]*(py-Y0)+M[0,2]+W[0,2]; w=M[1,0]*(px-X0)+M[1,1]*(py-Y0)+M[1,2]+W[1,2]
        c=cv2.remap(img.astype(np.float32),u.astype(np.float32),w.astype(np.float32),cv2.INTER_LANCZOS4); c=c+.4*(c-cv2.GaussianBlur(c,(0,0),1.3))
        g_=cv2.remap(gd,u.astype(np.float32),w.astype(np.float32),cv2.INTER_LINEAR); ae=np.minimum(al,np.clip((g_-3.6)/1.3,0,1)); sp=(base[...,0]>235)&(base[...,1]>180)&(c[...,0]>235)&(c[...,1]>180)&(al>.9); c=np.clip(c+np.median(base[sp],0)-np.median(c[sp],0),0,255)
        X0c,Y0c=(n%9)*P,(n//9)*P; Yt[Y0c:Y0c+P,X0c:X0c+P]=np.dstack([c,ae*255]); n+=1
def guarda(a,f,q=92): Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8)).save(f,quality=q,method=6,alpha_quality=100,exact=True)
guarda(H,f'dib/d{ID}.webp'); guarda(T,f'dib/e{ID}.webp'); guarda(Yt[:P*4,:P*9],f'dib/y{ID}.webp'); D['x']=XN; json.dump(D,open('dib/dib.json','w')); print(D)
# hoja de control
def ve(a): al=np.clip((a[...,3:]-128)/6+.5,0,1); return a[...,:3]*al+np.array([255,0,255.])*(1-al)
Image.fromarray(np.hstack([ve(H),ve(T)]).astype(np.uint8)).resize((2333,667)).save('dib/ver1.png')
o=[]
for i,v in enumerate('FQS'):
    fila=[]
    for j in range(12):
        c=ve(H[0:512,i*512:i*512+512]).copy(); ex,ey2=D['e'][v]; cx,cy=D['c'][v]; q=int(round((ex-cx)*S1+256-P/2)),int(round((cy-ey2)*S1+256-P/2)); k=i*12+j; p=Yt[(k//9)*P:(k//9)*P+P,(k%9)*P:(k%9)*P+P]; a=p[...,3:]/255; z=c[q[1]:q[1]+P,q[0]:q[0]+P]; c[q[1]:q[1]+P,q[0]:q[0]+P]=z*(1-a[:z.shape[0],:z.shape[1]])+p[:z.shape[0],:z.shape[1],:3]*a[:z.shape[0],:z.shape[1]]; fila.append(c[60:470,60:480])
    o+= [np.hstack(fila[:6]),np.hstack(fila[6:])]
Image.fromarray(np.vstack(o).astype(np.uint8)).save('dib/ver2g.png'); im=Image.open('dib/ver2g.png'); im.resize((1900,1855)).save('dib/ver2.png')
