import json
A=json.load(open('/tmp/aud7_actual.json'))['O'];B=json.load(open('/tmp/aud7_nuevo.json'))['O']
for k in sorted(B):
    if k.startswith('portero'): continue
    print(k)
    for q in B[k]:
        b=B[k][q]; a=A.get(k,{}).get(q)
        if a and (a['mal'] or b['mal']): print('   %-16s antes %5.1f%% p50 %s máx %.1f | ahora %5.2f%% p50 %s p95 %s máx %.1f %s'%(q,100*a['mal']/a['n'],a['p50'],a['max'],100*b['mal']/b['n'],b['p50'],b['p95'],b['max'],b['id']))
