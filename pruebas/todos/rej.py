from base import *
from cola import ref
o=[]
T=int(sys.argv[1])
for a in sys.argv[2:]:
    id,v,u0,u1,v0,v1=a.split(','); u0,u1,v0,v1=map(float,(u0,u1,v0,v1)); im=lam(id); x0,y0,k=ref(id,v); s=T/(u1-u0); H=int((v1-v0)*s); M=np.float32([[s*k,0,(-x0*k-u0)*s],[0,s*k,(-y0*k+v1)*s]]); z=cv2.warpAffine(im,M,(T,H),flags=cv2.INTER_CUBIC); z=cv2.convertScaleAbs(z,alpha=1.5,beta=25)
    for g in range(int(u0)//10*10,int(u1)+1,10):
        p=int((g-u0)*s); c=(0,255,255) if g%50==0 else (120,200,60); cv2.line(z,(p,0),(p,H),c,1); (g%20==0) and cv2.putText(z,str(g),(p+2,10),0,.36,(255,255,255),1)
    for g in range(int(v0)//10*10,int(v1)+1,10):
        p=int((v1-g)*s); c=(0,255,255) if g%50==0 else (120,200,60); cv2.line(z,(0,p),(T,p),c,1); (g%20==0) and cv2.putText(z,str(g),(2,p-2),0,.36,(255,255,255),1)
    cv2.putText(z,id+v,(T-70,H-8),0,.7,(0,0,255),2); o.append(z)
n=4; cv2.imwrite('/tmp/rej.png',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
