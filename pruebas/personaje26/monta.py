# junta las cinco cabezas del 26, pinta la barba del de 23 y deja todo listo para el juego
import json,shutil,cv2,numpy as np; from PIL import Image
P='/home/claude/t/p26/'; D='/home/claude/hero-stick/next/cab/'; SAL={'n':('A','7n','26n'),'m':('A','7m','26m'),'k':('B','7j','2615j'),'j':('A','7j','26j'),'a':('A','7a','26a')}; ESC={'n':1.54,'m':1.11,'k':1.09,'j':1.08,'a':1.05}
def barba(A,d):
    k=2.04; cx,ey=199.5,73.; S=4; W=np.interp; f=A[512:,:512,:3].astype(np.float32); P_=np.array(d['p']); c0=P_[-1,0]
    mm=lambda p:np.array([((x-cx)*k,(ey-y)*k) for x,y in p]); px=lambda q:np.round(np.c_[(q[:,0]*3+256)*S,((102-q[:,1])*2.25)*S]).astype(np.int32)
    # la lámina es casi simétrica: se dibuja un lado y se refleja. x,y en px de la lámina
    pat=[(29.5,70),(26.6,76),(25.4,82),(24.8,87),(23.6,92),(21.6,94.6),(20.6,93.6),(19.6,96.8),(18.6,95.6),(17.4,98.6),(16.4,97.2),(15.2,99.6),(13.6,97.2),(11.4,94),(8,91.8),(4,90.7),(0,91.2)]
    inn=[(0,95.6),(5,96.2),(9.2,98.2),(11.2,101.2),(10.8,104.2),(9.6,103.6),(9,106.4),(7.6,105.2),(6.6,107),(5.2,104.6),(4.4,102.4),(0,101.6)]
    # patilla: su borde delantero sale del perfil de la lámina (z), pasado al ancho de la cara
    def xz(y,zz):
        Y=(ey-y)*k; r=[np.interp(-Y,-P_[:,0],P_[:,q]) for q in range(6)]; e=np.interp(-Y,-P_[:,0],P_[:,6]); t=np.linspace(0,np.pi/2,200)[::-1]; w,zf,zc=r[1],r[2],r[4]; return float(np.interp(zz,zc+(zf-zc)*np.cos(t)**(2/e),w*np.sin(t)**(2/e)))/k
    pat=[(xz(y,(px_-512.8)*2.02),y) for y,px_ in ((60,521.5),(66,521.5),(72,521.5),(78,521.8),(82,522.3),(85.5,523),(88.5,524.2),(87.8,524.6),(91.2,526.5),(90.6,527.2),(93.8,530),(93.2,531),(96,535))]+pat[7:]; print('patilla',[(round(a,1),b) for a,b in pat[:10]])
    z=np.zeros((512*S,512*S),np.uint8); L_=[(cx-a,b) for a,b in pat]; R_=[(cx+a,b) for a,b in pat[::-1]]; baj=[(cx+60,70),(cx+60,140),(cx-60,140),(cx-60,70)]
    cv2.fillPoly(z,[px(mm(L_+R_[1:]+baj))],255); ip=[(cx-a,b) for a,b in inn]+[(cx+a,b) for a,b in inn[::-1]]; cv2.fillPoly(z,[px(mm(ip))],0)
    a=cv2.resize(z,(512,512),interpolation=cv2.INTER_AREA)/255.; col=np.array([52,45,47.]); o=np.empty_like(f); o[:]=col
    # pelos: trazos cortos claros y oscuros que siguen la mandíbula
    h=np.zeros((512*S,512*S),np.float32); r=np.random.RandomState(26)
    for i in range(300):
        x=r.uniform(-29,29); y=r.uniform(90,120); g=r.uniform(1.6,3.4); dx=-np.sign(x)*g*min(1,abs(x)/16)*.55; q=px(mm([(cx+x,y),(cx+x+dx,y+g)])); cv2.line(h,tuple(map(int,q[0])),tuple(map(int,q[1])),(1. if i%3 else -1.),5,cv2.LINE_AA)
    h=cv2.resize(h,(512,512),interpolation=cv2.INTER_AREA)[...,None]; o=o+np.maximum(h,0)*[17,14,15]+np.minimum(h,0)*[26,24,25]
    # borde de tinta por dentro
    e=np.clip(1-np.abs(cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)-1.)/1.6,0,1)[...,None]; o=o*(1-.55*e)+np.array([18,14,15.])*.55*e
    f=f*(1-a[...,None])+o*a[...,None]; A[512:,:512,:3]=np.clip(f,0,255); return A
N={}; R={}
for e,(t,v,n) in SAL.items():
    d=json.load(open(P+f'{t}/c4/nuevo5.json'))[v]; r=[json.load(open(f)) for f in __import__('glob').glob(P+f'{t}/cab/r26*.json')]; r={k:w for q in r for k,w in q.items()}[v]; r['s']=ESC[e]
    A=np.array(Image.open(P+f'{t}/c4/q5/q{v}.webp').convert('RGBA'))
    piel=np.array([int(d['cj'][7][i:i+2],16) for i in (1,3,5)],float); f=A[512:,:512,:3].astype(float); dif=np.abs(f-piel).sum(-1)>90; vv,uu=np.mgrid[0:512,0:512]; X_=np.abs(uu+.5-256)/3; Y_=102-(vv+.5)/2.25; xs=X_[dif&(Y_>d['cj'][3]-1)&(Y_<d['cj'][2]+4)&(X_>20)]; an=float(xs.max()-d['cj'][0]+2.5); print('ojo hasta',round(xs.max(),1),'tapa',round(an,1))
    d['cj']=(d['cj']+[0])[:9]+[round(max(30.,an+8),1)]   # ancho que hay que tapar al cerrar el ojo
    z0,z1,y0,y1=d['or']; Z_=(uu+.5-256)/1.5-35; YS=200-(vv+.5)/1.5; q=A[512:,512:]; r_=(Z_>z1-10)&(Z_<z1+9)&(YS>y0-9)&(YS<y1+9)&((q[...,:3].astype(float).sum(-1)<piel.sum()*.80)); r_=cv2.dilate(r_.astype(np.uint8),np.ones((3,3)))>0; q[...,:3]=np.where(r_[...,None],piel,q[...,:3]).astype(np.uint8)
    if e=='a': A=barba(A,d); d['cj'][4]=-52.5
    Image.fromarray(A).save(D+f'q{n}.webp',quality=92,method=6,exact=True); shutil.copy(P+f'{t}/c4/q5/p{v}.webp',D+f'p{n}.webp'); shutil.copy(P+f'f6/f26{e}.webp',D+f'f{n}.webp'); N[n]=d; R[n]=r; print(n,d['cj'],d['ps'],d['ph'])
json.dump([N,R],open(P+'26.json','w'),separators=(',',':'))
