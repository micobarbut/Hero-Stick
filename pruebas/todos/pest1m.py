# portero 12 años, tres cuartos: quita el resto de pestaña al cerrar los ojos (tras suave.py todo)
import cv2,numpy as np; from PIL import Image
D='/home/claude/hero-stick/next/cab/'; f=230.4/500
g=np.asarray(Image.open('/home/claude/t/todos/out/g1m.webp').convert('RGBA')).copy(); X,Y=691,194
sub=g[:512,512:]; a=(sub[...,3]>200).astype(np.uint8); k=np.zeros((25,25),np.uint8); k[12:,6:19]=1
z=np.zeros_like(a); cv2.rectangle(z,(X-512+int(195*f),Y+int(50*f)),(X-512+int(400*f),Y+int(160*f)),1,-1)
b=cv2.dilate(a,k[::-1])*z; n=((b>0)&(a==0)); w=cv2.GaussianBlur(a.astype(np.float32),(0,0),9); c=cv2.GaussianBlur(sub[...,:3].astype(np.float32)*a[...,None],(0,0),9)/np.maximum(w,1e-5)[...,None]
sub[n,:3]=np.clip(c[n],0,255); sub[n,3]=255; Image.fromarray(g).save(D+'g1m.webp',quality=90,method=6)
s=np.asarray(Image.open(D+'s1m.webp').convert('RGBA')).copy(); m=np.zeros(s.shape[:2],np.uint8)
P=np.array([(258,84),(290,90),(388,113),(388,168),(330,150)],float)*f+[X,Y]; cv2.fillPoly(m,[P.astype(int)],1); s[(m>0)&(s[...,:3].min(-1)<130),3]=0
Image.fromarray(s).save(D+'s1m.webp',quality=88,method=6)

import json,re
J=D+'fiel.json'; j=json.load(open(J)); d=j['1m'] if '1m' in j else j['d']['1m']; S=float(re.search(r'FI_S=([\d.]+)',open('/home/claude/t/todos/fiel2.js').read())[1]); cx,cy=d['cel']['Q']
P=[(278,150),(340,118),(400,128),(470,143),(525,155),(520,240),(440,310),(380,315),(300,230)]
d['o2']={'Q':[[[round((X+x/3-256-512)/S+cx,1),round(cy-(Y+y/3-256)/S,1)] for x,y in P]]}; json.dump(j,open(J,'w'),separators=(',',':')); print(d['o2'],d['oj']['Q'])
