import re
s=open('/home/claude/t/p26/ver3.py').read()
s=s.replace("camera.position.set(w.x+.3,w.y,w.z+.62)","camera.position.set(w.x+__DX__,w.y,w.z+__DZ__)").replace("ks=[]\n","ks=[]\n",1)
s=s.replace("for cat,id in ((1,26),(5,26),(7,26)):","for cat,id,dx,dz in ((1,26,0,.72),(1,26,-.5,.5),(5,26,0,.72),(5,26,-.5,.5),(5,26,-.72,.05),(7,26,0,.72),(7,26,-.5,.5)):").replace("%(cat,id,x)","%(cat,id,x,dx,dz)").replace("w.x+__DX__","w.x+(%f)").replace("w.z+__DZ__","w.z+(%f)").replace("f'/tmp/x_{cat}_{x}.png'","f'/tmp/x_{cat}_{dx}_{x}.png'")
open('/home/claude/t/fiel/gestos_.py','w').write(s)
