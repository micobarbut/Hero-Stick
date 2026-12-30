# 26 con barba: resto de cuello bajo la barba. Melena de la 26: el relleno de la nuca acaba en arco, no en bloque
import numpy as np
from PIL import Image
from scipy import ndimage as N
def borra(c,ins,tinta=0):   # ins(x,y)->True lo que sobra; c celda RGBA
  K=4; al=np.asarray(Image.fromarray(c[...,3]).resize((2048,2048),Image.BILINEAR)); m=al>=128; yy,xx=np.mgrid[0:2048,0:2048]/4.; f=ins(xx,yy); m2=m&~f
  dd=(N.distance_transform_edt(m2)-N.distance_transform_edt(~m2))/K; nd=np.asarray(Image.fromarray(dd.astype(np.float32)).resize((512,512),Image.BOX)); cam=m!=m2
  near=np.asarray(Image.fromarray(((N.distance_transform_edt(~cam)/K<14)*255).astype(np.uint8)).resize((512,512)))>100
  c=c.copy(); c[...,3]=np.where(near,np.clip(128+12*nd,0,255),c[...,3]).astype(np.uint8)
  fd=N.distance_transform_edt(~f)/K; w=np.asarray(Image.fromarray(np.clip(3.6-fd,0,1).astype(np.float32)).resize((512,512),Image.BOX))[...,None]*(near[...,None]); 
  if tinta: c[...,:3]=(c[...,:3]*(1-w)+np.array([26,17,12])*w).astype(np.uint8)
  return c
A='/tmp/cabant/'; S='/tmp/cabnew/'
a=np.asarray(Image.open(A+'h26a.webp').convert('RGBA')).copy()
lin=lambda p,q:(lambda x,y:(y>p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0]))&(x>p[0]-28)&(x<q[0])&(y>p[1]-14))
a[0:512,512:]=borra(a[0:512,512:],lin((262,396),(346,429)),1); a[512:,0:512]=borra(a[512:,0:512],lin((296,404),(352,432)),1); Image.fromarray(a).save(S+'h26a.webp',quality=94,method=6,exact=True)
def ver(a):
  a=a.astype(float); t=np.clip((a[...,3]-128)/12*2+.5,0,1)[...,None]; return Image.fromarray((a[...,:3]*t+np.array([150,175,165])*(1-t)).astype(np.uint8))
o=Image.new('RGB',(2560,1024)); o.paste(ver(a[:512,512:]),(0,0)); o.paste(ver(a[512:,:512]),(512,0))
for i,id in enumerate(('126n','126m','12615j','126j','126a')):
  t=np.asarray(Image.open(A+f't{id}.webp').convert('RGBA')).copy()
  for v,ox in (('F',0),('Q',512)):
    c=t[0:512,ox:ox+512].copy(); s=c[...,3]>=128
    lo=np.array([ (np.where(s[:,x])[0][-1] if s[:,x].any() else 0) for x in range(512)]); best=(0,0,0); x=215
    while x<320:
      e=x
      while e<330 and abs(int(lo[e+1])-int(lo[e]))<=1: e+=1
      if e-x>best[0]: best=(e-x,x,e)
      x=e+1
    _,x0,x1=best; x0-=3; x1+=3; yb=max(lo[x0:x1]); h=44; print(id,v,x0,x1,yb)
    arco=lambda X,Y:(X>x0)&(X<x1)&(Y>yb+3-h*np.power(np.clip(np.sin(np.pi*np.clip((X-x0)/(x1-x0),0,1)),0,1),.55))&(Y<yb+8)
    c=borra(c,arco,1); t[0:512,ox:ox+512]=c; o.paste(ver(c),(i*512,512 if v=='Q' else 0))
  Image.fromarray(t).save(S+f't{id}.webp',quality=94,method=6,exact=True)
o.save('/tmp/s.png')
