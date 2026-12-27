from PIL import Image; import numpy as np
r=[]
for t,i in (('A','n'),('A','m'),('B','j'),('A','j'),('A','a')):
    f=lambda p:np.array(Image.open(p).convert('RGB').crop((100,612,256,790)).resize((390,445)))
    r.append(np.vstack([f(f'/home/claude/t/p26/{t}/c4/q5/q7{i}.webp'),f(f'/home/claude/hero-stick/cab/q7{i}.webp')]))
Image.fromarray(np.hstack(r)).save('oj.png')
