# rehace la línea de la mandíbula en los dibujos: python3 mandi.py [salida_dir]
import json,numpy as np,sys,os
from PIL import Image,ImageDraw
from scipy import ndimage as N
C='/home/claude/hero-stick/next/cab/'; SAL=sys.argv[1]; os.makedirs(SAL,exist_ok=True); d=json.load(open(C+'fiel.json')); O={'F':(0,0),'Q':(512,0),'S':(0,512)}
SOLO=sys.argv[2].split(',') if len(sys.argv)>2 else None; H=[]; K=4
def sheet(a):
  A=a[...,3].astype(float); t=np.clip((A-128)/12*2+.5,0,1)[...,None]; return (a[...,:3]*t+np.array([150,175,165])*(1-t)).astype(np.uint8)
for id in d:
  if id[0]=='1' and id[1] in 'nmja': continue
  if id=='26a': continue
  if SOLO and id not in SOLO: continue
  D=d[id]; im=np.asarray(Image.open(f'/tmp/cabant/h{id}.webp').convert('RGBA')).copy(); hecho=[]
  for v in 'QSF':
    if (v=='S' and (id[:3]=='107' or id in('3m','3j','3a','5m','5j','5a','10n','10m','10j','10a'))) or (id=='107n' and v!='F'): continue   # el pelo tapa ese tramo
    ox,oy=O[v]; c=im[oy:oy+512,ox:ox+512].copy(); cx,cy=D['cel'][v]; mx=(D['bo'][v][0]-cx)*1.6+256; my=(cy-D['bo'][v][1])*1.6+256
    sol=c[...,3]>=128; rgb=c[...,:3].astype(int); p=rgb[int(my)-6:int(my)+34,int(mx)-46:int(mx)-24].reshape(-1,3); tono=np.median(p,0)
    piel=sol&(np.abs(rgb-tono).sum(2)<150)&(rgb.sum(2)>330)
    L,n=N.label(piel); i=L[int(my)+8,int(mx)-34] or np.bincount(L[int(my)-4:int(my)+20,int(mx)-50:int(mx)-20].ravel())[1:].argmax()+1; cara=L==i
    yb=np.full(512,np.nan)
    for x in range(int(mx)-130,int(mx)+(130 if v=='F' else 30)):
      if 0<=x<512:
        q=np.where(cara[int(my)-60:,x])[0]
        if len(q): yb[x]=q[-1]+int(my)-60
    xc=int(mx)-60+int(np.nanargmax(yb[int(mx)-60:int(mx)+30]))   # barbilla
    # hacia atrás hasta que la línea salte (oreja, pelo) o se acabe
    MEC=id[:3]=='107' or id in('3m','3j','3a','5m','5j','5a','10m','10j','10a'); xs=[xc]; x=xc-1
    while x>0 and not np.isnan(yb[x]) and -8<yb[xs[-1]]-yb[x]<(9 if MEC else 19) and yb[x]>my-(34 if MEC else 58):
      xs.append(x); x-=1
    xs=xs[::-1]
    if v=='F':
      xs=[x for x in xs if x>xc-92]; x=xc+1
      while x<min(511,xc+92) and not np.isnan(yb[x]) and -8<yb[xs[-1]]-yb[x]<(9 if MEC else 19) and yb[x]>my-(24 if MEC else 30): xs.append(x); x+=1
    X=np.array(xs); Y=yb[X]
    if len(X)<30: hecho.append((v,'corto',len(X))); continue
    # pelo por delante: columnas con mucho negro debajo
    g=np.array([sol[int(y)+1:int(y)+40,x].sum() for x,y in zip(X,Y)])
    if v=='F':   # puntas de pelo sueltas bajo la mandíbula: fuera; mechones de verdad: se respetan
      L2,n2=N.label(g>9)
      for k in range(1,n2+1):
        q=np.where(L2==k)[0]
        if (len(q)<15 and abs(X[q].mean()-xc)<72) or g[q].max()<21: g[max(0,q[0]-2):q[-1]+3]=5
      if id=='126n': g[:]=np.minimum(g,5)   # llevaba pegada la sombra del cuello
      g[np.abs(X-xc)<44]=np.minimum(g[np.abs(X-xc)<44],5)
    MEC=MEC or v=='F'; hecho.append((v,len(X),int(g.max()),float(np.median(g))))
    # curva suave: polinomio con peso robusto
    # envolvente: la línea que pasa por fuera, sin escalones hacia dentro
    Ys=N.median_filter(Y,5); h=[]
    for q in zip(X.tolist(),Ys.tolist()):
      while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])>=0: h.pop()
      h.append(q)
    F=np.interp(X,[q[0] for q in h],[q[1] for q in h]); F=N.gaussian_filter1d(F,4,mode='nearest'); T=float(np.clip(np.percentile(g,40),4.2,5.6))
    a0=int(X[0]); a1=int(X[-1]); pend=np.gradient(F,X); T_=T*np.sqrt(1+pend**2)
    # a 4x
    al=np.asarray(Image.fromarray(c[...,3]).resize((512*K,512*K),Image.BILINEAR)); m=al>=128; yy=np.arange(512*K)/K
    XX=np.arange(a0*K,a1*K); FF=np.interp(XX/K,X,F); TT=np.interp(XX/K,X,T_); fin=np.clip((XX/K-a0)/10,0,1) if v!='F' else np.clip(np.minimum(XX/K-a0,a1-XX/K)/10,0,1)   # se afina al llegar al pelo o a la oreja
    gg=np.interp(XX/K,X,g); m2=m.copy(); col=np.zeros((512*K,512*K),bool)
    for k,xx in enumerate(XX):
      base=FF[k]+.5; bot=base+TT[k]*(.35+.65*fin[k]); vie=np.interp(xx/K,X,Y)+min(gg[k],8)+1; wd=min(1,(a1-xx/K)/30); wd=1 if v=='F' else wd*wd*(3-2*wd); bot=bot*wd+max(vie,base+3.5)*(1-wd)
      if MEC:
        if gg[k]>13: continue     # mechón: se respeta
      z=(yy>base-10)&(yy<=bot); m2[z,xx]=True; m2[(yy>bot)&(yy<bot+46),xx]=False; col[(yy>base)&(yy<bot+46),xx]=True
    dd=(N.distance_transform_edt(m2)-N.distance_transform_edt(~m2))/K; nd=np.asarray(Image.fromarray(dd.astype(np.float32)).resize((512,512),Image.BOX)); na=np.clip(128+12*nd,0,255)
    cam=N.binary_dilation((m!=m2),iterations=1); near=N.distance_transform_edt(~cam)/K<14; near=np.asarray(Image.fromarray(near.astype(np.uint8)*255).resize((512,512)))>100
    c[...,3]=np.where(near,na,c[...,3]).astype(np.uint8)
    cv=np.asarray(Image.fromarray(col.astype(np.float32)).resize((512,512),Image.BOX))[...,None]; ink=np.array([24,18,17])
    c[...,:3]=(c[...,:3]*(1-cv)+ink*cv).astype(np.uint8)
    # piel entre la línea vieja y la nueva
    for x in range(a0,a1):
      y0=int(np.interp(x,X,Y)); f=np.interp(x,X,F)
      if MEC and np.interp(x,X,g)>13: continue
      for y in range(max(0,min(y0-2,int(f)-6)),int(f)+1):
        if rgb[y,x].sum()<tono.sum()*.80 or y>y0-2: 
          k=min(1,max(0,f+.5-y)); c[y,x,:3]=(c[max(0,int(min(y0,f))-9),x,:3]*k+ink*(1-k)).astype(np.uint8)
    # motas de la línea vieja dentro de la piel
    for x in range(a0+(8 if MEC else 1),a1-(8 if v=='F' else 3)):
      if MEC and np.interp(x,X,g)>13: continue
      f=int(np.interp(x,X,F)); ref=None
      for y in range(f-26,f-1):
        if y<1: continue
        q=c[y,x,:3].astype(int); 
        if np.abs(q-tono).sum()<70: ref=c[y,x,:3].copy()
        elif ref is not None and y>f-24: c[y,x,:3]=ref; c[y,x,3]=max(c[y,x,3],200) if y<f-3 else c[y,x,3]
    im[oy:oy+512,ox:ox+512]=c
    a=np.asarray(Image.open(f'/tmp/cabant/h{id}.webp').convert('RGBA'))[oy:oy+512,ox:ox+512]; bx=(max(0,int(mx)-(95 if v=='F' else 130)),int(my)-50,max(0,int(mx)-130)+190,int(my)+90)
    if v!='F': continue
    t=Image.new('RGB',(380,140*1)); 
    for q,z in enumerate((a,c)): t.paste(Image.fromarray(sheet(z)).crop(bx),(q*190,0))
    ImageDraw.Draw(t).text((3,3),id+v,fill=(0,0,200)); H.append(t)
  Image.fromarray(im).save(f'{SAL}/h{id}.webp',quality=94,method=6,exact=True); print(id,hecho)
n=5; o=Image.new('RGB',(380*n,140*((len(H)+n-1)//n)))
for i,t in enumerate(H): o.paste(t,(i%n*380,i//n*140))
o.save('/tmp/mandi.png'); print(o.size)
