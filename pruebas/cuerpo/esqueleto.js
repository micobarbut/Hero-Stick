// ---------- cuerpo nuevo (de momento, el jugador 7): esqueleto con pliegues, límites, patinaje y validador ----------
const BIO={on:true,ids:new Set([7]),n:0,viol:0,nan:0}; if(ENSAYO) try{ BIO.on=almacen.getItem('stickhero-cuerpo')!=='actual'; }catch(e){} else BIO.on=false;
// jerarquía anatómica: hueso -> padre
const PADRE={lumbar:'pelvis',torax:'lumbar',cuello:'torax',cabeza:'cuello',hombroI:'torax',codoI:'hombroI',munecaI:'codoI',hombroD:'torax',codoD:'hombroD',munecaD:'codoD',caderaI:'pelvis',rodillaI:'caderaI',tobilloI:'rodillaI',caderaD:'pelvis',rodillaD:'caderaD',tobilloD:'rodillaD'};
// en el pliegue, un hueso intermedio gira la mitad: la piel no se estrecha al doblar. Pareja de huesos -> hueso intermedio
const PLIEGUE=[[3,4,11],[5,6,12],[7,8,13],[9,10,14],[0,1,15]]; let DOBLA=false;
function dobla(W){ const m=new Map(); for(const [b,w] of W) if(w>.001) m.set(b,(m.get(b)||0)+w); for(const [a,b,h] of PLIEGUE){ const x=m.get(a)||0, y=m.get(b)||0, s=x+y; if(!x||!y) continue; const t=y/s; m.set(h,s*2*Math.min(t,1-t)); m.set(a,s*Math.max(0,1-2*t)); m.set(b,s*Math.max(0,2*t-1)); } return [...m].filter(x=>x[1]>.001).sort((x,y)=>y[1]-x[1]); }
const _qa=new THREE.Quaternion(), _qb=new THREE.Quaternion(), _qc=new THREE.Quaternion();
function pliegues(f){ const m=(h,a,b,pos,k)=>{ h.position.copy(pos); h.quaternion.copy(a.quaternion).slerp(b.quaternion,.5); const an=2*Math.acos(clamp(Math.abs(a.quaternion.dot(b.quaternion)),0,1)), e=1+k*Math.pow(Math.sin(an/2),2); h.scale.copy(a.scale).add(b.scale).multiplyScalar(.5); h.scale.x*=e; h.scale.z*=e; };
  f.legs.forEach((l,i)=>m(f.plg[i],l.th,l.sh,l.sh.position,.13)); f.arms.forEach((r,i)=>m(f.plg[2+i],r.ua,r.fa,r.fa.position,.13)); m(f.plg[4],f.hip,f.torso,f.torso.position,0); }
