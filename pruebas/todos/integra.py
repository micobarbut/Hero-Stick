# junta los datos de todas las cabezas en cab/fiel.json y copia los dibujos
import json,glob,os,shutil
D='/home/claude/t/todos/out/'; C='/home/claude/hero-stick/next/cab/'; J=json.load(open('/home/claude/t/fiel/fiel26.json')); 
for i in (1,7,14,4,9,11,107,3,8,10,5):
    for e in 'nmja':
        k=f'{i}{e}'; J[k]=json.load(open(D+k+'.json'))
        for p in 'hgt':
            if os.path.exists(D+p+k+'.webp'): shutil.copy(D+p+k+'.webp',C)
for k in [k for k in J if k.startswith('26')]: J[k]['ce']={} if k=='26n' else J[k]['ce']
json.dump(J,open(C+'fiel.json','w'),separators=(',',':')); print(len(J),os.path.getsize(C+'fiel.json'))
