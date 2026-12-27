// OkHero! · caídas con cuerpos articulados de Jolt (JoltPhysics.js 1.1.2). Un mundo aparte del de la bola.
// Solo hay cuerpo articulado mientras alguien cae: nace de la postura dibujada, lo mueve la física con motores que buscan la postura de la caída, y al levantarse vuelve la animación.
// Cada jugador que cae: pelvis, tronco, cabeza, 2 muslos, 2 espinillas con bota, 2 brazos, 2 antebrazos con guante y el stick, que sigue en su mano.
const SUELO=0, CUERPO=1, OTRO=2, PEL=0, TRO=1, CAB=2, MUS=3, ESP=5, BRA=7, ANT=9, STI=11, NB=12;
const PADRE=[-1,PEL,TRO,PEL,PEL,3,4,TRO,TRO,7,8,10];
const MASA=[11,21,5,8,8,5,5,2.4,2.4,1.9,1.9,.55];
const PALA=[[0,-.975,.01],[0,-1.0,.20]];   // la pala, en el espacio del stick
export const TIEMPOS={ sube:1.06, mezcla:.56 };

export function crearCaidas(J, T, G) {
  const { W, L, GX, GY, GD, CB, P1, P2 } = G, V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z), Q=()=>new T.Quaternion(), clamp=(v,a,b)=>Math.max(a,Math.min(b,v)), s01=(v,a,b)=>{ const t=clamp((v-a)/(b-a),0,1); return t*t*(3-2*t); };
  const libre0=J.JoltInterface.prototype.sGetFreeMemory();
  const filtro=new J.ObjectLayerPairFilterTable(3); filtro.EnableCollision(CUERPO,SUELO); filtro.EnableCollision(CUERPO,CUERPO); filtro.EnableCollision(CUERPO,OTRO);
  const b0=new J.BroadPhaseLayer(0), b1=new J.BroadPhaseLayer(1), bp=new J.BroadPhaseLayerInterfaceTable(3,2); bp.MapObjectToBroadPhaseLayer(SUELO,b0); bp.MapObjectToBroadPhaseLayer(CUERPO,b1); bp.MapObjectToBroadPhaseLayer(OTRO,b1); J.destroy(b0); J.destroy(b1);
  const aj=new J.JoltSettings(); aj.mMaxBodies=160; aj.mMaxBodyPairs=1024; aj.mMaxContactConstraints=512; aj.mObjectLayerPairFilter=filtro; aj.mBroadPhaseLayerInterface=bp; aj.mObjectVsBroadPhaseLayerFilter=new J.ObjectVsBroadPhaseLayerFilterTable(bp,2,filtro,3);
  const jolt=new J.JoltInterface(aj); J.destroy(aj); const ps=jolt.GetPhysicsSystem(), bi=ps.GetBodyInterface();
  const v1=new J.Vec3(0,0,0), v2=new J.Vec3(0,0,0), v3=new J.Vec3(0,0,0), r1=new J.RVec3(0,0,0), q1=new J.Quat(0,0,0,1);
  v1.Set(0,-9.81,0); ps.SetGravity(v1);
  { const s=new J.PhysicsSettings(); s.mAllowSleeping=false; s.mNumVelocitySteps=12; s.mNumPositionSteps=4; ps.SetPhysicsSettings(s); J.destroy(s); }
  const fijos=[], caja=(x0,x1,y0,y1,z0,z1,g=0)=>{ v1.Set((x1-x0)/2,(y1-y0)/2,(z1-z0)/2); r1.Set((x0+x1)/2,(y0+y1)/2,(z0+z1)/2); q1.Set(0,Math.sin(g/2),0,Math.cos(g/2)); const c=new J.BodyCreationSettings(new J.BoxShape(v1,.01),r1,q1,J.EMotionType_Static,SUELO); c.mFriction=.55; c.mRestitution=.12; const b=bi.CreateBody(c); J.destroy(c); bi.AddBody(b.GetID(),J.EActivation_DontActivate); fijos.push(b); };
  caja(-3,W+3,-1,0,-3,L+3); caja(-1,0,0,3,1,L+3); caja(W,W+1,0,3,1,L+3); caja(1,W-1,0,3,-1,0);
  for (const s of [-1,1]) for (let i=0;i<8;i++) { const a=(i+.5)*Math.PI/16, nx=s*Math.cos(a), nz=-Math.sin(a), cx=s<0?1:W-1, x=cx+nx*1.2, z=1+nz*1.2; caja(x-.13,x+.13,0,3,z-.2,z+.2,Math.atan2(nx,nz)+Math.PI/2); }
  caja(P1-.08,P2+.08,0,CB+.08,GY-GD,GY);   // la portería, maciza: nadie cae dentro
  // ---------- los que siguen de pie: columnas que se mueven con ellos ----------
  const otros=[]; let hz=120, h=1/hz, acc=0;
  const columna=i=>{ if (otros[i]) return otros[i]; r1.Set(0,-10-i*3,0); q1.Set(0,0,0,1); const c=new J.BodyCreationSettings(new J.CapsuleShape(.42,.17),r1,q1,J.EMotionType_Kinematic,OTRO); c.mFriction=.3; const b=bi.CreateBody(c); J.destroy(c); bi.AddBody(b.GetID(),J.EActivation_Activate); return otros[i]={b,lejos:true}; };

  // ---------- de la figura dibujada a los marcos de cada hueso (en metros de pista). El eje X de rodillas y codos es la bisagra ----------
  const M=new T.Matrix4(), base=(y,z)=>{ y.normalize(); z.addScaledVector(y,-z.dot(y)); if (z.lengthSq()<1e-6) z.set(1,0,0).addScaledVector(y,-y.x); z.normalize(); const x=V().crossVectors(y,z); return Q().setFromRotationMatrix(M.makeBasis(x,y,z)); };
  const pt=(o,x,y,z)=>V(x,y,z).applyMatrix4(o.matrixWorld), eje=(o,i)=>V().setFromMatrixColumn(o.matrixWorld,i).normalize();
  function marcos(f) { f.root.updateMatrixWorld(true); const R=[], pon=(a,b,z,k)=>({ a, b, q:base(a.clone().sub(b),z.clone()), k }), fr=eje(f.torso,2);
    R[PEL]={ a:pt(f.hip,0,.05,0), b:pt(f.hip,0,-.05,0), q:base(eje(f.hip,1),eje(f.hip,2)) }; R[TRO]={ a:pt(f.torso,0,.40,0), b:pt(f.torso,0,.0,0), q:base(eje(f.torso,1),fr.clone()) }; R[CAB]={ a:pt(f.head,0,.10,0), b:pt(f.head,0,-.08,0), q:base(eje(f.head,1),eje(f.head,2)) };
    f.legs.forEach((l,i)=>{ const H=pt(l.th,0,0,0), K=pt(l.sh,0,0,0), A=pt(l.ft,0,.17,-.012), d=K.clone().sub(H.clone().add(A).multiplyScalar(.5)), z=eje(l.ft,2), w=s01(d.length()/H.distanceTo(A),.05,.12); z.lerp(d.normalize(),w); R[MUS+i]=pon(H,K,z); R[ESP+i]=pon(K,A,z); R[ESP+i].pie=[pt(l.ft,0,.05,-.05),pt(l.ft,0,.05,.13)]; });
    f.arms.forEach((r,i)=>{ const S=pt(r.ua,0,0,0), E=pt(r.fa,0,0,0), Wr=pt(r.mn,0,-.235,.01), d=E.clone().sub(S.clone().add(Wr).multiplyScalar(.5)), z=fr.clone(), w=s01(d.length()/S.distanceTo(Wr),.05,.12); z.lerp(d.normalize().negate(),w); R[BRA+i]=pon(S,E,z); R[ANT+i]=pon(E,Wr,z); });
    R[STI]={ a:pt(f.stick,0,0,0), b:pt(f.stick,0,-1,0) }; R[STI].q=base(R[STI].a.clone().sub(R[STI].b),eje(f.stick,2)); R[STI].pala=[pt(f.stick,...PALA[0]),pt(f.stick,...PALA[1])]; return R; }
  const PIEZAS=f=>[[f.hip,PEL],[f.torso,TRO],[f.head,CAB],...f.nuca?[[f.nuca,CAB]]:[],...f.tail?[[f.tail,CAB]]:[],...f.legs.flatMap((l,i)=>[[l.th,MUS+i],[l.sh,ESP+i],[l.ft,ESP+i]]),...f.arms.flatMap((r,i)=>[[r.ua,BRA+i],[r.fa,ANT+i],[r.mn,ANT+i]]),[f.stick,STI]];
  const LIM={ rodilla:2.45, codo:2.45, cadera:1.12, hombro:1.75, espalda:.62, cuello:.75 };
  const segD=(p,q,a,b)=>{ let m=9; for (let i=0;i<=4;i++) for (let j=0;j<=4;j++) m=Math.min(m,p.clone().lerp(q,i/4).distanceTo(a.clone().lerp(b,j/4))); return m; };
  const vivos=new Set(); let grupo=1; const m={ ms:0, vivos:0, total:0, peor:0 };

  function empieza(f, o, info) {
    const R=marcos(f), k=Math.abs(f.root.scale.y)||1, rag={ f, o, k, R0:R, cuerpos:[], juntas:[], prev:[], piezas:[], fase:0 }, mk=k*k*k*.92+.08;
    const tabla=new J.GroupFilterTable(NB), RAD=[.12,.13,.115,.075,.075,.055,.055,.047,.047,.045,.045,.018].map(r=>r*k), si=new Set(['3-4','5-6','1-9','1-10','0-9','0-10','3-9','4-10','2-9','2-10','2-5','2-6','1-11','2-11'].filter(s=>{ const [a,b]=s.split('-').map(Number); return segD(R[a].a,R[a].b,R[b].a,R[b].b)>RAD[a]+RAD[b]+.01*k; }));
    for (let a=0;a<NB;a++) for (let b=a+1;b<NB;b++) if (!si.has(a+'-'+b)) tabla.DisableCollision(a,b); const g=grupo++;
    const giro=info.giro, piv=V(info.x,0,info.z);
    for (let i=0;i<NB;i++) { const S=R[i], c=S.a.clone().add(S.b).multiplyScalar(.5), l=S.a.distanceTo(S.b); let forma, com=c;
      if (i===TRO) { v1.Set(.150*k,Math.max(.10,l/2+.02*k),.098*k); forma=new J.BoxShape(v1,.06*k); } else if (i===PEL) { v1.Set(.135*k,.095*k,.10*k); forma=new J.BoxShape(v1,.07*k); } else if (i===CAB) forma=new J.SphereShape(.125*k*Math.max(1,f.head.scale.x*.9));
      else if (i===ESP||i===ESP+1) { const s=new J.StaticCompoundShapeSettings(), iq=S.q.clone().invert(), p=S.pie[0].clone().add(S.pie[1]).multiplyScalar(.5).sub(c).applyQuaternion(iq), z=S.pie[1].clone().sub(S.pie[0]).normalize().applyQuaternion(iq), y=V(0,1,0).addScaledVector(z,-z.y).normalize(), qb=Q().setFromRotationMatrix(M.makeBasis(V().crossVectors(y,z),y,z));
        v1.Set(0,0,0); q1.Set(0,0,0,1); s.AddShapeShape(v1,q1,new J.CapsuleShape(l/2,.055*k),0); v1.Set(p.x,p.y,p.z); q1.Set(qb.x,qb.y,qb.z,qb.w); v2.Set(.047*k,.05*k,.135*k); s.AddShapeShape(v1,q1,new J.BoxShape(v2,.02*k),1); const res=s.Create(); if (res.HasError()) throw new Error('bota'); forma=res.Get(); forma.AddRef(); res.Clear(); J.destroy(s); rag.suelta=(rag.suelta||[]).concat(forma); }
      else if (i===STI) { const s=new J.StaticCompoundShapeSettings(), iq=S.q.clone().invert(), [e,g]=S.pala.map(p=>p.clone().sub(c).applyQuaternion(iq)), z=g.clone().sub(e), n=z.length(), qb=Q().setFromUnitVectors(V(0,1,0),z.normalize()), p=e.add(g).multiplyScalar(.5); v1.Set(0,0,0); q1.Set(0,0,0,1); s.AddShapeShape(v1,q1,new J.CapsuleShape(l/2,RAD[i]),0); v1.Set(p.x,p.y,p.z); q1.Set(qb.x,qb.y,qb.z,qb.w); s.AddShapeShape(v1,q1,new J.CapsuleShape(n/2,.026*k),1); const res=s.Create(); if (res.HasError()) throw new Error('pala'); forma=res.Get(); forma.AddRef(); res.Clear(); J.destroy(s); rag.suelta=(rag.suelta||[]).concat(forma); }
      else forma=new J.CapsuleShape(Math.max(.02,l/2),RAD[i]);
      r1.Set(c.x,c.y,c.z); q1.Set(S.q.x,S.q.y,S.q.z,S.q.w); const cs=new J.BodyCreationSettings(forma,r1,q1,J.EMotionType_Dynamic,CUERPO); cs.mOverrideMassProperties=J.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass=MASA[i]*mk; cs.mFriction=i===ESP||i===ESP+1?.10:i===STI?.25:.55; cs.mRestitution=.06; cs.mLinearDamping=.10; cs.mAngularDamping=.9; cs.mAllowSleeping=false; cs.mMaxLinearVelocity=14; cs.mMaxAngularVelocity=16; cs.mInertiaMultiplier=1.6;
      cs.mCollisionGroup.SetGroupFilter(tabla); cs.mCollisionGroup.SetGroupID(g); cs.mCollisionGroup.SetSubGroupID(i);
      const b=bi.CreateBody(cs); J.destroy(cs); bi.AddBody(b.GetID(),J.EActivation_Activate); rag.cuerpos.push(b);
      // empujón: velocidad de marcha y vuelco alrededor de los pies
      const d=c.clone().sub(piv), w=giro, vx=info.vx+w.y*d.z-w.z*d.y, vy=w.z*d.x-w.x*d.z, vz=info.vz+w.x*d.y-w.y*d.x; v1.Set(vx,vy,vz); v2.Set(w.x,w.y,w.z); bi.SetLinearAndAngularVelocity(b.GetID(),v1,v2); }
    const junta=(a,b,p,e1,e2,n1,n2,cono,t0,t1,par,fr)=>{ const s=new J.SwingTwistConstraintSettings(), A=R[a].q, B=R[b].q, u=x=>x.clone().normalize(), E1=u(e1).applyQuaternion(A), E2=u(e2).applyQuaternion(B), N1=u(n1).applyQuaternion(A), N2=u(n2).applyQuaternion(B); N1.addScaledVector(E1,-N1.dot(E1)).normalize(); N2.addScaledVector(E2,-N2.dot(E2)).normalize();
      s.mSpace=J.EConstraintSpace_WorldSpace; r1.Set(p.x,p.y,p.z); s.mPosition1=r1; s.mPosition2=r1; v1.Set(E1.x,E1.y,E1.z); s.mTwistAxis1=v1; v1.Set(N1.x,N1.y,N1.z); s.mPlaneAxis1=v1; v1.Set(E2.x,E2.y,E2.z); s.mTwistAxis2=v1; v1.Set(N2.x,N2.y,N2.z); s.mPlaneAxis2=v1;
      const c=Math.min(3.0,Math.max(cono,E1.angleTo(E2)+.03)); s.mNormalHalfConeAngle=c; s.mPlaneHalfConeAngle=c; s.mTwistMinAngle=t0; s.mTwistMaxAngle=t1; s.mMaxFrictionTorque=fr*mk;
      for (const w of [s.mSwingMotorSettings,s.mTwistMotorSettings]) { w.mSpringSettings.mFrequency=4.5; w.mSpringSettings.mDamping=1; w.mMinTorqueLimit=-par*mk; w.mMaxTorqueLimit=par*mk; }
      const x=J.castObject(s.Create(rag.cuerpos[a],rag.cuerpos[b]),J.SwingTwistConstraint); J.destroy(s); x.SetSwingMotorState(J.EMotorState_Position); x.SetTwistMotorState(J.EMotorState_Position); ps.AddConstraint(x); rag.juntas.push({ x, a, b, par:par*mk }); };
    const X=V(1,0,0), Y=V(0,1,0), Z=V(0,0,1), D=V(0,-1,0);
    junta(PEL,TRO,pt(f.torso,0,-.02,0),Y,Y,X,X,LIM.espalda,-.55,.55,130,4); junta(TRO,CAB,pt(f.head,0,-.10,-.01),Y,Y,X,X,LIM.cuello,-1,1,26,1.5);
    f.legs.forEach((l,i)=>{ const s=Math.sign(R[MUS+i].a.clone().sub(R[PEL].a).applyQuaternion(R[PEL].q.clone().invert()).x)||1; junta(PEL,MUS+i,R[MUS+i].a,V(s*.18,-.76,.64),D,X,X,LIM.cadera,-.9,.9,90,3); junta(MUS+i,ESP+i,R[ESP+i].a,X,X,Y,Y,.035,-.02,LIM.rodilla,60,2); });
    f.arms.forEach((r,i)=>{ const s=Math.sign(R[BRA+i].a.clone().sub(R[TRO].a).applyQuaternion(R[TRO].q.clone().invert()).x)||1; junta(TRO,BRA+i,R[BRA+i].a,V(s*.62,-.30,.72),D,X,X,LIM.hombro,-1.5,1.5,34,1.2); junta(BRA+i,ANT+i,R[ANT+i].a,X,X,Y,Y,.035,-LIM.codo,.02,22,.8); });
    rag.mano=f.arms.findIndex(r=>r.s<0); const ag=agarre(f.arms[rag.mano].mn,f.stick); junta(ANT+rag.mano,STI,ag.w.clone().applyMatrix4(f.rig.matrixWorld),D,D,X,X,.25,-.4,.4,14,.6); PADRE[STI]=ANT+rag.mano; rag.juntas[rag.juntas.length-1].fija=true;
    // cada pieza dibujada queda unida a su hueso tal como estaba
    for (const [p,i] of PIEZAS(f)) { const S=R[i], B=new T.Matrix4().compose(S.a.clone().add(S.b).multiplyScalar(.5),S.q,V(1,1,1)); rag.piezas.push({ p, i, off:B.invert().multiply(p.matrixWorld) }); }
    lee(rag); rag.prev=rag.act.map(x=>({ p:x.p.clone(), q:x.q.clone() })); vivos.add(rag); o.rag=rag; m.total++; return rag;
  }
  // por dónde tiene cogido el stick: punto de la palma y altura del mango (en el espacio de la figura)
  function agarre(mn, st, mp=mn.position, mq=mn.quaternion, sp=st.position, sq=st.quaternion) { const d=V(0,-1,0).applyQuaternion(sq), h=V(.015,-.245*mn.scale.y,.017).applyQuaternion(mq).add(mp), u=clamp(h.clone().sub(sp).dot(d),0,st.scale.y*.8), w=sp.clone().addScaledVector(d,u); return { u, w, l:w.clone().sub(mp).applyQuaternion(mq.clone().invert()) }; }
  function lee(rag) { rag.act=rag.cuerpos.map(b=>{ const p=b.GetPosition(), q=b.GetRotation(); return { p:V(p.GetX(),p.GetY(),p.GetZ()), q:new T.Quaternion(q.GetX(),q.GetY(),q.GetZ(),q.GetW()) }; }); }
  // los motores buscan la postura de la caída dibujada; en el golpe ceden y luego vuelven a tensarse
  function motores(rag, t) { const R=marcos(rag.f), fz=t<.10?.9:t<.42?.55:t<.62?.22:.22+.5*s01(t,.62,TIEMPOS.sube); for (const j of rag.juntas) { const f2=j.fija?1:fz; if (!j.fija) { const q=R[j.a].q.clone().invert().multiply(R[j.b].q); q1.Set(q.x,q.y,q.z,q.w); j.x.SetTargetOrientationBS(q1); } if (Math.abs((j.f||0)-f2)>.02) { j.f=f2; for (const w of [j.x.GetSwingMotorSettings(),j.x.GetTwistMotorSettings()]) { w.mMinTorqueLimit=-j.par*f2; w.mMaxTorqueLimit=j.par*f2; } } } return R; }
  function avanza(dt, deLado) { if (!vivos.size) { acc=0; return; } const t0=performance.now(); acc+=Math.min(dt,.05); let n=Math.floor(acc/h+1e-6); if (n>6) { n=6; acc=0; } else acc-=n*h;
    if (n) { let i=0; for (const [x,z,s,pt] of deLado) { const c=columna(i++); const y=.62*s; r1.Set(x,y,z); q1.Set(0,0,0,1); if (c.lejos||Math.hypot(c.x-x,c.z-z)>.4) bi.SetPositionAndRotation(c.b.GetID(),r1,q1,J.EActivation_Activate); else bi.MoveKinematic(c.b.GetID(),r1,q1,n*h); c.x=x; c.z=z; c.lejos=false; } for (;i<otros.length;i++) if (!otros[i].lejos) { otros[i].lejos=true; r1.Set(0,-10-i*3,0); bi.SetPosition(otros[i].b.GetID(),r1,J.EActivation_Activate); v1.Set(0,0,0); bi.SetLinearVelocity(otros[i].b.GetID(),v1); }
      for (let k=0;k<n;k++) { if (k===n-1) for (const r of vivos) lee(r), r.prev=r.act; jolt.Step(h,1); } for (const r of vivos) lee(r); }
    const q=performance.now()-t0; m.ms=m.ms*.9+q*.1; m.vivos=vivos.size; }
  // coloca las piezas dibujadas según los huesos. Al levantarse, de los huesos a la animación, giro a giro: los largos no cambian
  function aplica(rag, t) { const f=rag.f, k=clamp(acc/h,0,1), w=s01(t,TIEMPOS.sube,TIEMPOS.sube+TIEMPOS.mezcla); if (w<1) motores(rag,t); else marcos(f);
    if (w>=1) return false; const inv=new T.Matrix4().copy(f.rig.matrixWorld).invert(), B=rag.act.map((x,i)=>new T.Matrix4().compose(rag.prev[i].p.clone().lerp(x.p,k),rag.prev[i].q.clone().slerp(x.q,k),V(1,1,1))), L=new Map();
    for (const z of rag.piezas) { const X=inv.clone().multiply(B[z.i]).multiply(z.off), p=V(), q=Q(), s=V(); X.decompose(p,q,s); L.set(z.p,{ p, q, i:z.i }); }
    if (w>0) { const jer=[[f.hip,null],[f.torso,f.hip],[f.head,f.torso],[f.nuca,f.head],[f.tail,f.head],...f.legs.flatMap(l=>[[l.th,f.hip],[l.sh,l.th],[l.ft,l.sh]]),...f.arms.flatMap(r=>[[r.ua,f.torso],[r.fa,r.ua],[r.mn,r.fa]]),[f.stick,f.arms[rag.mano].mn]].filter(x=>x[0]&&L.has(x[0])), N=new Map(), iq=Q().setFromRotationMatrix(new T.Matrix4().extractRotation(f.rig.matrixWorld)).invert(); let alza;
      // giros relativos al hueso de arriba: cada articulación pasa por ángulos posibles y ninguna se separa
      // cada giro persigue al de la animación desde donde estaba: así nunca elige de pronto el otro camino
      const w0=rag.w||0, al=w0>=1?1:clamp((w-w0)/(1-w0),0,1), rel=rag.rel||(rag.rel=new Map()), sigue=(c,qF,qA)=>{ let q=rel.get(c); if (!q) rel.set(c,q=qF.clone()); return q.slerp(qA,al).clone(); }; rag.w=w;
      const PIE=V(0,.17,-.012), pies=new Set(f.legs.map(l=>l.ft)), punta=(c,p,q)=>pies.has(c)?PIE.clone().applyQuaternion(q).add(p):p.clone();
      for (const [c,p] of jer) { const F=L.get(c); let q, pos; if (!p) { q=sigue(c,F.q.clone(),c.quaternion); pos=F.p.clone().lerp(c.position,w); alza=V(0,1,0).applyQuaternion(iq); pos.addScaledVector(alza,(c.position.clone().sub(F.p).dot(alza))*(w*w-w)); }
        else { const Fp=L.get(p), n=N.get(p), iF=Fp.q.clone().invert(), iA=p.quaternion.clone().invert(), of=punta(c,F.p,F.q).sub(Fp.p).applyQuaternion(iF), oa=punta(c,c.position,c.quaternion).sub(p.position).applyQuaternion(iA); q=n.q.clone().multiply(sigue(c,iF.multiply(F.q),iA.multiply(c.quaternion))); const l=of.length()*(1-w)+oa.length()*w; of.lerp(oa,w); if (l>.05) of.setLength(l); pos=of.applyQuaternion(n.q).add(n.p); if (pies.has(c)) pos.sub(PIE.clone().applyQuaternion(q)); if (c===f.stick) { const a=agarre(p,c,Fp.p,Fp.q,F.p,F.q), b=agarre(p,c); pos=a.l.lerp(b.l,w).applyQuaternion(n.q).add(n.p).addScaledVector(V(0,1,0).applyQuaternion(q),a.u*(1-w)+b.u*w); } }
        N.set(c,{ p:pos, q }); }
      for (const [c] of jer) { const n=N.get(c); c.position.copy(n.p); c.quaternion.copy(n.q); }
      // mientras se incorpora, algo toca siempre la pista: ni flota ni se hunde
      { f.root.updateMatrixWorld(true); let y=9; const kk=rag.k; for (const l of f.legs) { for (const z of [-.05,.13]) y=Math.min(y,pt(l.ft,0,0,z).y); y=Math.min(y,pt(l.sh,0,0,0).y-.075*kk); } for (const a of f.arms) y=Math.min(y,pt(a.mn,0,-.24,0).y-.045*kk); y=Math.min(y,pt(f.hip,0,0,0).y-.11*kk,pt(f.torso,0,.3,0).y-.13*kk); const b=y<0?-y:-y*(1-w)*Math.min(1,w*4); if (Math.abs(b)>1e-4) { const d=V(0,b/kk,0).applyQuaternion(iq); for (const [c] of jer) c.position.add(d); } } }
    else for (const [c,x] of L) { c.position.copy(x.p); c.quaternion.copy(x.q); }
    asoma(f,rag);
    return true; }
  // el stick gira en la mano lo justo para que ni la pala ni el mango queden bajo la pista
  function asoma(f, rag) { const st=f.stick, mn=f.arms[rag.mano].mn; f.root.updateMatrixWorld(true); const g=agarre(mn,st).w.applyMatrix4(f.rig.matrixWorld), iq=Q().setFromRotationMatrix(new T.Matrix4().extractRotation(f.rig.matrixWorld)); if (g.y<.02) return;
    for (let n=0;n<4;n++) { let hubo=false; for (const p of [PALA[0],PALA[1],[0,0,0]]) { const P=pt(st,...p), l=P.clone().sub(g), n2=l.length(), y0=.022*rag.k; if (P.y>=y0-.002||n2<.05) continue; const e=Math.asin(clamp((y0-g.y)/n2,-1,1))-Math.asin(clamp(l.y/n2,-1,1)), eje=V().crossVectors(l,V(0,1,0)); if (eje.lengthSq()<1e-8) continue; hubo=true; eje.normalize(); const c=f.rig.worldToLocal(g.clone()), x=f.rig.worldToLocal(g.clone().add(eje)).sub(c).normalize(), sg=f.rig.matrixWorld.determinant()<0?-1:1, q=Q().setFromAxisAngle(x,e*sg); st.position.sub(c).applyQuaternion(q).add(c); st.quaternion.premultiply(q); st.updateMatrixWorld(true); } if (!hubo) break; } }
  const pelvis=rag=>rag.prev[PEL].p.clone().lerp(rag.act[PEL].p,clamp(acc/h,0,1));
  // cómo ha quedado: boca abajo, boca arriba o de lado, y hacia dónde apunta el cuerpo
  function comoQueda(rag) { const q=rag.act[TRO].q, fr=V(0,0,1).applyQuaternion(q), up=V(0,1,0).applyQuaternion(q), pies=rag.act[ESP].p.clone().add(rag.act[ESP+1].p).multiplyScalar(.5), d=rag.act[CAB].p.clone().sub(pies); const h=(x,z)=>Math.atan2(x,z), mira=fr.y>.35?h(-d.x,-d.z):fr.y<-.35?h(d.x,d.z):h(fr.x,fr.z); return { mira, k:fr.y<-.45&&up.y<.75?'bruces':fr.y>.1||up.y>.7?'culo':'lado', y:Math.atan2(d.x,d.z), fr, up }; }
  function dirDibujada(f) { const R=marcos(f), d=R[CAB].a.clone().sub(R[ESP].b.clone().add(R[ESP+1].b).multiplyScalar(.5)); return Math.atan2(d.x,d.z); }
  function quita(rag) { if (!vivos.delete(rag)) return; for (const j of rag.juntas) ps.RemoveConstraint(j.x); for (const b of rag.cuerpos) { const i=b.GetID(); bi.RemoveBody(i); bi.DestroyBody(i); } for (const s of rag.suelta||[]) s.Release(); rag.o.rag=null; rag.fin=true; }
  return { m, LIM, TIEMPOS, vivos, empieza, avanza, aplica, pelvis, comoQueda, dirDibujada, quita, limpia() { for (const r of [...vivos]) quita(r); acc=0; }, marcos,
    // medidas para las pruebas: ángulos de cada articulación y separación de los huesos
    mide(rag) { const R=rag.act, an=(a,b)=>{ const q=R[a].q.clone().invert().multiply(R[b].q), e=2*Math.atan2(q.x,q.w); return Math.atan2(Math.sin(e),Math.cos(e)); }; return { rod:[0,1].map(i=>an(MUS+i,ESP+i)), codo:[0,1].map(i=>-an(BRA+i,ANT+i)), y:Math.min(...R.map(x=>x.p.y)), v:Math.max(...rag.cuerpos.map(b=>b.GetLinearVelocity().Length())) }; },
    memoria:()=>libre0-J.JoltInterface.prototype.sGetFreeMemory(),
    destruye() { this.limpia(); for (const b of [...fijos,...otros.map(o=>o.b)]) { const i=b.GetID(); bi.RemoveBody(i); bi.DestroyBody(i); } J.destroy(jolt); for (const o of [v1,v2,v3,r1,q1]) J.destroy(o); } };
}
