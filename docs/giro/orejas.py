# dónde está la oreja en el perfil y en la espalda de cada lámina, en grados sobre su cilindro: python3 orejas.py entrada salida
import json,sys,numpy as np; from PIL import Image
C='/home/claude/hero-stick/next/cab/'; J=json.load(open(sys.argv[1]))
for id,d in J.items():
    if 'ci' not in d: continue
    im=np.asarray(Image.open(C+'h'+id+'.webp').convert('RGBA')).astype(float); D=d['ci']; y0,y1=D[:2]; R=np.array(D[2:]).reshape(-1,4); ys=np.linspace(y0,y1,len(R)); q=[np.interp(-2,ys,R[:,k]) for k in range(4)]
    cx=d['cel']['S'][0]; r,g,b=im[180,0:1,0:3][0]*0
    def piel(c): 
        a=im[c[1]:c[1]+512,c[0]:c[0]+512]; r,g,b=a[...,0],a[...,1],a[...,2]; return a,(a[...,3]>135)&(r>195)&(r-b>45)&(r-b<150)&(g>130)&(g<225)
    # color de la piel: la mejilla del perfil, junto a la boca
    a,_=piel((0,512)); bo=d['bo']['S']; e=lambda x,y,v:(int((x-d['cel'][v][0])*1.6+256),int((d['cel'][v][1]-y)*1.6+256)); mx,my=e(bo[0]-28,bo[1]+8,'S'); sk=np.median(a[my-6:my+6,mx-6:mx+6,:3].reshape(-1,3),0)
    def es(a): return (a[...,3]>135)&(np.abs(a[...,:3]-sk).max(-1)<26)
    f0,f1=e(0,16,'S')[1],e(0,-22,'S')[1]; S=es(im[512:,:512]); X=[np.where(S[j])[0].min() for j in range(f0,f1) if S[j].any()]; xs=(np.percentile(X,30)-256)/1.6+d['cel']['S'][0]+11 if X else None
    f0,f1=e(0,14,'B')[1],e(0,-30,'B')[1]; B=es(im[512:,512:]); cb=int((q[2]-d['cel']['B'][0])*1.6+256); X=[np.median(np.where(B[j,cb+40:])[0])+cb+40 for j in range(f0,f1) if B[j,cb+40:].sum()>3]; xb=(np.median(X)-256)/1.6+d['cel']['B'][0] if len(X)>8 else None
    an=lambda x,c,h: float(np.degrees(np.arcsin(np.clip((c-x)/h,-.98,.98))))
    eS=np.clip(an(xs,q[0],q[1]),-40,40) if xs is not None else 5; eB=np.clip(an(xb,q[2],q[3]),-80,-38) if xb is not None else -66
    d['ore']=[int(round(eS)),int(round(eB))]; print(id,d['ore'],'' if xb else 'sin oreja detrás',end=' | ')
json.dump(J,open(sys.argv[2],'w'),separators=(',',':'))
