# estampado repetible a partir de una foto de la tela: python3 tela.py <club> [T]
# busca solo el periodo del dibujo, endereza, casa los bordes y lo deja en dos tintas planas (alfa = dibujo)
import sys,cv2,numpy as np
from PIL import Image
c=sys.argv[1]; T=int(sys.argv[2]) if len(sys.argv)>2 else 1024
import glob; i=cv2.imread([f for f in glob.glob(f'{c}/tela.*') if not f.endswith('.svg')][0]); H,W=i.shape[:2]
# dos tintas: k-means en Lab
L=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32); p=L[::4,::4].reshape(-1,3); _,lb,ce=cv2.kmeans(p,2,None,(3,40,.1),4,cv2.KMEANS_PP_CENTERS); n=np.bincount(lb.ravel()); fo,di=(ce[0],ce[1]) if n[0]>n[1] else (ce[1],ce[0])
v=di-fo; m=np.clip(((L-fo)@v)/(v@v),0,1).astype(np.float32)
hx=lambda q:'#%02x%02x%02x'%tuple(int(x) for x in cv2.cvtColor(np.uint8([[q]]),cv2.COLOR_LAB2RGB)[0,0]); print('fondo',hx(fo),'dibujo',hx(di),'cubre %.0f%%'%(100*n.min()/n.sum()))
# periodo: mejor correlación desplazando en cada eje, con algo de giro de la foto
b=(m>.5).astype(np.float32)
def co(dx,dy,s=1):
    a=b[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]; d=b[max(0,-dy):H-max(0,dy),max(0,-dx):W-max(0,dx)]
    a,d=a[::s,::s].ravel()-a.mean(),d[::s,::s].ravel()-d.mean(); return float(a@d/np.sqrt((a@a)*(d@d)+1e-9))
def busca(eje):
    N=W if eje==0 else H; q=max((co(*((k,j) if eje==0 else (j,k)),6),k,j) for k in range(int(N*.15),int(N*.92),3) for j in range(-24,25,6))
    return max((co(*((k,j) if eje==0 else (j,k)),2),k,j) for k in range(q[1]-4,q[1]+5) for j in range(q[2]-6,q[2]+7))
X,Y=busca(0),busca(1); print('periodo horizontal',X,'vertical',Y)
if min(X[0],Y[0])<.4: print('AVISO: repetición dudosa; hace falta una foto más grande, plana y de frente')
A=np.array([X[1],X[2]],float); B=np.array([Y[2],Y[1]],float); alto=int(round(T*np.linalg.norm(B)/np.linalg.norm(A))); 
O=np.array([(W-A[0]-B[0])/2,(H-A[1]-B[1])/2])
def toma(ox,oy):   # celda empezando en otra copia; fuera de la foto, nan
    y,x=np.mgrid[0:alto,0:T].astype(np.float32); u=x/T+ox; w=y/alto+oy; mx=(O[0]+u*A[0]+w*B[0]).astype(np.float32); my=(O[1]+u*A[1]+w*B[1]).astype(np.float32); z=cv2.remap(m,mx,my,cv2.INTER_AREA if T<A[0] else cv2.INTER_CUBIC,borderValue=-1); d=np.minimum(np.minimum(mx,W-1-mx),np.minimum(my,H-1-my)); return z,d
# cada punto sale de la copia en la que cae más lejos del borde de la foto; así los bordes casan solos
R=np.zeros((alto,T),np.float32); D=np.full((alto,T),-9.,np.float32); S=np.zeros_like(R)
for ox in (-1,0,1):
    for oy in (-1,0,1):
        z,d=toma(ox,oy); w=np.clip(d,0,None)**3; R+=np.where(d>2,z*w,0); S+=np.where(d>2,w,0)
R/=np.maximum(S,1e-6); print('huecos',int((S<=0).sum()))
R=cv2.GaussianBlur(np.tile(R,(3,3)),(0,0),1.1*T/1024)[alto:2*alto,T:2*T]; a=np.clip((R-.5)*3.2*T/1024*1024/T+.5,0,1)
hx2=lambda q:[int(x) for x in cv2.cvtColor(np.uint8([[q]]),cv2.COLOR_LAB2RGB)[0,0]]
o=np.zeros((alto,T,4),np.uint8); o[...,:3]=hx2(di); o[...,3]=(a*255).astype(np.uint8); Image.fromarray(o).save(f'{c}/patron.png')
q=Image.new('RGB',(T*2,alto*2),tuple(hx2(fo))); t=Image.fromarray(o)
for x in (0,T):
    for y in (0,alto): q.paste(t,(x,y),t)
q.resize((1000,1000*alto//T)).save('/tmp/tela.png'); print(T,alto)
