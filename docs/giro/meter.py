# mete una o más cabezas nuevas: pd2.py <build> <VN> <id>...
import json,shutil,sys,re
R='/home/claude/hero-stick/next/'; b,vn,ids=sys.argv[1],sys.argv[2],sys.argv[3:]; s=open(R+'index.html').read()
def ch(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,c)
J=json.load(open(R+'cab/fiel.json'))
for i in ids:
    J[i]['dib']=json.load(open(f'/home/claude/w/dib/{i}.json'))
    for l in 'dy': shutil.copy(f'/home/claude/w/dib/{l}{i}.webp',R+f'cab/{l}{i}.webp')
json.dump(J,open(R+'cab/fiel.json','w'),separators=(',',':'))
m=re.search(r"FI_D=new Set\(\[(.*?)\]\)",s); L=[x.strip("' ") for x in m[1].split(',')]; L+=[i for i in ids if i not in L]; s=s.replace(m[0],"FI_D=new Set(["+','.join(f"'{x}'" for x in L)+"])")
if "FI_DP=" not in s:   # pelo corto: sin capa de melena
    ch("\n// los datos (mallas y rasgos) van en un archivo aparte","\nconst FI_DP=new Set(['126m']);   // las que además llevan melena suelta en su propia capa (e)\n// los datos (mallas y rasgos) van en un archivo aparte")
    ch("FI_D.has(id)?['d'+id,'e'+id,'y'+id]:","FI_D.has(id)?['d'+id,...(FI_DP.has(id)?['e'+id]:[]),'y'+id]:")
    ch("o=new THREE.Mesh(fielW(id,'F'),fielMatD(id,'d')), c=new THREE.Mesh(fielW(id,'F',1),fielMatD(id,'e')), b=new THREE.Mesh(c.geometry,c.material); for(const x of [o,c,b]){","o=new THREE.Mesh(fielW(id,'F'),fielMatD(id,'d')), c=D.t?new THREE.Mesh(fielW(id,'F',1),fielMatD(id,'e')):null, b=c&&new THREE.Mesh(c.geometry,c.material); for(const x of c?[o,c,b]:[o]){")
    ch("  const pel=tras=>(r,s,cm,g,m)=>{ const U=m.uniforms, v=o.v; U.cA","  if(!c) return; const pel=tras=>(r,s,cm,g,m)=>{ const U=m.uniforms, v=o.v; U.cA")
v0=re.search(r"VER='(\d+)', VN='([\d.]+)'",s); s=s.replace(v0[0],f"VER='{b}', VN='{vn}'"); ch(f"PRUEBA {v0[2]} ({v0[1]})",f"PRUEBA {vn} ({b})"); s=re.sub(r"fiel\.json\?v=\d+",f"fiel.json?v={b}",s)
open(R+'index.html','w').write(s); open(R+'version.json','w').write('{"v":"%s"}'%b); print(L)
