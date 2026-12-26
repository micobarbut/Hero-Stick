// OkHero! · laboratorio de físicas. Solo existe en la versión de prueba (/next/): elige motor, perfil y parámetros, y dibuja lo que calcula.
import * as MOTOR from './motor.js?v=101';
const K='stickhero-fisicas', NOM={arcade:'Arcade',equilibrado:'Equilibrado',simulacion:'Simulación'};
const DESC={arcade:'Lo más parecido a la beta.',equilibrado:'Más física, mismo control: la bola gira y coge efecto.',simulacion:'Rueda más, frena más en el aire y perdona menos.'};
const REG=[['pot','Potencia del chut',.6,1.4,.01],['g','Gravedad (m/s²)',4,16,.1],['rod','Frenada al rodar (m/s²)',.3,5,.05],['aire','Resistencia del aire',0,.03,.0005],['eSuelo','Bote en la pista',0,.8,.01],['eBanda','Rebote en vallas (×)',.3,1.8,.01],['ePalo','Rebote en palos (×)',.3,1.5,.01],['eGk','Rebote en el portero (×)',.2,2.5,.05],['empuje','Impulso que da el portero (0 a 1)',0,1,.05],['eSt','Rebote en los sticks (×)',.2,2.5,.05],['eRed','Rebote en la red de fuera (×)',0,2,.05],['muSuelo','Agarre de la pista',0,1,.01],['muBanda','Agarre de la valla',0,1,.01],['efecto','Efecto lateral (rad/s)',0,160,1],['masa','Masa de la bola (kg)',.05,.5,.005]];
export async function montar(X){   // X: puerta al juego {THREE,scene,almacen,geo,pon,quita,ball,S,mode,partes,fallo}
  const {THREE:T,scene}=X; let cfg={motor:'jolt',perfil:'simulacion',gk:true,st:true,hz:120,datos:false,cuerpos:false,tray:false,imp:false,aj:{}}; try{ const g=JSON.parse(X.almacen.getItem(K)||'{}'); if(!(g.v>=100)){ delete g.motor; delete g.perfil; delete g.aj; } Object.assign(cfg,g,{v:101,datos:false,cuerpos:false,tray:false,imp:false});   // los dibujos de desarrollo nunca se quedan encendidos de un día para otro
     // la 0.2.8 estrena punto de partida: Jolt con Simulación
  }catch(e){}
  const guarda=()=>{ try{ X.almacen.setItem(K,JSON.stringify(cfg)); }catch(e){} };
  let J=null, M=null, aviso='', carga=0, cargando=null;
  async function enciende(){ if(M) return; if(cargando) return cargando; aviso='Cargando Jolt…'; pinta(); const t=performance.now();
    cargando=(async()=>{ try{ J=J||await MOTOR.cargar(); carga=performance.now()-t; if(cfg.motor!=='jolt') return; M=MOTOR.crear(J,X.geo,cfg.perfil,cfg.hz); M.ajusta(cfg.aj); M.gkJolt=cfg.gk; M.sticks=cfg.st; X.pon(M); aviso=''; }catch(e){ M=null; cfg.motor='original'; guarda(); aviso='Jolt no ha podido arrancar en este navegador ('+(e&&e.message||e)+'). Sigues con el motor original.'; } finally{ cargando=null; } dibujos(); pinta(); })(); return cargando; }
  function apaga(){ X.quita(); if(M){ M.destruye(); M=null; } J=null; dibujos(); }   // al soltar el módulo, el navegador recupera sus 128 MB
  function rehaz(){ if(!M) return; X.quita(); M.destruye(); M=MOTOR.crear(J,X.geo,cfg.perfil,cfg.hz); M.ajusta(cfg.aj); M.gkJolt=cfg.gk; M.sticks=cfg.st; X.pon(M); dibujos(); }
  X.fallo=e=>{ aviso='Jolt ha fallado ('+(e&&e.message||e)+'). El juego ha seguido con el motor original.'; try{ if(M) M.destruye(); }catch(q){} M=null; J=null; cfg.motor='original'; guarda(); dibujos(); };

  // ---------- panel ----------
  const st=document.createElement('style'); st.textContent=`#lab{position:fixed;inset:0;z-index:120;background:#1c1c1b;color:#efe8cb;overflow:auto;-webkit-overflow-scrolling:touch;display:none;font:500 15px/1.35 Kanit,sans-serif;padding:max(16px,env(safe-area-inset-top)) 16px calc(24px + env(safe-area-inset-bottom))}
#lab .c{max-width:460px;margin:0 auto}#lab h2{font:800 26px/1.1 Kanit,sans-serif;margin:0 0 4px}#lab h3{font:800 16px/1 Kanit,sans-serif;margin:22px 0 8px}#lab p{margin:0 0 8px;color:#c9c3aa}#lab .f{display:flex;gap:8px}#lab .f button{flex:1}
#lab button{font:800 15px/1 Kanit,sans-serif;color:#efe8cb;background:#383733;border:0;border-radius:14px;padding:14px 8px;min-height:46px}#lab button.on{background:#efe8cb;color:#1c1c1b}#lab button.ok{background:#f3701e;color:#1c1c1b;width:100%;margin-top:22px}
#lab label{display:grid;grid-template-columns:1fr auto;gap:2px 8px;margin:10px 0;font-size:14px}#lab input{grid-column:1/3;width:100%;accent-color:#f3701e;height:28px;margin:0}#lab output{font-weight:800}#lab .av{background:#d0391b;color:#fff;border-radius:12px;padding:10px 12px}
#labD{position:fixed;left:12px;top:calc(66px + env(safe-area-inset-top));z-index:98;pointer-events:none;font:500 11px/1.4 ui-monospace,Menlo,monospace;color:#efe8cb;background:rgba(20,20,20,.72);border-radius:8px;padding:5px 8px;white-space:pre;display:none}`; document.head.append(st);
  const P=document.createElement('div'); P.id='lab'; P.setAttribute('role','dialog'); P.setAttribute('aria-label','Laboratorio de físicas'); const D=document.createElement('div'); D.id='labD'; document.body.append(P,D);
  const fila=(n,op,v)=>`<div class="f" role="group">${op.map(([k,t])=>`<button data-${n}="${k}" class="${String(v)===String(k)?'on':''}" aria-pressed="${String(v)===String(k)}">${t}</button>`).join('')}</div>`;
  const val=(k)=>{ const p={...MOTOR.PERFILES[cfg.perfil],...cfg.aj}; return p[k]; }, corto=v=>String(+(+v).toFixed(4)).replace('.',',');
  function pinta(){ const y=P.scrollTop, on=cfg.motor==='jolt'; P.innerHTML=`<div class="c"><h2>Laboratorio de físicas</h2><p>Solo en la versión de prueba. Nada de esto llega a la beta ni al ranking.</p>${aviso?`<p class="av">${aviso.replace(/</g,'&lt;')}</p>`:''}
<h3>Motor</h3>${fila('motor',[['original','Original'],['jolt','Jolt']],cfg.motor)}
${on?`<h3>Perfil</h3>${fila('perfil',Object.entries(NOM),cfg.perfil)}<p style="margin-top:8px">${DESC[cfg.perfil]}</p><h3>Portero</h3>${fila('gk',[['true','Cuerpos de Jolt'],['false','Choque original']],cfg.gk)}${cfg.gk?`<h3>Sticks de los jugadores</h3>${fila('st',[['true','Tocan la bola'],['false','No la tocan']],cfg.st)}`:''}<h3>Pasos por segundo</h3>${fila('hz',[[60,'60 Hz'],[120,'120 Hz']],cfg.hz)}`:''}
<h3>Ver en la pista</h3><p>Dibujos para revisar los choques. Se apagan solos al volver a abrir el juego.</p><div class="f" style="flex-wrap:wrap">${[['datos','Datos'],['cuerpos','Colisionadores'],['tray','Trayectorias'],['imp','Impactos']].map(([k,t])=>`<button data-ver="${k}" class="${cfg[k]?'on':''}" aria-pressed="${!!cfg[k]}" style="flex:1 1 40%">${t}</button>`).join('')}</div>
${on?`<h3>Ajustes</h3>${REG.map(([k,t,a,b,s])=>`<label>${t}<output>${corto(val(k))}</output><input type="range" data-aj="${k}" min="${a}" max="${b}" step="${s}" value="${val(k)}"></label>`).join('')}<p>La masa no se nota: el portero pesa muchísimo más que la bola y no se aparta con el golpe.</p><button data-rest="1">Restablecer el perfil</button>`:''}
<button class="ok" data-fin="1">Volver al juego</button></div>`; P.scrollTop=y; }
  P.addEventListener('click',async e=>{ const b=e.target.closest('button'); if(!b) return; const d=b.dataset;
    if(d.fin){ P.style.display='none'; return; }
    if(d.motor){ if(d.motor===cfg.motor) return; cfg.motor=d.motor; aviso=''; guarda(); if(d.motor==='jolt') await enciende(); else apaga(); }
    if(d.perfil){ cfg.perfil=d.perfil; cfg.aj={}; guarda(); rehaz(); }
    if(d.hz){ cfg.hz=+d.hz; guarda(); if(M) M.frecuencia(cfg.hz); }
    if(d.st){ cfg.st=d.st==='true'; guarda(); if(M) M.sticks=cfg.st; }
    if(d.gk){ cfg.gk=d.gk==='true'; guarda(); if(M){ M.gkJolt=cfg.gk; if(!cfg.gk) M.retira(); } }
    if(d.ver){ cfg[d.ver]=!cfg[d.ver]; guarda(); dibujos(); }
    if(d.rest){ cfg.aj={}; guarda(); rehaz(); } pinta(); });
  P.addEventListener('input',e=>{ const k=e.target.dataset.aj; if(!k) return; cfg.aj[k]=+e.target.value; e.target.previousElementSibling.textContent=corto(e.target.value); if(M) M.ajusta({[k]:+e.target.value}); guarda(); });

  // ---------- dibujos ----------
  const G=new T.Group(); G.visible=false; scene.add(G); const COL={1:'#8aa7b2',2:'#41647a',3:'#f3701e',4:'#c09a48',5:'#8aa7b2',6:'#c09a48'}; let fijo=null;
  const cerca=m=>{ m.onBeforeCompile=s=>{ s.vertexShader=s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\n mvPosition.xyz*=1.-min(.5,.25/length(mvPosition.xyz)); gl_Position=projectionMatrix*mvPosition;'); }; return m; };   // los jugadores tapan lo que queda detrás
  const linea=(n,c)=>{ const g=new T.BufferGeometry(); g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3)); g.setDrawRange(0,0); const l=new T.Line(g,cerca(new T.LineBasicMaterial({color:c,transparent:true}))); l.frustumCulled=false; l.renderOrder=9; l.n=0; G.add(l); return l; };
  const prev=linea(260,'#ffcf55'), real=linea(900,'#2fd0c8'), por=new T.LineSegments(new T.BufferGeometry(),cerca(new T.LineBasicMaterial({color:'#d0391b',transparent:true}))); por.frustumCulled=false; por.renderOrder=9; por.geometry.setAttribute('position',new T.BufferAttribute(new Float32Array(32*48*3),3)); G.add(por);
  const fl=Array.from({length:6},()=>{ const a=new T.ArrowHelper(new T.Vector3(0,1,0),new T.Vector3(),.5,'#ff5fa2',.12,.08); a.visible=false; cerca(a.line.material); cerca(a.cone.material); a.renderOrder=10; G.add(a); return a; });
  const mete=(l,x,y,z)=>{ const p=l.geometry.attributes.position; if(l.n>=p.count) return; p.setXYZ(l.n++,x,y,z); p.needsUpdate=true; l.geometry.setDrawRange(0,l.n); };
  function dibujos(){ if(fijo){ G.remove(fijo); fijo.traverse(o=>{ if(o.geometry) o.geometry.dispose(); if(o.material) o.material.dispose(); }); fijo=null; }
    if(cfg.cuerpos&&M){ fijo=new T.Group(); for(const f of M.formas){ if(f.k===1) continue; let g; if(f.t==='caja'){ const h=Math.min(f.m[1],.9); g=new T.EdgesGeometry(new T.BoxGeometry(f.m[0]*2,h*2,f.m[2]*2)); if(f.g) g.rotateY(f.g); g.translate(f.c[0],f.c[1]-f.m[1]+h,f.c[2]); } else if(f.t==='tubo'){ const a=new T.Vector3(...f.a), b=new T.Vector3(...f.b), d=b.clone().sub(a), q=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),d.clone().normalize()); g=new T.EdgesGeometry(new T.CylinderGeometry(f.r,f.r,d.length(),8,1),20); g.applyMatrix4(new T.Matrix4().makeRotationFromQuaternion(q)); g.translate((a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2); } else { const v=[], n=f.p.length/2; if(n===4) for(const [i,j] of [[0,1],[4,5],[0,4],[1,5]]) v.push(...f.p[i],...f.p[j]); else for(let i=0;i<n;i++) v.push(...f.p[n+i],...f.p[n+(i+1)%n]); g=new T.BufferGeometry(); g.setAttribute('position',new T.Float32BufferAttribute(v,3)); } fijo.add(new T.LineSegments(g,cerca(new T.LineBasicMaterial({color:COL[f.k],transparent:true,opacity:.85})))); } fijo.renderOrder=8; G.add(fijo); }
    ver(); prev.visible=real.visible=!!cfg.tray; por.visible=!!cfg.cuerpos; for(const a of fl) if(!cfg.imp) a.visible=false; if(!cfg.datos) D.style.display='none'; }
  const ver=()=>{ G.visible=!!(X.S()&&X.S().lv&&X.mode()!=='menu')&&(cfg.cuerpos||cfg.tray||cfg.imp); };
  function portero(){ const p=por.geometry.attributes.position, L=X.partes(); let n=0; const pt=(x,y,z)=>{ if(n<p.count) p.setXYZ(n++,x,y,z); }; for(const [a,b,r] of L){ const A=new T.Vector3(a[0],a[2],a[1]), B=new T.Vector3(b[0],b[2],b[1]); for(const [u,w] of [[[1,0,0],[0,1,0]],[[0,0,1],[0,1,0]]]) for(let i=0;i<6;i++) for(const j of [i,i+1]){ const c=Math.cos(j/6*Math.PI*2)*r, s=Math.sin(j/6*Math.PI*2)*r, O=s>0?(A.y>B.y?A:B):(A.y>B.y?B:A); pt(O.x+u[0]*c+w[0]*s,O.y+u[1]*c+w[1]*s,O.z+u[2]*c+w[2]*s); } } p.needsUpdate=true; por.geometry.setDrawRange(0,n); }
  let fps=60, ut=0, ult=0, S0=null, vMax=0;
  const api={ abre(){ pinta(); P.style.display='block'; P.scrollTop=0; },
    chut(pts){ prev.n=real.n=0; vMax=0; prev.geometry.setDrawRange(0,0); real.geometry.setDrawRange(0,0); if(cfg.tray&&pts) for(const q of pts) mete(prev,q[0],q[2]+.06,q[1]); },
    quiere:()=>!!cfg.tray,
    fotograma(t,rdt){ if(rdt>0) fps+=(1/rdt-fps)*.05; const S=X.S(), b=S&&S.ball, mo=X.mode(); ver(); if(S!==S0){ S0=S; api.chut(null); for(const a of fl) a.visible=false; if(M) M.m.impactos.length=0; }
      if(b){ if(cfg.tray&&(mo==='play'||mo==='ended')) mete(real,b.x,b.z+.06,b.y); if(cfg.cuerpos&&S.gk&&S.gk.cur) portero(); if(cfg.imp&&M){ const I=M.m.impactos.slice(-6); fl.forEach((a,i)=>{ const q=I[i]; a.visible=!!q; if(q){ a.position.set(q.p[0],q.p[2]+.05,q.p[1]); const d=new T.Vector3(q.n[0],q.n[2],q.n[1]); if(d.lengthSq()>.01) a.setDirection(d.normalize()); a.setLength(.2+Math.min(1.4,q.v*.07),.12,.08); } }); } }
      if(cfg.datos) D.style.display=b&&mo!=='menu'?'block':'none'; if(cfg.datos&&t-ut>250){ ut=t; const v=b?Math.hypot(b.vx,b.vy,b.vz):0; vMax=Math.max(vMax,v); const e=M&&M.estado(), me=M&&M.memoria(), I=M&&M.m.ultimo, pos=!b?'-':mo==='run'||mo==='duel'?'en el stick':S.ctrl?'en el stick (libre)':b.inNet?'en la red':mo==='play'||mo==='ended'?'suelta':'-';
        D.textContent=`${M?'JOLT '+NOM[cfg.perfil]+' '+M.hz+' Hz':'ORIGINAL'}  ${fps.toFixed(0)} FPS\n`+(M?`física ${M.m.ms.toFixed(2)} ms · pico ${M.m.msMax.toFixed(1)}${M.m.msPred?' · predicción '+M.m.msPred.toFixed(1):''}\nmemoria ${(me.usada/1048576).toFixed(1)} de ${(me.total/1048576).toFixed(0)} MB\n`:'')+`bola ${(v*3.6).toFixed(0)} km/h · ${pos}`+(e&&(mo==='play'||mo==='ended')?`\ngiro ${(Math.hypot(e.wx,e.wy,e.wz)/6.283).toFixed(0)} vueltas/s`:'')+(I?`\núltimo: ${I.que}${I.v?' '+(I.v*3.6).toFixed(0)+' km/h':''} · devuelve ${(I.e*100).toFixed(0)} %`:''); } },
    get motor(){ return M; }, get carga(){ return carga; }, cfg };
  dibujos(); pinta(); if(cfg.motor==='jolt') enciende(); return api;
}
