// ---------- caídas con cuerpo articulado (Jolt). CAI lo pone el laboratorio; sin él, la caída es la animación de siempre ----------
let CAI=null; const caiFalla=e=>{ console.warn('caídas:',e); try{ CAI&&CAI.limpia(); }catch(q){} CAI=null; };
// después de colocar la postura dibujada: si está cayendo, manda la física
function caeFisico(f){ const o=f.caeO; f.caeO=null; if(!o||!CAI||!f.bio) return; try{
  const sigue=b=>{ f.root.updateMatrixWorld(true); const P=f.root.position, a=f.hip.getWorldPosition(V3(0,0,0)), x=b.x-a.x, z=b.z-a.z; P.x+=x; P.z+=z; const q=f.tb&&f.tb.o===o?f.tb:null; if(q){ q.x+=x; q.z+=z; } else if(o.per){ o.per.x+=x; o.per.y+=z; f.lx+=x; f.ly+=z; } };
  if(!o.rag&&o.b0){ if(o.t<1.9) sigue(o.b0); return; }   // se levanta donde ha quedado, sin resbalar
  if(!o.rag){ if(o.hecho||o.t>.30) return; o.hecho=1; const fr=V3(0,0,1).applyQuaternion(f.torso.quaternion).applyQuaternion(f.root.quaternion), x=fr.x*1, z=fr.z, n=hyp(x,z)||1, vx=o.vx===undefined?(f.tb?f.tb.vx:0):o.vx, vz=o.vy===undefined?(f.tb?f.tb.vz:0):o.vy, v=hyp(vx,vz)||1, a=o.k==='bruces'?1:o.k==='culo'?-1:.0, dx=x/n*a+vx/v*.8, dz=z/n*a+vz/v*.8, d=hyp(dx,dz)||1, w=2.7/Math.sqrt(Math.max(.5,S.lv.sc||1)); f.root.updateMatrixWorld(true); const p=f.hip.getWorldPosition(V3(0,0,0));
    CAI.empieza(f,o,{x:p.x,z:p.z,vx:vx*.75,vz:vz*.75,giro:V3(dz/d*w,0,-dx/d*w)}); f.enC=1; }
  const G=o.rag; f.enC=o.t>.6&&o.t<1.1?2:1; if(o.t>.74&&!o.queda){ o.queda=1; const c=CAI.comoQueda(G); o.k=c.k; }
  if(o.t<CAI.TIEMPOS.sube) sigue(CAI.pelvis(G)); else if(o.b0) sigue(o.b0); else { o.b0=CAI.pelvis(G); const y=f.root.rotation.y, r=f.gR||0, w=V3(0,0,1).applyQuaternion(f.torso.getWorldQuaternion(new THREE.Quaternion())); f.gR=r+angDiff(CAI.comoQueda(G).mira,Math.atan2(w.x,w.z)); f.root.rotation.y=y+f.gR-r; sigue(o.b0); }
  if(!CAI.aplica(G,o.t)){ CAI.quita(G); f.enC=0; } pliegues(f); }catch(e){ f.enC=0; caiFalla(e); } }
function caeAvanza(dt){ if(!CAI||!CAI.vivos.size) return; const T=[]; for(const f of [...figs.team,...figs.riv,figs.gk]) if(f&&f.root.visible&&!f.enC){ const p=f.hip.getWorldPosition(V3(0,0,0)); T.push([p.x,p.z,Math.abs(f.root.scale.y)]); } try{ for(const G of [...CAI.vivos]) if(!figs.team.includes(G.f)&&!figs.riv.includes(G.f)) CAI.quita(G); CAI.avanza(dt,T); }catch(e){ caiFalla(e); } }
// con cuerpo articulado, todos se levantan igual que una persona: de donde estén, a una rodilla, y de ahí arriba
function levanta(P,f,o){ const t=o.t; f.ext=null; TREPA(P,f,1.03,.7); const U=HP.stand(); U.lean=.28; U.hy=.84; U.look=[.1,0]; mix(P,U,s01(t,1.50,1.92)); }
