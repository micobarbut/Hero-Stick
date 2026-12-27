import cv2,sys,numpy as np
def reja(f,x0,y0,x1,y1,k,out,pts=()):
    im=cv2.imread(f)[y0:y1,x0:x1]; o=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    for x in range((x0+9)//10*10,x1,10): cv2.line(o,((x-x0)*k,0),((x-x0)*k,o.shape[0]),(255,255,255) if x%50 else (0,255,255),1); (x%50==0 or k>5 and x%20==0) and cv2.putText(o,str(x),((x-x0)*k+2,10),0,.38,(0,255,0),1)
    for y in range((y0+9)//10*10,y1,10): cv2.line(o,(0,(y-y0)*k),(o.shape[1],(y-y0)*k),(255,255,255) if y%50 else (0,255,255),1); (y%20==0) and cv2.putText(o,str(y),(1,(y-y0)*k-2),0,.38,(0,255,0),1)
    for x,y in pts: cv2.circle(o,(int((x-x0)*k),int((y-y0)*k)),4,(255,0,255),2)
    cv2.imwrite(out,o)
