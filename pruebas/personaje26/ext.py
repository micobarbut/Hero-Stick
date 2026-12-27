import cv2,numpy as np,json,sys; from PIL import Image; from scipy import ndimage as nd; sys.path.insert(0,'/home/claude/t/p26'); import med; E,TR,SF=sys.argv[1:4]; L=med.L(E); U='/home/claude/t/p26/'
S=1.5;N=512;YT=200; UC=dict(F=0,Q=0,S=-35,B=0); OUT={}; filas=[]
def rasgos(d,M):
    k=lambda v:d[v][2]; o={}
    for v in 'FQS':
        x0,y0,kk=d[v][:3]; p=[((x-x0)*kk,(y0-y)*kk) for x,y in d['p'+v]]; m=M['FQS'.index(v)]; ys=np.where(m.any(1))[0]; T=YT-ys[0]/S; xt=np.where(m[ys[0]+18])[0]; r=int((YT-60)*S); xs=np.where(m[r])[0]; X=lambda c:(c-N/2)/S+UC[v]
        D=-p[4][1]
        if v=='F': j=[(-62,-.69*D),(62,-.69*D),(0,70)]
        if v=='Q': j=[(p[0][0]-39,-.69*D),(p[1][0]+6,-.69*D),((p[0][0]+p[1][0])/2+10,68)]
        if v=='S': j=[(p[5][0]+29,-.74*D),(p[2][0]-12,-.74*D),(p[0][0]+26,68)]
        q=p+[(X((xt[0]+xt[-1])/2)*(.6),T-8),(X(xs[0]),60),(X(xs[-1]),60)]+j; o[v]=[[round(a),round(b)] for a,b in q]
    return o
# misma medida en las cuatro vistas y entre jugadores (alto total de cabeza parecido; la 3 y la 10 sin contar coleta ni moño)
FAC={'Q':{7:1.036,14:1.04,4:1.06,9:1.08,11:1.08,10:.97,8:1.01},'S':{7:1.03,14:1.066,4:1.03,9:1.08,11:1.06,107:1.026},'B':{7:1.04,14:1.05,4:1.02,9:.97,11:1.05,8:1.05}}
ESC={i:L[i]['s'] for i in L}; FAC={"Q":{i:1.07 for i in L}}
CY3=2.35; TOPV={(3,'F'):150.,(3,'S'):147.,(3,'B'):150.,(3,'Q'):None,(10,'F'):141.,(10,'S'):144.,(10,'B'):144.,(10,'Q'):None}
def tapa(im,dv,P,v):   # alto del pelo sobre los ojos, en mm: arriba de la silueta sin mechones sueltos
    x0,y0,k=dv[:3]; a=im.astype(int); bg=np.median(a[:8].reshape(-1,3),0); w=170/k; r=a[:int(y0),max(0,int(x0-w)):int(x0+w)]; m=(np.abs(r-bg).sum(2)>70).sum(1); return (y0-np.where(m>.40*m.max())[0][0])*k
for i,d in L.items():
    for v_ in FAC:
        if i in FAC[v_]: t_=list(d[v_]); t_[2]*=FAC[v_][i]; d[v_]=tuple(t_)
    im=cv2.imread(U+d['f']+'-image.png'); H=[]; A=np.zeros((1024,1024,4),np.uint8); M=[]; TP={}
    for n,v in enumerate('FQSB'):
        x0,y0,k,P=d[v]; uc=UC[v]; q=1/(k*S); T=np.array([[q,0,x0+(uc-N/2/S)/k],[0,q,y0-YT/k]]); TV=TOPV.get((i,v)) or tapa(im,d[v],P,v); TP[v]=TV; f_=TP['F']/TV if v!='F' else 1.; gx,gy=np.meshgrid(np.arange(N,dtype=np.float32),np.arange(N,dtype=np.float32)); ymm=YT-gy/S; ymm=np.where(ymm>0,ymm/f_,ymm); zmm=(gx-N/2)/S+uc
        if i==3 and v=='S': zmm=np.where(zmm<-128,-128+(zmm+128)*1.65,zmm)
        if i==3 and v=='S': ymm=np.where((ymm<0)&(zmm<-106),ymm*CY3,ymm)
        c=cv2.remap(im,(x0+zmm/k).astype(np.float32),(y0-ymm/k).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); WX,WY=(x0+zmm/k),(y0-ymm/k)
        if v=='Q': z8=np.zeros((im.shape[0]*4,im.shape[1]*4),np.uint8); cv2.fillPoly(z8,[np.round((np.array(med.OJO[E])+.5)*4).astype(np.int32)],255); np.save(f'/home/claude/t/p26/{TR}/c4/ojo_{i}{SF}.npy',cv2.remap(cv2.GaussianBlur(z8,(0,0),2),(WX*4+1.5).astype(np.float32),(WY*4+1.5).astype(np.float32),cv2.INTER_LINEAR))
        if k>1: c=cv2.bilateralFilter(c,7,20,3); b=cv2.GaussianBlur(c,(0,0),2.); c=cv2.addWeighted(c,1.8,b,-.8,0)
        a=c.astype(int); sat=a.max(2)-a.min(2); b0=np.median(a[:30,:].reshape(-1,3) if v!='F' or i not in(3,10) else a[:60,:60].reshape(-1,3),0) if 0 else np.median(np.concatenate([a[:60,:20].reshape(-1,3),a[:60,-20:].reshape(-1,3)]),0); yy,xx=np.mgrid[0:N,0:N]/N-.5; F_=np.stack([np.ones_like(xx),xx,yy],-1); ok=(sat<20)&(np.abs(a-b0).sum(2)<50)
        for _ in range(3): co=np.linalg.lstsq(F_[ok],a[ok].astype(float),rcond=None)[0]; bg=F_@co; ok&=np.abs(a-bg).sum(2)<24
        claro=False; dd=np.maximum(0,bg-a).sum(2) if claro else np.abs(a-bg).sum(2); m=(dd>70)|(sat>45) if claro else (dd>42)|(sat>32); xs_=x0+((np.arange(N)-N/2)/S+uc)/k; m[:,(xs_<1)|(xs_>im.shape[1]-2)]=False; z=np.zeros((N,N),np.uint8)
        zz=np.zeros(im.shape[:2],np.uint8); [cv2.fillPoly(zz,[np.round(p).astype(np.int32)],1) for p in [[(x*1.,y*1.) for x,y in p] for p in P]]; z=cv2.remap(zz,WX.astype(np.float32),WY.astype(np.float32),cv2.INTER_NEAREST,borderValue=1)
        m&=z==0; m[int((YT+150)*S):]=False
        m=nd.binary_opening(m,iterations=2); l,_=nd.label(m); s=nd.sum(m,l,range(1,l.max()+1)); m=nd.binary_fill_holes(l==1+int(np.argmax(s)))
        if i in (107,5,3,10): h=(dd<(45 if claro else 20))&(sat<30); lh,_n=nd.label(h&m); sh=nd.sum(h&m,lh,range(1,_n+1)) if _n else []; 
        if i in (107,5,3,10):
            for q_,t_ in enumerate(sh):
                cy_,cx_=nd.center_of_mass(lh==q_+1); px_=x0+((cx_-N/2)/S+uc)/k; py_=y0+(cy_/S-YT)/k
                cara=v!='B' and any(np.hypot((px_-ex)*k,(py_-ey)*k)<34 for ex,ey in d['p'+v][:2])
                if t_>(40 if claro or i==10 else 500) and not cara: m&=lh!=q_+1
        m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)>.5
        e=nd.binary_erosion(m,iterations=2); ix=nd.distance_transform_edt(~e,return_distances=False,return_indices=True); c2=c[ix[0],ix[1]]; sd=nd.distance_transform_edt(m)-nd.distance_transform_edt(~m); y,x=(n//2)*512,(n%2)*512; A[y:y+512,x:x+512,:3]=c2; A[y:y+512,x:x+512,3]=np.clip(128+sd*8,0,255); M.append(m)
    r=rasgos(d,M); OUT[f'{i}{SF}']=dict(p=r,D=round((d['pF'][4][1]-d['F'][1])*d['F'][2]),s=ESC[i])
    for n,v in enumerate('FQSB'):
        t=A[(n//2)*512:(n//2)*512+512,(n%2)*512:(n%2)*512+512,:3].copy(); t[~M[n]]=(90,150,60)
        if v in r:
            for a,b in r[v]: cv2.circle(t,(int((a-UC[v])*S+256),int((200-b)*S)),5,(255,0,255),2)
        H.append(cv2.resize(t,(330,330),interpolation=cv2.INTER_AREA))
    Image.fromarray(A[:,:,[2,1,0,3]]).save(f'/home/claude/t/p26/{TR}/cab/src/{i}{SF}.webp',quality=88,method=6,exact=True,alpha_quality=100);  filas.append(np.hstack(H))
json.dump(OUT,open(f'/home/claude/t/p26/{TR}/cab/r26{SF}.json','w'),separators=(',',':')); 
while len(filas)%2: filas.append(filas[-1]*0)
cv2.imwrite(f'/home/claude/t/p26/r{E}.png',np.vstack([np.hstack(filas[j:j+2]) for j in range(0,len(filas),2)])); print({k:(v['D'],v['s']) for k,v in OUT.items()})
