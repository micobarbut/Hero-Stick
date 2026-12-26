// ---------- cuerpo del portero: huesos de largo fijo ----------
// De la postura pedida (S.gk.cur) a la que un cuerpo puede hacer. La usan el dibujo y los choques: la bola toca lo que se ve
const GKL={tr:.5,mu:.40,es:.47,br:.285,an:.275,gF:.125,gS:.09,ho:.212,hb:.062,desp:.24};
const _gk={k:null,c:null,o:null}, KGK=['H','N','KL','FL','KR','FR','Gs','Gf','B'];
function gkBase3(H,N,roll,o){ const y=o.up.copy(N).sub(H).normalize(), z=o.z.set(0,0,1).addScaledVector(y,-y.z).normalize(); o.x.crossVectors(y,z).applyAxisAngle(z,roll); return o; }
function gkFinal(c){ const nuevo=[]; for(const k of KGK) nuevo.push(c[k][0],c[k][1],c[k][2]); if(_gk.o&&_gk.k.every((v,i)=>v===nuevo[i])) return _gk.o;
  const v=k=>V3(c[k][0],c[k][1],c[k][2]), P={}; for(const k of KGK) P[k]=v(k); const {H,N}=P, H0=H.clone(), b={up:V3(0,1,0),z:V3(0,0,1),x:V3(1,0,0)}, G=GKL, d=V3(), Lp=G.mu+G.es; N.add(V3(-.02,-.105,.15)); const roll=P.roll=clamp((P.Gf.y-P.Gs.y)*.24,-.08,.17);
  const hom=s=>{ gkBase3(H,N,roll,b); return N.clone().addScaledVector(b.x,s*G.ho).addScaledVector(b.up,-G.hb); }, tronco=()=>{ d.copy(N).sub(H).normalize(); N.copy(H).addScaledVector(d,G.tr); }, tope=()=>{ d.copy(H).sub(H0); const l=d.length(); if(l>G.desp){ d.multiplyScalar(G.desp/l-1); H.add(d); N.add(d); } };
  const pier=[[1,P.KL,P.FL],[-1,P.KR,P.FR]], bra=[[1,P.Gf,(G.br+G.an+G.gF)*.985],[-1,P.Gs,(G.br+G.an+G.gS)*.985]], ar=pier.map(([,K,F])=>(1-s01(K.y,.09,.40))*s01(K.z-F.z,.12,.42));
  // de pie, si el muslo pedido es más corto que el de verdad, la cadera sube y se echa atrás hasta que cabe entero; tronco y manos van con ella
  { const L=pier.filter(([,,F])=>F.y<.16&&F.z<.3); if(L.length===2&&ar[0]+ar[1]<.02){ const m=h=>L.reduce((t,[s,K])=>t+Math.hypot(h.x+s*.1-K.x,h.y-K.y,h.z-K.z),0)/2; if(m(H)<G.mu-.01){ const q=.82*s01(H.y-(P.KL.y+P.KR.y)/2,-.16,-.02), r=-Math.sqrt(1-q*q), h=H.clone(); let x=0, y=.6; for(let n=0;n<14;n++){ const t=(x+y)/2; h.set(H.x,H.y+q*t,H.z+r*t); if(m(h)<G.mu) x=t; else y=t; } for(const v of [H,H0,N,P.Gs,P.Gf]){ v.y+=q*x; v.z+=r*x; } } } }
  let hk=0; tronco();
  for(let n=0;n<14;n++){ let hubo=0;
    for(const [s,h,R] of bra){ const a=hom(s); d.copy(h).sub(a); const l=d.length(), e=l-R; if(e>.001){ hubo=1; d.multiplyScalar(e/l); N.addScaledVector(d,.75); H.addScaledVector(d,.35); } }
    tronco();
    pier.forEach(([s,K,F],i)=>{ const a=H.clone(); a.x+=s*.1; d.copy(F).sub(a); let l=d.length(), e=l-Lp*.985; if(e>.001){ hubo=1; d.multiplyScalar(e/l); H.addScaledVector(d,.35); N.addScaledVector(d,.35); F.addScaledVector(d,-.5); }
      gkRod(a,K,F); if(ar[i]>.01){ const q=(K.y-.085)*ar[i]; if(Math.abs(q)>.004){ const v=clamp(hk-q*.35,-.07,.05)-hk; hk+=v; H.y+=v; N.y+=v; if(Math.abs(v)>.001) hubo=1; } } });
    tope(); if(!hubo) break; }
  tronco(); pier.forEach(([s,K,F])=>{ const a=H.clone(); a.x+=s*.1; d.copy(F).sub(a); const l=d.length(), m=Lp*.99; if(l>m) F.copy(a).addScaledVector(d,m/l); gkRod(a,K,F); });
  for(const [s,h,R] of bra){ const a=hom(s); d.copy(h).sub(a); const l=d.length(); if(l>R) h.copy(a).addScaledVector(d,R/l); }
  { d.copy(P.B).sub(P.Gs); const l=d.length(); if(l>.86) P.B.copy(P.Gs).addScaledVector(d,.86/l); }
  P.up=b.up.clone(); P.sF=hom(1); P.sS=hom(-1); _gk.k=nuevo; return _gk.o=P; }
// rodilla con fémur y espinilla de largo fijo, hacia donde apuntaba la rodilla pedida
function gkRod(a,K,F){ const u=F.clone().sub(a), l=u.length()||.001, A=GKL.mu, B=GKL.es; u.divideScalar(l); const m=clamp(l,.17,A+B-.002); if(m!==l) F.copy(a).addScaledVector(u,m); const x=(A*A-B*B+m*m)/(2*m), r=Math.sqrt(Math.max(0,A*A-x*x)), w=K.clone().sub(a); w.addScaledVector(u,-w.dot(u)); if(w.lengthSq()<1e-6) w.set(0,0,1).addScaledVector(u,-u.z); w.normalize(); K.copy(a).addScaledVector(u,x).addScaledVector(w,r); }
// los choques, de la misma postura que se dibuja
function gkPartes(){ const g=S.gk, c0=gkFinal(g.cur), of=g.of, c=of?{...c0}:c0; if(of) for(const q in of) c[q]=c0[q].clone().add(of[q]); const k=gkScale(), co=Math.cos(g.face), si=Math.sin(g.face), w=(x,y,z)=>[g.x+(g.mz*x*co+z*si)*k,g.y+(-g.mz*x*si+z*co)*k,y*k], v=a=>w(a.x,a.y,a.z), {H,N}=c, ni=figs.gk&&figs.gk.ni||1.4, hd=w(N.x+c.up.x*.13,N.y+c.up.y*.13+.05+.113*ni-.125,N.z+c.up.z*.13+.035), sd=c.B.clone().sub(c.Gs).normalize(), pala=m=>{ const q=c.B.clone().addScaledVector(sd,m); q.y=Math.max(.05,q.y+.02); return q; }, F=c.FL, D=c.FR;
  const P=[[v(c.KL),v(F),.115,MAT.guarda],[v(c.KR),v(D),.115,MAT.guarda],[w(H.x+.1,H.y,H.z),v(c.KL),.085,MAT.guarda],[w(H.x-.1,H.y,H.z),v(c.KR),.085,MAT.guarda],[w(F.x,.05,F.z-.1),w(F.x,.05,F.z+.12),.05,MAT.patin],[w(D.x,.05,D.z-.1),w(D.x,.05,D.z+.12),.05,MAT.patin],[w(H.x-.1,H.y,H.z),w(N.x-.1,N.y-.06,N.z),.15,MAT.peto],[w(H.x+.1,H.y,H.z),w(N.x+.1,N.y-.06,N.z),.15,MAT.peto],[v(c.sF),v(c.Gf),.06,MAT.peto],[v(c.sS),v(c.Gs),.06,MAT.peto],[hd,hd,.15,MAT.casco],[v(c.Gf),v(c.Gf),.16,MAT.guante],[v(c.Gs),v(c.Gs),.1,MAT.guanteS],[v(c.Gs),v(c.B),.03,MAT.stick],[v(pala(-.14)),v(pala(.17)),.045,MAT.stick]]; for(const q of P) q[2]*=k; return P; }
// la rodilla no cambia de lado de golpe, y la mano se aparta del casco o de las guardas poco a poco
function gkRodilla(l,a,K,F){ const u=F.clone().sub(a).normalize(), w=K.clone().sub(a); w.addScaledVector(u,-w.dot(u)); if(w.lengthSq()<1e-6) w.set(0,0,1); w.normalize(); if(l.w){ const o=l.w.clone().addScaledVector(u,-l.w.dot(u)); if(o.lengthSq()>1e-4){ o.normalize(); const an=o.angleTo(w), m=.22; if(an>m){ const e=new THREE.Vector3().crossVectors(o,w); if(e.lengthSq()<1e-6) e.copy(u); e.normalize(); w.copy(o).applyAxisAngle(e,m); } } } l.w=w.clone(); K.copy(a).addScaledVector(u,.2).addScaledVector(w,.3); }
function gkMano(r,h,hd,sp,R){ const d=hd.clone().sub(h), o=r.dh||(r.dh=d.clone()), v=d.sub(o), l=v.length(); if(l>.035) v.multiplyScalar(.035/l); o.add(v); hd.copy(h).add(o); const w=hd.clone().sub(sp), m=w.length(); if(m>R) hd.copy(sp).addScaledVector(w,R/m); return hd; }
const PANTA={H:[-.05,.26,0],N:[-.24,.80,.02],KL:[.44,.32,.12],FL:[.90,.32,.05],KR:[.24,.12,.16],FR:[.70,.115,.09],Gs:[-.4,.15,.36],Gf:[.36,.72,.38],B:[.33,.03,.42]};   // pierna sobre pierna, estiradas lo que dan
// brazos y piernas de largo real cubren menos portería: lo compensa saliendo un poco más, reaccionando antes y moviendo antes las manos
const GKC={sale:.16,ref:.68,mano:1.3};
// tope de giro por fotograma: el muslo y la espinilla no saltan de un lado a otro ni al cambiar de postura en pleno vuelo
function gkFreno(l,a,K,F){ const gira=(o,d)=>{ const an=o.angleTo(d), m=.33; if(an<=m) return d; const e=new THREE.Vector3().crossVectors(o,d); if(e.lengthSq()<1e-6) e.set(0,0,1); return o.clone().applyAxisAngle(e.normalize(),m); }; let m=K.clone().sub(a).normalize(), s=F.clone().sub(K).normalize(); if(l.fr&&l.fr.S===S){ m=gira(l.fr.m,m); s=gira(l.fr.s,s); K.copy(a).addScaledVector(m,GKL.mu); F.copy(K).addScaledVector(s,GKL.es); } l.fr={S,m:m.clone(),s:s.clone()}; }
