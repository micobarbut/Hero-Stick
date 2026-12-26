// OkHero! · adaptador de físicas sobre JoltPhysics.js 1.1.2 (un solo hilo). Fase experimental: bola, pista, vallas, portería y portero.
// El juego no conoce Jolt: entrega su bola {x,y,z,vx,vy,vz,inNet} y recibe los mismos eventos que daba stepBall().
// Ejes: x juego = X, y juego = Z, z juego (altura del punto más bajo de la bola) = Y - BR. Metros, segundos y kilos.
export const VERSION = '1.1.2';
export const ARCHIVO = 'jolt-physics-1.1.2.wasm-compat.js';

// rod + rod2·v²: frenada rodando (m/s²) · aire·v²: resistencia del aire · eX: multiplicador del rebote de cada material
// directo: la pérdida lateral es la del motor original (sin fricción de Coulomb) · giro: parte de rodadura con la que sale el tiro
export const PERFILES = {
  arcade:      { masa:.155, g:9.8, rod:3,   rod2:.004, aire:.006,  aire3:false, eSuelo:.25, vSuelo:1.5, eBanda:1,    ePalo:1,    eRed:1, muSuelo:.35, muBanda:.3,  muPalo:.15, muRed:.6, directo:true,  giro:1,  efecto:0,  magnus:0,     pot:1, eGk:1,    empuje:0, holg:.006, eSt:1 },
  equilibrado: { masa:.155, g:9.8, rod:2.2, rod2:.004, aire:.009,  aire3:true,  eSuelo:.30, vSuelo:1.1, eBanda:1.08, ePalo:1.05, eRed:1, muSuelo:.30, muBanda:.28, muPalo:.15, muRed:.6, directo:false, giro:.7, efecto:45, magnus:.0015, pot:1, eGk:1.05, empuje:.7, holg:.010, eSt:1 },
  simulacion:  { masa:.155, g:9.81,rod:1.2, rod2:.004, aire:.0137, aire3:true,  eSuelo:.38, vSuelo:.8,  eBanda:1.15, ePalo:1.1,  eRed:1, muSuelo:.28, muBanda:.30, muPalo:.18, muRed:.6, directo:false, giro:.2, efecto:80, magnus:.0015, pot:1, eGk:1.1,  empuje:1, holg:.012, eSt:1.05 }
};
const SUELO=1, BANDA=2, PALO=3, RED=4, PROT=5, TECHO=6;
export const NOMBRE = { 1:'pista', 2:'valla', 3:'palo', 4:'red de fuera', 5:'red del público', 6:'techo de la portería' };
const VSTICK=6;    // tope de velocidad (m/s) que un stick de jugador pasa a la bola: las animaciones dan tirones que un brazo no da
const L_SUELO=0, L_BOLA=1, L_SOLIDO=2, L_BOLARED=3, L_PORTERO=4, L_BOLAPRED=5, NL=6;
const PIEZA=10;   // a partir de aquí, la clase de contacto es una pieza del portero

export async function cargar(base = new URL('.', import.meta.url).href) {
  const { default: init } = await import(base + ARCHIVO);
  return await init();
}

// G: geometría y materiales del juego {W,L,GX,GY,PW,GD,BR,CB,NET,TUBE,RCO,NP,P1,P2,MAT,rest,rebound,anchoP,fondoR}
export function crear(J, G, perfil, hz = 120) {
  const { W, L, GX, GY, PW, GD, BR, CB, NET, TUBE, RCO, NP, P1, P2, MAT, rest, rebound, anchoP, fondoR } = G;
  const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)), hyp=Math.hypot;
  const P = { ...PERFILES[perfil] || PERFILES.arcade }, libre0 = J.JoltInterface.prototype.sGetFreeMemory();

  // ---------- mundo ----------
  const filtro = new J.ObjectLayerPairFilterTable(NL);
  filtro.EnableCollision(L_BOLA, L_SUELO); filtro.EnableCollision(L_BOLA, L_SOLIDO); filtro.EnableCollision(L_BOLARED, L_SUELO);
  filtro.EnableCollision(L_BOLA, L_PORTERO); filtro.EnableCollision(L_BOLAPRED, L_SUELO); filtro.EnableCollision(L_BOLAPRED, L_SOLIDO);   // la predicción no ve al portero, como en el motor original
  const b0 = new J.BroadPhaseLayer(0), b1 = new J.BroadPhaseLayer(1), bp = new J.BroadPhaseLayerInterfaceTable(NL, 2);
  bp.MapObjectToBroadPhaseLayer(L_SUELO, b0); bp.MapObjectToBroadPhaseLayer(L_SOLIDO, b0); bp.MapObjectToBroadPhaseLayer(L_BOLA, b1); bp.MapObjectToBroadPhaseLayer(L_BOLARED, b1); bp.MapObjectToBroadPhaseLayer(L_PORTERO, b1); bp.MapObjectToBroadPhaseLayer(L_BOLAPRED, b1);
  J.destroy(b0); J.destroy(b1);
  const aj = new J.JoltSettings();
  aj.mMaxBodies = 256; aj.mMaxBodyPairs = 512; aj.mMaxContactConstraints = 256;
  aj.mObjectLayerPairFilter = filtro; aj.mBroadPhaseLayerInterface = bp; aj.mObjectVsBroadPhaseLayerFilter = new J.ObjectVsBroadPhaseLayerFilterTable(bp, 2, filtro, NL);
  const jolt = new J.JoltInterface(aj); J.destroy(aj);
  const ps = jolt.GetPhysicsSystem(), bi = ps.GetBodyInterface();
  const v1 = new J.Vec3(0,0,0), v2 = new J.Vec3(0,0,0), r1 = new J.RVec3(0,0,0), q0 = new J.Quat(0,0,0,1), q1 = new J.Quat(0,0,0,1);
  const grav = () => { v1.Set(0, -P.g, 0); ps.SetGravity(v1); }; grav();
  { const s = new J.PhysicsSettings(); s.mPenetrationSlop = .001; s.mSpeculativeContactDistance = .008; s.mMinVelocityForRestitution = .02; s.mLinearCastThreshold = .5; s.mLinearCastMaxPenetration = .1; s.mAllowSleeping = false; ps.SetPhysicsSettings(s); J.destroy(s); }

  // ---------- pista, vallas y portería ----------
  const fijos = [], formas = [];   // formas: para dibujar los colisionadores
  const pon = (forma, x, y, z, clase, capa, giro) => {
    r1.Set(x, y, z); if (giro) q1.Set(...giro); else q1.Set(0,0,0,1);
    const c = new J.BodyCreationSettings(forma, r1, q1, J.EMotionType_Static, capa); c.mUserData = clase; c.mFriction = .3; c.mRestitution = 0;
    const cuerpo = bi.CreateBody(c); J.destroy(c); bi.AddBody(cuerpo.GetID(), J.EActivation_DontActivate); fijos.push(cuerpo); return cuerpo; };
  const caja = (x0,x1,y0,y1,z0,z1,clase,capa=L_SOLIDO) => { v2.Set((x1-x0)/2,(y1-y0)/2,(z1-z0)/2); pon(new J.BoxShape(v2,.005), (x0+x1)/2,(y0+y1)/2,(z0+z1)/2, clase, capa); formas.push({ t:'caja', c:[(x0+x1)/2,(y0+y1)/2,(z0+z1)/2], m:[(x1-x0)/2,(y1-y0)/2,(z1-z0)/2], k:clase }); };
  const cajaGirada = (cx,cy,cz,hx,hy,hz,ang,clase) => { v2.Set(hx,hy,hz); pon(new J.BoxShape(v2,.005), cx,cy,cz, clase, L_SOLIDO, [0,Math.sin(ang/2),0,Math.cos(ang/2)]); formas.push({ t:'caja', c:[cx,cy,cz], m:[hx,hy,hz], g:ang, k:clase }); };
  const capsula = (a, b, r, clase) => {   // tubo entre dos puntos
    const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], l=hyp(...d), u=d.map(v=>v/l), w=1+u[1], n=hyp(u[2],-u[0],w)||1, g=w<1e-6?[1,0,0,0]:[u[2]/n,0,-u[0]/n,w/n];
    pon(new J.CapsuleShape(l/2, r), (a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2, clase, L_SOLIDO, g); formas.push({ t:'tubo', a, b, r, k:clase }); };
  const casco = (pts, clase) => { const s = new J.ConvexHullShapeSettings(); for (const p of pts) { v2.Set(...p); s.mPoints.push_back(v2); } s.mMaxConvexRadius = .005; const res = s.Create(); if (res.HasError()) throw new Error('casco convexo'); const f = res.Get(); f.AddRef(); res.Clear(); J.destroy(s); pon(f,0,0,0,clase,L_SOLIDO); f.Release(); formas.push({ t:'casco', p:pts, k:clase }); };
  const REM = 1.09, ALTO = 14;   // REM: remate del muro del fondo · por encima, la red del público a .18 m
  caja(-2,W+2,-1,0,-2,L+3,SUELO,L_SUELO);
  caja(-1,0,0,ALTO,1,L+3,BANDA); caja(W,W+1,0,ALTO,1,L+3,BANDA);
  caja(1,W-1,0,REM,-.6,0,BANDA); caja(1,W-1,REM,ALTO,-.8,-.18,PROT);
  const NA = 24, da = Math.PI/2/NA;
  for (const s of [-1,1]) for (let i=0;i<NA;i++) { const a=(i+.5)*da, nx=s*Math.cos(a), nz=-Math.sin(a), cx=s<0?1:W-1, ang=Math.atan2(nx,nz);
    const tramo=(R,g,h0,h1,k)=>cajaGirada(cx+nx*(R+g/2),(h0+h1)/2,1+nz*(R+g/2),R*Math.tan(da/2)+(h0?.01:0),(h1-h0)/2,g/2,ang,k);
    tramo(1,.35,0,REM,BANDA); tramo(1.18,.2,REM,ALTO,PROT); }
  { const zk=CB+TUBE-RCO, tubos=[[P1,0],[P1,zk]]; for (let i=1;i<=5;i++) { const a=i/5*Math.PI/2; tubos.push([P1+RCO-RCO*Math.cos(a),zk+RCO*Math.sin(a)]); }
    const otro=tubos.map(([x,y])=>[2*GX-x,y]).reverse(), T=[...tubos,...otro]; for (let i=0;i<T.length-1;i++) capsula([T[i][0],T[i][1],GY],[T[i+1][0],T[i+1][1],GY],TUBE,PALO); }
  { const A=PW/2+.05, B=GD+.05, N=20, C=[]; for (let i=0;i<=N;i++) { const a=i/N*Math.PI, c=Math.cos(a), s=Math.max(0,Math.sin(a)); C.push([GX+A*Math.sign(c)*Math.pow(Math.abs(c),2/NP),GY-B*Math.pow(s,2/NP)]); }
    const den=([x,z])=>[x+(GX-x)*.03,z+(GY-B*.4-z)*.03], H=CB+.05;
    for (let i=0;i<N;i++) { const p=[C[i],C[i+1],den(C[i]),den(C[i+1])]; casco([...p.map(([x,z])=>[x,0,z]),...p.map(([x,z])=>[x,H,z])],RED); }
    casco([...C.map(([x,z])=>[x,CB+.02,z]),...C.map(([x,z])=>[x,H,z])],TECHO); }

  // ---------- bola ----------
  const cs = new J.BodyCreationSettings(new J.SphereShape(BR), (r1.Set(GX,BR,GY+6),r1), q0, J.EMotionType_Dynamic, L_BOLA);
  cs.mOverrideMassProperties = J.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = P.masa;
  cs.mMotionQuality = J.EMotionQuality_LinearCast; cs.mLinearDamping = 0; cs.mAngularDamping = 0; cs.mMaxLinearVelocity = 80; cs.mMaxAngularVelocity = 1500; cs.mAllowSleeping = false; cs.mFriction = .3; cs.mRestitution = 0;
  const bola = bi.CreateBody(cs); J.destroy(cs); const id = bola.GetID(); bi.AddBody(id, J.EActivation_Activate);
  // ---------- portero: cada pieza de gkParts() es un cuerpo cinemático que sigue la postura dibujada ----------
  const piezas = [], moldes = new Map(), LARGO = .01;   // moldes: cápsulas ya hechas, por radio y largo (al centímetro)
  const molde = (r, l) => { const n = Math.round(l/LARGO), k = r.toFixed(4)+'/'+n; let f = moldes.get(k); if (!f) { f = n < 1 ? new J.SphereShape(r) : new J.CapsuleShape(n*LARGO/2, r); f.AddRef(); moldes.set(k, f); } return [f, k]; };
  // agarre de cada material: en el original mu era la velocidad que conserva al resbalar
  const agarre = q => q.n==='el stick' ? .14 : q.n==='el patín' ? .22 : q.n==='el casco' ? .16 : q.n==='las guardas' ? .28 : q.n==='el guante del stick' ? .5 : .7;
  // el motor original dejaba colarse la bola entre piezas que se solapan; aquí no puede. P.holg es el margen que iguala las paradas
  const pose = { h:[], t:0, listo:false }, qp = new J.Quat(0,0,0,1), rp = new J.RVec3(0,0,0);
  const crearPieza = (i, r, l) => { const [f,k] = molde(r,l); r1.Set(0,-20-i,0); const c = new J.BodyCreationSettings(f, r1, q0, J.EMotionType_Kinematic, L_PORTERO); c.mUserData = PIEZA+i; c.mFriction = .3; c.mRestitution = 0; c.mAllowSleeping = false; c.mMaxLinearVelocity = 200; c.mMaxAngularVelocity = 500; const b = bi.CreateBody(c); J.destroy(c); bi.AddBody(b.GetID(), J.EActivation_Activate); return piezas[i] = { b, k, mat:null, A:[0,0,0], B:[0,0,0], vA:[0,0,0], vB:[0,0,0], r }; };
  const giroDe = (u, q) => { const w=1+u[1]; if (w<1e-6) q.Set(1,0,0,0); else { const n=hyp(u[2],u[0],w); q.Set(u[2]/n,0,-u[0]/n,w/n); } };
  // postura en el instante t de la física, entre los fotogramas que la rodean. Al empezar o si salta, se coloca sin velocidad
  function muevePortero(t) {
    const H = pose.h; if (!H.length) return; let i = H.length-1; while (i>0 && H[i-1].t>=t) i--; const b = H[i], a = H[Math.max(0,i-1)], k = b.t>a.t&&a.p.length===b.p.length ? clamp((t-a.t)/(b.t-a.t),0,1) : 1;
    for (let j=0;j<b.p.length;j++) { const pb=b.p[j], pa=a.p[j]||pb, A2=[], B2=[]; for (let e=0;e<3;e++) { A2[e]=pa[0][e]+(pb[0][e]-pa[0][e])*k; B2[e]=pa[1][e]+(pb[1][e]-pa[1][e])*k; }
      const d=[B2[0]-A2[0],B2[2]-A2[2],B2[1]-A2[1]], l=hyp(d[0],d[1],d[2]), ra=pb[3].jug?pb[2]:pb[2]-P.holg, P0 = piezas[j]||crearPieza(j,ra,l), [f,key]=molde(ra,l), id0=P0.b.GetID(); P0.mat=pb[3]; P0.r=pb[2];
      if (P0.k!==key) { P0.k=key; bi.SetShape(id0, f, false, J.EActivation_DontActivate); }
      giroDe(l>1e-5?[d[0]/l,d[1]/l,d[2]/l]:[0,1,0], qp); rp.Set((A2[0]+B2[0])/2,(A2[2]+B2[2])/2,(A2[1]+B2[1])/2);
      const salto = Math.max(hyp(A2[0]-P0.A[0],A2[1]-P0.A[1],A2[2]-P0.A[2]),hyp(B2[0]-P0.B[0],B2[1]-P0.B[1],B2[2]-P0.B[2]));
      if (!pose.listo || salto>.35) { bi.SetPositionAndRotation(id0, rp, qp, J.EActivation_Activate); v1.Set(0,0,0); v2.Set(0,0,0); bi.SetLinearAndAngularVelocity(id0, v1, v2); P0.vA=[0,0,0]; P0.vB=[0,0,0]; }
      else { bi.MoveKinematic(id0, rp, qp, h); for (let e=0;e<3;e++) { P0.vA[e]=(A2[e]-P0.A[e])/h; P0.vB[e]=(B2[e]-P0.B[e])/h; } }
      P0.A=A2; P0.B=B2; }
    for (let j=b.p.length;j<piezas.length;j++) if (piezas[j].A[2]>-10) aparta(piezas[j], j);   // esta jugada tiene menos sticks que la anterior
    pose.listo = true;
  }
  const aparta = (q, i) => { r1.Set(0,-20-i,0); bi.SetPosition(q.b.GetID(), r1, J.EActivation_Activate); v1.Set(0,0,0); v2.Set(0,0,0); bi.SetLinearAndAngularVelocity(q.b.GetID(), v1, v2); q.A=[0,0,-20-i]; q.B=[0,0,-20-i]; };
  const guardaPose = (P, dt) => { if (!P) { pose.h.length=0; pose.listo=false; return; } pose.t+=dt; pose.h.push({ t:pose.t, p:P }); while (pose.h.length>5) pose.h.shift(); };
  ps.OptimizeBroadPhase();

  // ---------- contactos: el rebote depende de la velocidad del golpe, como en el corcho del motor original ----------
  let evs = null, golpes = [], suelo = false; const historia = [];
  const contacto = (nuevo) => (c1, c2, man, aju) => {
    c1 = J.wrapPointer(c1, J.Body); c2 = J.wrapPointer(c2, J.Body); man = J.wrapPointer(man, J.ContactManifold); aju = J.wrapPointer(aju, J.ContactSettings);
    const yo1 = c1.IsDynamic(), k = (yo1 ? c2 : c1).GetUserData(), s = yo1 ? -1 : 1, n = man.mWorldSpaceNormal, nx=n.GetX()*s, ny=n.GetY()*s, nz=n.GetZ()*s;
    const v = bola.GetLinearVelocity(), vx=v.GetX(), vy=v.GetY(), vz=v.GetZ(), vn = vx*nx+vy*ny+vz*nz;
    let e = 0, mu = P.muSuelo;
    if (k >= PIEZA) {   // portero: cuenta la velocidad relativa, así que una guarda que sale al encuentro devuelve más
      const q = piezas[k-PIEZA], m = q.mat, ex=q.B[0]-q.A[0], ey=q.B[1]-q.A[1], ez=q.B[2]-q.A[2], l2=ex*ex+ey*ey+ez*ez, t=l2?clamp(((C.x-q.A[0])*ex+(C.y-q.A[1])*ey+(C.z+BR-q.A[2])*ez)/l2,0,1):0;
      const gx=q.vA[0]+(q.vB[0]-q.vA[0])*t, gy=q.vA[1]+(q.vB[1]-q.vA[1])*t, gz=q.vA[2]+(q.vB[2]-q.vA[2])*t, vg=gx*nx+gz*ny+gy*nz, vr=vn-vg; e = vr<0 ? Math.min(.95,rebound(m,vr)*(m.jug?P.eSt:P.eGk)) : 0;
      aju.mCombinedRestitution = e; aju.mCombinedFriction = P.directo ? 0 : agarre(m); if (vr<-.05) golpes.push({ k, nx, ny, nz, vn:-vr, vg, e, m, nuevo }); return; }
    if (k === SUELO) { suelo = true; e = vn < -P.vSuelo ? P.eSuelo : 0; }
    else if (k === BANDA && ny > .7) e = .25;                                       // cae sobre el remate del muro
    else if (k === BANDA) { e = rest(vn)*P.eBanda; mu = P.muBanda; }
    else if (k === PALO) { e = rebound(MAT.palo, vn)*P.ePalo; mu = P.muPalo; }
    else if (k === PROT) { e = .14; mu = P.muRed; }
    else { e = .3*P.eRed; mu = P.muRed; }
    if (vn >= 0) e = 0;
    aju.mCombinedRestitution = e; aju.mCombinedFriction = k !== SUELO && P.directo ? 0 : mu;
    if (vn < -.05 && k !== SUELO || k === SUELO && vn < -P.vSuelo) golpes.push({ k, nx, ny, nz, vn: -vn, e, nuevo });
  };
  const oye = new J.ContactListenerJS();
  oye.OnContactValidate = () => J.ValidateResult_AcceptAllContactsForThisBodyPair; oye.OnContactAdded = contacto(true); oye.OnContactPersisted = contacto(false); oye.OnContactRemoved = () => {};
  ps.SetContactListener(oye);

  // ---------- estado ----------
  let h = 1/hz, acc = 0, capa = L_BOLA, vivo = false;
  const A = { x:0,y:0,z:0 }, C = { x:0,y:0,z:0,vx:0,vy:0,vz:0,wx:0,wy:0,wz:0,inNet:false }, U = { x:NaN,y:0,z:0,vx:0,vy:0,vz:0 };   // A: paso anterior · C: actual · U: lo último que se dio al juego
  const m = { pasos:0, ms:0, msMax:0, ultimo:null, impactos:historia };
  const lee = () => { const p = bola.GetPosition(); C.x=p.GetX(); C.z=p.GetY()-BR; C.y=p.GetZ(); const v=bola.GetLinearVelocity(); C.vx=v.GetX(); C.vz=v.GetY(); C.vy=v.GetZ(); const w=bola.GetAngularVelocity(); C.wx=w.GetX(); C.wy=w.GetY(); C.wz=w.GetZ(); };
  const escribe = () => { r1.Set(C.x, C.z+BR, C.y); bi.SetPosition(id, r1, J.EActivation_Activate); vel(); };
  const vel = () => { v1.Set(C.vx, C.vz, C.vy); v2.Set(C.wx, C.wy, C.wz); bi.SetLinearAndAngularVelocity(id, v1, v2); };
  const rueda = f => { C.wx = C.vy/BR*f; C.wz = -C.vx/BR*f; };              // giro de rodadura: el punto de apoyo no resbala
  const aCapa = c => { if (capa !== c) { capa = c; bi.SetObjectLayer(id, c); } };
  const mismo = b => b.x===U.x && b.y===U.y && b.z===U.z && b.vx===U.vx && b.vy===U.vy && b.vz===U.vz;
  // el juego ha movido la bola (posesión, chut, despeje): se coloca sin arrastrar interpolación ni contactos antiguos
  const coloca = (b, giro, lado = 0) => { C.x=b.x; C.y=b.y; C.z=b.z; C.vx=b.vx; C.vy=b.vy; C.vz=b.vz; C.inNet=!!b.inNet; rueda(giro); C.wy=lado; aCapa(C.inNet?L_BOLARED:prediciendo?L_BOLAPRED:L_BOLA); escribe(); bi.InvalidateContactCache(id); A.x=C.x; A.y=C.y; A.z=C.z; acc=0; suelo=C.z<=.002; };
  const da_ = b => { b.x=C.x; b.y=C.y; b.vx=C.vx; b.vy=C.vy; const q=C.z<.003&&Math.abs(C.vz)<.2; b.z=q?0:Math.max(0,C.z); b.vz=q?0:C.vz; b.inNet=C.inNet; U.x=b.x;U.y=b.y;U.z=b.z;U.vx=b.vx;U.vy=b.vy;U.vz=b.vz; };

  function fuerzas() {   // todo lo que Jolt no modela, una sola vez por paso
    const sp = hyp(C.vx, C.vy), M = P.masa; let fx=0, fy=0, fz=0;
    if (C.inNet) { const k=Math.exp(-9*h), hu=NET-C.y; C.vx*=k; C.vy*=k; C.vz*=k; if (hu>0) { C.vy+=(2500*hu-62*C.vy)*h; const f=Math.exp(-26*h); C.vx*=f; C.vz*=f; } C.wx*=k; C.wy*=k; C.wz*=k; vel(); }
    if (C.z<.004 && Math.abs(C.vz)<.3) {   // rodando: la frenada actúa en el centro; el 1,4 es la inercia de una esfera que rueda sin resbalar
      const dec = P.rod+P.rod2*sp*sp; if (sp <= dec*h) { if (sp>0||C.wx||C.wz) { C.vx=C.vy=0; C.wx=C.wz=0; vel(); } } else { fx=-C.vx/sp*dec*M*1.4; fz=-C.vy/sp*dec*M*1.4; }
      if (Math.abs(C.wy)>.01) { C.wy*=Math.exp(-2.5*h); vel(); }
    } else { const s = P.aire3 ? hyp(C.vx,C.vy,C.vz) : sp, k=-P.aire*s*M; fx=C.vx*k; fz=C.vy*k; if (P.aire3) fy=C.vz*k;
      if (P.magnus) { const q=P.magnus*M; fx+=q*(C.wy*C.vy-C.wz*C.vz); fy+=q*(C.wz*C.vx-C.wx*C.vy); fz+=q*(C.wx*C.vz-C.wy*C.vx); } }
    if (C.z>REM-.03 && C.z<REM+.03) { if (C.y<0) { if (C.vy<.9) { C.vy=.9; vel(); } } else for (const c0 of [1,W-1]) if (C.y<1&&(c0===1?C.x<1:C.x>W-1)) { const d=hyp(C.x-c0,C.y-1); if (d>1-BR) { const nx=(C.x-c0)/d, ny=(C.y-1)/d, q=C.vx*nx+C.vy*ny; if (q>-.9) { C.vx-=(q+.9)*nx; C.vy-=(q+.9)*ny; vel(); } } } }
    if (fx||fy||fz) { v1.Set(fx,fy,fz); bola.AddForce(v1); }
  }

  // un paso fijo. tras(b,ev): choques que todavía resuelve el juego (portero), barridos por el camino recorrido
  const tmp = { x:0,y:0,z:0,vx:0,vy:0,vz:0,inNet:false };
  function paso(ev, tras) {
    A.x=C.x; A.y=C.y; A.z=C.z; golpes.length=0; suelo=false; fuerzas(); if (!prediciendo&&!C.inNet) muevePortero(pose.t-Math.max(0,acc)); jolt.Step(h, 1); lee(); m.pasos++;
    if (C.z<-.01) { C.z=0; if (C.vz<0) C.vz=0; escribe(); }   // apretada entre el portero y la pista, nunca se hunde
    for (const g of golpes) {
      if (g.k>=PIEZA) { const vn=C.vx*g.nx+C.vz*g.ny+C.vy*g.nz;
        if (P.directo) { const q=g.m.mu; C.vx=(C.vx-vn*g.nx)*q+vn*g.nx; C.vz=(C.vz-vn*g.ny)*q+vn*g.ny; C.vy=(C.vy-vn*g.nz)*q+vn*g.nz; }
        const em=g.m.jug&&g.vg>VSTICK?P.empuje*VSTICK/g.vg:P.empuje;
        if (em<1&&g.vg>0) { const q=g.vg*(1+g.e)*(1-em); if (vn-q>g.vg*.2) { C.vx-=q*g.nx; C.vz-=q*g.ny; C.vy-=q*g.nz; } }
        if (P.directo) rueda(1); if (P.directo||em<1) vel();
        if (g.m.jug) { if (g.nuevo) ev.palo=Math.max(ev.palo||0,g.vn); }
        else if (g.vn>1.5&&(!ev.save||g.vn>ev.fz)) { ev.save=g.m; ev.fz=g.vn; }
        if (g.vn>.5) { m.ultimo={ que:g.m.n||'el portero', v:g.vn, e:g.e, n:[g.nx,g.nz,g.ny], p:[C.x,C.y,C.z] }; historia.push(m.ultimo); if (historia.length>40) historia.shift(); } continue; }
      if (g.k===PALO) ev.post=true; else if (g.k===BANDA) { if (g.ny<.7) ev.board=true; } else if (g.k===RED||g.k===TECHO) ev.board=true; else if (g.k===PROT) ev.prot=Math.max(ev.prot||0,g.vn);
      if (P.directo && g.k!==SUELO && g.k!==PALO) { const q=g.k===BANDA?.85:g.k===PROT?.5:g.k===TECHO?.7:.8, vn=C.vx*g.nx+C.vz*g.ny+C.vy*g.nz; C.vx=(C.vx-vn*g.nx)*q+vn*g.nx; C.vz=(C.vz-vn*g.ny)*q+vn*g.ny; C.vy=(C.vy-vn*g.nz)*q+vn*g.nz; }
      if (P.directo) { rueda(1); vel(); }
      if (!prediciendo) { m.ultimo={ que:NOMBRE[g.k], v:g.vn, e:g.e, n:[g.nx,g.nz,g.ny], p:[C.x,C.y,C.z] }; historia.push(m.ultimo); if (historia.length>40) historia.shift(); }
    }
    if (!C.inNet) {
      const cruza = A.y>=GY && C.y<GY && A.z<CB+.12, tc = cruza ? (A.y-GY)/(A.y-C.y) : 1;
      if (tras) { const d=hyp(C.x-A.x,C.y-A.y,C.z-A.z), n=Math.max(1,Math.ceil(d/.04));   // barrido: ni a 40 m/s atraviesa una guarda
        for (let i=1;i<=n;i++) { const t=i/n; if (t>tc+1e-6) break; tmp.x=A.x+(C.x-A.x)*t; tmp.y=A.y+(C.y-A.y)*t; tmp.z=Math.max(0,A.z+(C.z-A.z)*t); tmp.vx=C.vx; tmp.vy=C.vy; tmp.vz=C.vz; const x=tmp.x,y=tmp.y,z=tmp.z; tras(tmp, ev);
          if (tmp.x!==x||tmp.y!==y||tmp.z!==z||tmp.vx!==C.vx||tmp.vy!==C.vy||tmp.vz!==C.vz) { C.x=tmp.x; C.y=tmp.y; C.z=tmp.z; C.vx=tmp.vx; C.vy=tmp.vy; C.vz=tmp.vz; rueda(P.directo?1:.4); escribe(); if (!prediciendo&&ev.save) { m.ultimo={ que:ev.save.n||'portero', v:0, e:ev.save.e, n:[0,1,0], p:[C.x,C.y,C.z] }; historia.push(m.ultimo); } return; } } }
      if (cruza) {   // la misma regla de gol: cruza el plano entre los palos y por debajo del larguero, con las escuadras redondas
        const xc=A.x+(C.x-A.x)*tc, zc=A.z+(C.z-A.z)*tc+BR, kx=xc<P1+RCO?P1+RCO:xc>P2-RCO?P2-RCO:null, kz=CB+TUBE-RCO; let dentro = xc>P1&&xc<P2&&zc<CB+TUBE;
        if (dentro&&kx!==null&&zc>kz&&hyp(xc-kx,zc-kz)>RCO) dentro=false;
        if (dentro) { C.inNet=true; C.y=Math.min(C.y,GY-.01); C.x=clamp(xc+(C.x-xc)*.3,P1+BR,P2-BR); ev.goal=xc; aCapa(L_BOLARED); escribe(); }
      }
    } else {   // la red cede, frena la bola y la devuelve floja: los mismos límites que mueven la red dibujada
      const y0=C.y, x0=C.x, z0=C.z, l=Math.max(.12,Math.min(GY-NET+.31,fondoR(C.x,C.z+BR)-.09)); if (GY-C.y>l) { C.y=GY-l; C.vy=Math.max(0,C.vy); } if (C.y>GY-.08) { C.y=GY-.08; C.vy=Math.min(0,C.vy); }
      const w=anchoP(GY-C.y)-BR; if (C.x<GX-w) { C.x=GX-w; C.vx=0; } if (C.x>GX+w) { C.x=GX+w; C.vx=0; } if (C.z>CB-BR) { C.z=CB-BR; C.vz=0; } if (C.y!==y0||C.x!==x0||C.z!==z0) escribe();
    }
    if (C.y>L) ev.out=true;
  }

  let prediciendo = false; const rec = new J.StateRecorderImpl();
  const api = {
    P, m, formas, get hz(){ return hz; },
    ajusta(o) { Object.assign(P,o); if ('g' in o) grav(); if ('masa' in o) { const mp=bola.GetMotionProperties(); mp.ScaleToMass(P.masa); } },
    frecuencia(v) { hz=v; h=1/v; acc=0; },
    // el chut: gira según el perfil. desc (-1..1): lo descentrado que sale del stick
    golpe(b, desc = 0) { b.vx*=P.pot; b.vy*=P.pot; if (b.vz>0) b.vz*=Math.min(1.15,P.pot); coloca(b, P.giro*(b.vz>0&&!P.directo?-.15:1), -desc*P.efecto); da_(b); if (!prediciendo) { pose.h.length=0; pose.listo=false; } },
    gkJolt:true, sticks:true, retira() { guardaPose(null); piezas.forEach(aparta); },
    portero: guardaPose, piezas,   // la postura de este fotograma, en tiempo de juego; null si no debe chocar
    avanza(b, dt, ev, tras) {
      const t0=performance.now(); if (!mismo(b)||!!b.inNet!==C.inNet) coloca(b, 1); vivo=true;
      acc+=Math.min(dt,.1); let n=0; while (acc>=h-1e-9&&n<12) { acc-=h; n++; paso(ev,tras); } if (acc>h) acc=0; if (n) da_(b);   // tras una pausa no se recuperan pasos
      const q=performance.now()-t0; m.ms=m.ms*.9+q*.1; m.msMax=Math.max(m.msMax*.995,q); return n; },
    // posición dibujada, entre los dos últimos pasos; si el juego la acaba de mover, la suya
    vista(b, o) { if (!vivo||!mismo(b)) { o.x=b.x; o.y=b.y; o.z=b.z; o.fis=false; return o; } const k=clamp(acc/h,0,1); o.x=A.x+(C.x-A.x)*k; o.y=A.y+(C.y-A.y)*k; o.z=Math.max(0,A.z+(C.z-A.z)*k); const q=bola.GetRotation(); o.qx=q.GetX(); o.qy=q.GetY(); o.qz=q.GetZ(); o.qw=q.GetW(); o.fis=true; return o; },
    // trayectoria: el mismo mundo y los mismos parámetros. Se guarda el estado de Jolt, se simula y se devuelve intacto
    predice(b, vx, vy, vz, desc = 0, max = 200) {
      const t0=performance.now(), gA={...A}, gC={...C}, gU={...U}, ga=acc, gc=capa, gv=vivo; rec.Clear(); ps.SaveState(rec); prediciendo=true;
      const t={ x:b.x,y:b.y,z:vz>0?.02:0,vx,vy,vz,inNet:false }, pts=[[t.x,t.y,t.z]]; let botes=0, cross=null, gol=null;
      try { api.golpe(t, desc); for (let i=0;i<max;i++) { const ev={}, oy=C.y; paso(ev,null); if (i&1||ev.goal!==undefined) pts.push([C.x,C.y,Math.max(0,C.z)]); if (ev.board) botes++; if (cross===null&&oy>=GY&&C.y<GY&&C.x>P1-.15&&C.x<P2+.15) cross=C.z; if (ev.goal!==undefined) { gol=ev.goal; break; } if (ev.out||botes>1||hyp(C.vx,C.vy)<1) break; } }
      finally { aCapa(gc); rec.Rewind(); ps.RestoreState(rec); bi.InvalidateContactCache(id); Object.assign(A,gA); Object.assign(C,gC); Object.assign(U,gU); acc=ga; vivo=gv; golpes.length=0; prediciendo=false; m.msPred=performance.now()-t0; }
      return { pts, cross, gol }; },
    estado: () => ({ ...C, suelo }),
    memoria: () => { const t=J.JoltInterface.prototype.sGetTotalMemory(), l=J.JoltInterface.prototype.sGetFreeMemory(); return { total:t, usada:t-l, mundo:libre0-l }; },
    destruye() { ps.SetContactListener(null); for (const c of [...fijos,...piezas.map(p=>p.b),bola]) { const i=c.GetID(); bi.RemoveBody(i); bi.DestroyBody(i); } for (const f of moldes.values()) f.Release(); J.destroy(oye); J.destroy(rec); J.destroy(jolt); for (const o of [v1,v2,r1,q0,q1,qp,rp]) J.destroy(o); return libre0-J.JoltInterface.prototype.sGetFreeMemory(); }
  };
  return api;
}
