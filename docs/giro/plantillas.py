import json,cv2,os,sys,numpy as np
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../next/cab/'); J=json.load(open(R+'fiel.json')); G=np.array([0,177,64],np.float32); HI=np.array([66,40,25],np.float32)
OF=dict(F=(0,0),Q=(512,0),S=(0,512),B=(512,512)); C={}
def cab(f):
    if f not in C: C[f]=np.array(Image.open(R+f+'.webp').convert('RGBA')).astype(np.float32)
    return C[f]
def capa(im,v,c,e,X,Y,s):   # muestrea la casilla de una vista en coordenadas de mm
    ox,oy=OF[v]; u=((X-c[0])*e+256).astype(np.float32); w=(256-(Y-c[1])*e).astype(np.float32); z=im[oy:oy+512,ox:ox+512]; p=cv2.remap(z,u,w,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=np.clip((p[...,3]-128)/12*s/e+.5,0,1)*((u>3)&(u<509)&(w>3)&(w<509)); return np.clip(p[...,:3],0,255),a
def pon(b,c,a): a=a[...,None]; return b*(1-a)+c*a
# sénior: sale de la lámina de Xavi, no del juego
LS='/mnt/user-data/uploads/edc91366-image.png'; L=np.array(Image.open(LS).convert('RGB')).astype(np.float32) if os.path.exists(LS) else None   # lámina de la 26 sénior que subió Xavi
SE=dict(F=(160,97,64/93,(28,0,262,300)),Q=(1088,232,141/93,(832,20,1240,740)),S=(441,98,65/93,(296,0,512,385)),B=(687,97,64/93,(562,0,815,380)))
NK=dict(F=[(138,151),(150,159.5),(160,162.5),(170,159.5),(182,151),(183,180),(193,191),(160,215),(127,191),(136,180)],Q=[(1000,317),(1008,315),(1014,309),(1022,320),(1035,334),(1060,350),(1085,362),(1112,374),(1107,385),(1103,420),(1101,455),(1105,468),(1138,488),(1139,504),(1125,505),(1090,497),(1050,472),(1010,449),(983,442),(1000,425),(1005,400),(1005,370),(1001,330)],S=[(415,131),(421,132),(426,129.5),(431,138),(437,146),(444,153),(452,160),(455,162),(455,222),(395,222),(393,190),(403,180),(410,165),(414,145)])
JW=dict(Q=[(1014,309),(1022,320),(1035,334),(1060,350),(1085,362),(1112,372)],S=[(426,129.5),(431,138),(437,146),(444,153),(452,159),(462,161)])
def senior():
    o={}
    for v,(ex,ey,k,(x0,y0,x1,y1)) in SE.items():
        K=3 if v!='Q' else 2; t=cv2.resize(L[y0:y1,x0:x1],None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4); t=np.clip(t,0,255)
        gris=(t.max(2)-t.min(2)<14)&(t.min(2)>150); verde=(t[...,1]-np.maximum(t[...,0],t[...,2])>14); m=lambda P:[np.round((np.array(P)-[x0,y0])*K).astype(np.int32)]
        if v in NK:
            z=np.zeros(t.shape[:2],np.uint8); cv2.fillPoly(z,m(NK[v]),1)
            if v=='S': verde|=z>0
            else: t=np.where((z>0)[...,None]&True,HI,t)
        if v in JW: cv2.polylines(t,m(JW[v]),False,(12,9,8),int(round(4.2*k*K/1.0*.9)),cv2.LINE_AA)
        # por debajo del cuello solo queda el pelo con su tinta: fuera camiseta y brazos
        r_,g_,b_=t[...,0],t[...,1],t[...,2]; pe=((r_-b_>28)&(r_<222)&(r_>52)&(r_-g_>12)&(r_-g_<74)).astype(np.uint8); pe=cv2.morphologyEx(pe,cv2.MORPH_OPEN,np.ones((K+1,K+1),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(pe); pe=(st[l,4]>220*K*K*(k/.69)).astype(np.uint8)*(l>0); g=int(2.6*K*(k/.69)**.6); pe=cv2.dilate(pe.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*g+1,2*g+1))); yy=np.arange(t.shape[0])[:,None]/K+y0; verde|=(pe==0)&(yy>dict(F=176,Q=425,S=185,B=175)[v])
        a=(~(gris|verde)).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(st[1:,4])).astype(np.uint8); a=cv2.erode(a,np.ones((2,2),np.uint8)).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),.8)
        o[v]=(t,a,(ex-x0)*K,(ey-y0)*K,k*K)
    return o
SR=senior() if os.path.exists('/mnt/user-data/uploads/edc91366-image.png') else None
def vista(id,v,X,Y,s,cola=1,corte=None):
    b=np.broadcast_to(G,X.shape+(3,)).copy(); lim=1 if corte is None else np.clip((Y-corte)*s+.5,0,1)
    if id=='126a':
        t,a,ex,ey,k=SR[v]; u=(ex+X*k).astype(np.float32); w=(ey-Y*k).astype(np.float32); return pon(b,cv2.remap(t.astype(np.float32),u,w,cv2.INTER_AREA if s<k else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255),cv2.remap(a,u,w,cv2.INTER_LINEAR,borderValue=0)*lim)
    d=J[id]; ls=[('h',d['cel'][v],1.6)]
    if cola and 'tc' in d and v in d['tc']: ls.insert(0 if v!='B' or id.startswith('126') else 1,('t',d['tc'][v],ET(d)))
    for l,c,e in ls: q,a=capa(cab(l+id),v,c,e,X,Y,s); b=pon(b,q,a*lim)
    return b
def ET(d): return 1.05
def malla(x0,x1,y0,y1,s): y,x=np.mgrid[0:int((y1-y0)*s),0:int((x1-x0)*s)].astype(np.float32); return x0+x/s,y1-y/s
def caja(id,v,cola,corte=None):
    X,Y=malla(-420,420,-460,260,.5); a=np.abs(vista(id,v,X,Y,.5,cola,corte)-G).max(2)>30; ys,xs=np.where(a); return X[0,xs.min()]-4,X[0,xs.max()]+6,Y[ys.max(),0]-6,Y[ys.min(),0]+4
def giro(id,W=2172,H=724):
    B={v:caja(id,v,1) for v in 'FQSB'}; B['D']=B['S']; O='FQSDB'; an=[B[v][1]-B[v][0] for v in O]; y0=min(b[2] for b in B.values()); y1=max(b[3] for b in B.values()); gap=44; s=min((W-gap*6)/sum(an),(H-60)/(y1-y0)); o=np.broadcast_to(G,(H,W,3)).copy(); gp=(W-s*sum(an))/6; x=gp; ty=int((H-(y1-y0)*s)/2)
    for v,a in zip(O,an):
        if v!='D': X,Y=malla(B[v][0],B[v][1],y0,y1,s); im=vista(id,v,X,Y,s); xi=int(x); o[ty:ty+im.shape[0],xi:xi+im.shape[1]]=im
        x+=a*s+gp
    return o,s
def rej(id,v,W=1536,H=1024):
    c=-106 if id.startswith('126') else None; b=caja(id,v,id.startswith('126'),c); s=min((W/4-26)/(b[1]-b[0]),(H/3-22)/(b[3]-b[2])); X,Y=malla(*b,s); im=vista(id,v,X,Y,s,id.startswith('126'),c); o=np.broadcast_to(G,(H,W,3)).copy()
    for j in range(12): x=int((j%4+.5)*W/4-im.shape[1]/2); y=int((j//4+.5)*H/3-im.shape[0]/2); o[y:y+im.shape[0],x:x+im.shape[1]]=im
    return o,s
ED=dict(n='07',m='12',j='17',a='25')
def nom(id):
    if id.endswith('15j'): n,e=id[:-3],'15'
    else: n,e=id[:-1],ED[id[-1]]
    ch=n in('107','3','8','10','5','126'); return f"{'chica' if ch else 'chico'}-{int(n)%100:02d}-{e}anos"
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else [i+e for i in ('107','3','5','8','10','126','4','7','9','11','14','26') for e in 'nmja']+['12615j','2615j']
    for id in ids:
        if id=='126m': continue
        r=[]; 
        for k,(q,f) in enumerate((('1-giro',lambda:giro(id)),('2-gestos-frente',lambda:rej(id,'F')),('3-gestos-tres-cuartos',lambda:rej(id,'Q')),('4-gestos-perfil',lambda:rej(id,'S')))):
            o,s=f(); r.append(round(float(s),2)); d='pl/'+nom(id); os.makedirs(d,exist_ok=True); Image.fromarray(np.clip(o+.5,0,255).astype(np.uint8)).save(f'{d}/{nom(id)}-{q}.png',optimize=True)
        print(id,nom(id),r,flush=True)
