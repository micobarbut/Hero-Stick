# siluetas por alturas del perfil y de la espalda de cada lámina, para girar de uno a otro como una superficie de verdad
import json,sys,numpy as np; from PIL import Image; from scipy.ndimage import maximum_filter1d,gaussian_filter1d
C='/home/claude/hero-stick/cab/'; J=json.load(open(C+'fiel.json')); O={}
def sil(im,cel,o,es):
    a=im[o[1]:o[1]+512,o[0]:o[0]+512]; R={}
    for j in range(512):
        q=np.where(a[j]>128)[0]
        if len(q): R[j]=((q[0]-256)/es+cel[0],(q[-1]+1-256)/es+cel[0])
    return R,lambda j:cel[1]-(j-256)/es
def fila(R,Y,ys):
    js=sorted(R); y=np.array([Y(j) for j in js]); l=np.array([R[j][0] for j in js]); r=np.array([R[j][1] for j in js]); k=np.argsort(y); y,l,r=y[k],l[k],r[k]
    L=np.interp(ys,y,l); D=np.interp(ys,y,r); p=(ys[1]-ys[0]); m=max(1,int(round(9/p)))*2+1
    L=-gaussian_filter1d(maximum_filter1d(-L,m),1.6); D=gaussian_filter1d(maximum_filter1d(D,m),1.6); return (L+D)/2,(D-L)/2+3
def hace(f,cel,es,ct=0):
    im=np.asarray(Image.open(C+f+'.webp').convert('RGBA'))[...,3]; S,ys_=sil(im,cel['S'],(0,512),es); B,yb=sil(im,cel['B'],(512,512),es)
    t=[ys_(min(S)),ys_(max(S)),yb(min(B)),yb(max(B))]; y1=max(t[0],t[2])+5; y0=min(t[1],t[3])-5; ys=np.linspace(y0,y1,57); a=fila(S,ys_,ys); b=fila(B,yb,ys)
    if ct: y1=max(t[0],t[2])+26; ys=np.linspace(y0,y1,57); a=fila(S,ys_,ys); b=fila(B,yb,ys)
    return [round(y0),round(y1),*([round(t[0]-5),round(t[2]-5)] if ct else []),*[int(round(v)) for r in zip(*a,*b) for v in r]]
for id,d in J.items():
    if d.get('h3'): continue
    d['ci']=hace('h'+id,d['cel'],1.6)
    if id.startswith('126'): d['ct']=hace('t'+id,d['tc'],1.05,1)
json.dump(J,open(sys.argv[1],'w'),separators=(',',':')); print(len(J),J['7n']['ci'][:14])
