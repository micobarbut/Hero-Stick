import json,sys
A={};B={}
for f in sys.argv[1:]:
    a,b=json.load(open(f+'.json'))
    for k,v in a.items():
        q=A.setdefault(k,{'n':0,'mal':0,'p':{}}); q['n']+=v['n']; q['mal']+=v['mal']
        for p,x in v['p'].items():
            if x[0]<q['p'].get(p,[0])[0]: q['p'][p]=x
    for k,v in b.items():
        if k not in B or v[0]>B[k][0]: B[k]=v
for k,v in sorted(A.items(),key=lambda x:-x[1]['mal']/x[1]['n']):
    L=sorted((x[0],p,x[1]) for p,x in v['p'].items() if x[0]<-.012)[:7]
    if L: print(k,f"{100*v['mal']/v['n']:.0f}%",' '.join(f'{p}{100*y:.1f}@{t:.1f}' for y,p,t in L))
print('--brazos')
for k,v in sorted(B.items()):
    if k.startswith('G+') and (v[0]>6 or v[2]>2.5): print(k,'giro%.0f@%d desp%.1f@%d n%d'%tuple(v))
Q={}
for f in sys.argv[1:]:
    a,_=json.load(open(f+'.json'))
    for k,v in a.get('zz',{}).get('pen',{}).items():
        q=Q.setdefault(k,[0,0,0]); q[0]+=v[0]; q[1]+=v[1]; q[2]=max(q[2],v[2])
print('choques',' '.join(f"{k}:{100*v[1]/v[0]:.0f}%/{100*v[2]:.0f}cm" for k,v in sorted(Q.items())))
