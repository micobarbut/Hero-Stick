// las ruedas solo ruedan hacia delante o hacia atrás: el pie apoyado gira hacia donde se mueve, y la cadera le acompaña
function rueda(f,p,hq){ const W=f.pw||(f.pw=[{},{}]), ry=f.root.rotation.y, c=Math.cos(ry), s=Math.sin(ry), mz=f.root.scale.x<0?-1:1, sc=Math.abs(f.root.scale.y)||1; if(!f.yw){ f.yw=p.F.map(x=>x[3]); f.pel=0; }
  const giroP=new THREE.Euler().setFromQuaternion(hq,'YXZ').y; let sum=0, sw=0;
  f.legs.forEach((l,i)=>{ const F=p.F[i], w=W[i], x0=F[0]*sc*mz, z0=F[2]*sc, ox=f.rig.position.x*sc*mz, oz=f.rig.position.z*sc, X=f.root.position.x+(x0+ox)*c+(z0+oz)*s, Z=f.root.position.z-(x0+ox)*s+(z0+oz)*c, dt=f.t-(w.t===undefined?-9:w.t);
    if(dt<1e-5&&dt>-1e-5) return; let ob=F[3], pe=0; if(dt>0&&dt<.09){ const vx=(X-w.x)/dt, vz=(Z-w.z)/dt, v=Math.hypot(vx,vz); if(v<17){ const a=1-Math.exp(-dt*60); w.vx=(w.vx||0)+(vx-(w.vx||0))*a; w.vz=(w.vz||0)+(vz-(w.vz||0))*a; } const lx=(w.vx*c-w.vz*s)*mz, lz=w.vx*s+w.vz*c, V=Math.hypot(lx,lz); let g=Math.atan2(lx,lz); if(g>Math.PI/2) g-=Math.PI; else if(g<-Math.PI/2) g+=Math.PI; pe=s01(V,.35,1.3)*(1-s01(F[1],.02,.07))*(1-s01(Math.abs(F[4]),.35,.6)); ob=F[3]+(g-F[3])*pe; sum+=g*pe; sw+=pe; }
    else if(dt>.09||dt<0){ w.vx=w.vz=0; f.yw[i]=F[3]; }
    w.t=f.t; w.x=X; w.z=Z; const rel=clamp(ob-giroP,l.s>0?-LIM.pieDentro:-LIM.pieFuera,l.s>0?LIM.pieFuera:LIM.pieDentro), m=(9+17*pe)*Math.min(Math.max(dt,0),.05); f.yw[i]+=clamp(giroP+rel-f.yw[i],-m,m); f.dtp=dt; w.er=pe>.2?Math.abs(ob-f.yw[i]):0; });
  // un cambio de rumbo se hace como en la pista: se descarga un pie, gira en el aire y vuelve a apoyar; luego el otro
  const al=f.alz||(f.alz=[0,0]), dt=clamp(f.dtp||0,0,.05); if(dt>0){ const k=W[0].er>W[1].er?0:1, otro=al[1-k]>.012||p.F[1-k][1]>.03; for(const i of [0,1]){ const q=i===k&&W[i].er>.24&&!otro?.034:0; al[i]+=clamp(q-al[i],-.55*dt,1.3*dt); } }
  if(f.dtp>0&&f.dtp<.09){ const o=sw>.05?clamp(sum/sw*.62,-.60,.60)*Math.min(1,sw):0; f.pel+=clamp(o-f.pel,-6*f.dtp,6*f.dtp); } }
