from base import *
for e in ED:
    o=[]
    for i in IDS:
        im=lam(f'{i}{e}'); s=560/max(im.shape); a=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,0,560-a.shape[0],0,560-a.shape[1],cv2.BORDER_CONSTANT); cv2.putText(a,f'{i}{e}',(5,550),0,.8,(0,255,255),2); o.append(a)
    cv2.imwrite(f'/tmp/L{e}.png',np.vstack([np.hstack(o[:5]),np.hstack(o[5:])])[:, :])
