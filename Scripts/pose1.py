exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/pose.py').read(),globals())
def faces():
  sk=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin').get_editor_property('skeleton'); P('sk',sk.get_path_name())
  for n in ('00','01','03','05','07','09','11','12','13'):
    s=unreal.load_asset('/Game/Merrow/Anim/Face/AS_'+n); d=curves(s); fr=max(1,int(round(max(t[-1] for t,v in d.values())*30)))
    for q in d:
      if any(z in q for z in ('LipDepress','LipRaise','Stretch','CornerPull')): d[q]=(d[q][0],[x*.6 for x in d[q][1]])
    if n=='00': P('curves',len(d),sorted(d)[:400])
    a,c=newseq('FaceAdd_'+n,sk,fr); putcurves(a,d); a.set_editor_property('additive_anim_type',unreal.AdditiveAnimationType.AAT_LOCAL_SPACE_BASE); a.set_editor_property('ref_pose_type',unreal.AdditiveBasePoseType.ABPT_REF_POSE); E.save_loaded_asset(a)
  P('faces ok')
def kneel():
  m=unreal.load_asset('/Game/MetaHumans/MHC_Kade/Body/SKM_MHC_Kade_BodyMesh'); r=Rig(m); sk=m.get_editor_property('skeleton')
  P('ref',{b:tuple(round(x,1) for x in r.pos(b)) for b in ('pelvis','thigh_l','calf_l','foot_l','ball_l','spine_05','neck_01','head','upperarm_l','lowerarm_l','hand_l','hand_r','middle_01_l')})
  th=ln(sub(r.pos('calf_l'),r.pos('thigh_l'))); hip=r.pos('pelvis')[2]-r.pos('thigh_l')[2]
  r.movepelvis(th*.985+7.5+hip,0)
  for s,x in (('l',1),('r',-1)):
    r.aim('thigh_'+s,'calf_'+s,(x*.13,.10,-1)); r.aim('calf_'+s,'foot_'+s,(x*.02,-1,-.05)); r.aim('foot_'+s,'ball_'+s,(x*.05,-1,-.28))
  r.rot('spine_01',ax((1,0,0),-5)); r.rot('spine_03',ax((1,0,0),-4))
  pz=r.pos('pelvis')
  for s,x in (('l',1),('r',-1)): r.ik('upperarm_'+s,'lowerarm_'+s,'hand_'+s,(x*3.5,pz[1]-21,pz[2]+9+(2 if s=='l' else -2)),(x*1.0,-.6,0)); r.aim('hand_'+s,'middle_01_'+s,(-x*.75,-.2,-.6))
  P('kneel',{b:tuple(round(x,1) for x in r.pos(b)) for b in ('pelvis','calf_l','foot_l','ball_l','head','hand_l','hand_r','lowerarm_l')})
  X=(1,0,0); Z=(0,0,1); Y=(0,1,0)
  # head hangs, comes up when ordered, meets the lens
  pit=lambda t: lerpk([(0,-24),(11.3,-26),(13.2,-9),(14.6,-7),(16.0,-20),(17.3,-19),(19.0,-1),(19.6,0),(23.2,1.5),(25,3)],t); yaw=lambda t: lerpk([(0,-6),(11.3,-7),(13.0,10),(14.4,9),(16.0,3),(18.6,0),(23,1),(25,-2)],t); rol=lambda t: lerpk([(0,5),(13,2),(17,4),(19.2,-1),(21,0),(23.4,-4.5),(25,-5)],t)
  br=lambda t: math.sin(2*math.pi*t/2.35); sh=lambda t: noise(3,t,6.5)*.22+noise(4,t,.33)*.8
  comb=lambda p,y,z: qm(ax(Z,y),qm(ax(X,p),ax(Y,z)))
  an={'neck_01':lambda t:comb(pit(t)*.35+sh(t)*.5,yaw(t)*.35,rol(t)*.3),'neck_02':lambda t:comb(pit(t)*.2,yaw(t)*.2,rol(t)*.2),'head':lambda t:comb(pit(t)*.45+sh(t+3)*.5,yaw(t)*.45,rol(t)*.5),
   'spine_03':lambda t:comb(br(t)*1.0+lerpk([(0,-5),(11.5,-5),(13.5,0),(25,2)],t),noise(8,t,.3)*.8,noise(9,t,.27)*1.0),'spine_05':lambda t:comb(br(t)*1.2+sh(t)*.6,0,noise(12,t,.4)*.6),
   'clavicle_l':lambda t:ax(Y,-(br(t)*1.6+sh(t+1)*1.2)),'clavicle_r':lambda t:ax(Y,br(t)*1.6+sh(t+2)*1.2)}
  d=curves(unreal.load_asset('/Game/Merrow/Anim/Face/AS_ck')); T0=19.72; cv={}
  for n,(t,v) in d.items(): cv[n]=([0.0]+[x+T0-.08*(i==0) for i,x in enumerate(t)]+[t[-1]+T0+.35],[0.0]+list(v)+[0.0])
  fr=[i/15.0 for i in range(0,15*26)]
  def layer(n,f):
    full='CTRL_expressions_'+n; b=cv.get(full); 
    def base(x):
      if not b: return 0.0
      ts,vs=b
      for a in range(len(ts)-1):
        if ts[a]<=x<=ts[a+1]: u=(x-ts[a])/max(1e-5,ts[a+1]-ts[a]); return vs[a]+(vs[a+1]-vs[a])*u
      return 0.0
    ts=[i/30.0 for i in range(0,30*26)]; cv[full]=(ts,[max(0.0,min(1.0,base(x)+f(x))) for x in ts])
  bl=[1.2,4.4,7.7,10.6,12.1,15.2,17.6,18.9,23.6]
  def blink(t): return max([0]+[1-abs(t-b)/.11 for b in bl])
  for s in 'LR':
    k=1.0 if s=='L' else .72
    layer('eyeBlink'+s,lambda t:max(0,blink(t))*.95+lerpk([(0,.35),(11.5,.35),(12.8,.05),(15.2,.05),(16,.35),(17.6,.35),(19,.0),(25,.06)],t)); layer('mouthCornerPull'+s,lambda t,k=k:k*lerpk([(0,0),(18.7,0),(19.6,.22),(20.6,.10),(22.9,.12),(23.7,.62),(25,.66)],t)); layer('eyeSquintInner'+s,lambda t:lerpk([(0,.3),(18.5,.3),(19.6,.12),(23,.12),(23.9,.32),(25,.32)],t)); layer('eyeCheekRaise'+s,lambda t,k=k:k*lerpk([(0,0),(23,0),(23.9,.32),(25,.32)],t)); layer('browDown'+s,lambda t:lerpk([(0,.35),(17.5,.35),(19.2,.08),(25,.05)],t)); layer('browLateral'+s,lambda t:lerpk([(0,.2),(18,.2),(19.2,0),(25,0)],t))
  bake(r,'A_KadeKneel',sk,26*30,an,cv)
def gunman():
  g=unreal.load_asset('/Game/Merrow/Blueprints/BP_GuardLook'); m=None
  SS=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); FL=unreal.SubobjectDataBlueprintFunctionLibrary
  for h in SS.k2_gather_subobject_data_for_blueprint(g):
    o=FL.get_object(SS.k2_find_subobject_data_from_handle(h))
    if isinstance(o,unreal.SkeletalMeshComponent) and o.get_name().startswith('Body'): m=o.get_skinned_asset()
  P('guard body',m.get_path_name()); r=Rig(m); z0=r.pos('pelvis')[2]; r.movepelvis(z0-3.5)
  for s,x,y in (('l',1,16),('r',-1,-14)): f=r.pos('foot_'+s); r.ik('thigh_'+s,'calf_'+s,'foot_'+s,(x*13,y,f[2]),(x*.2,1,0))
  r.rot('spine_03',ax((0,0,1),16)); r.rot('neck_01',ax((0,0,1),-10)); r.rot('neck_01',ax((1,0,0),-12)); r.rot('head',ax((1,0,0),-10))
  sh=r.pos('upperarm_r'); H=(sh[0]+9,sh[1]+49,sh[2]+5); r.ik('upperarm_r','lowerarm_r','hand_r',H,(-.7,-.1,-1)); d=nz((.05,1,-.17)); r.aim('hand_r','middle_01_r',d)
  # palm faces his left (+X): roll the hand round its own length
  k=nz(sub(r.pos('index_01_r'),r.pos('pinky_01_r'))); up=nz(sub((0,0,1),mul(d,d[2]))); kk=nz(sub(k,mul(d,dot(k,d)))); an=math.degrees(math.atan2(dot(cr(kk,up),d),dot(kk,up))); r.rot('hand_r',ax(d,an))
  side=nz(sub(r.pos('index_01_r'),r.pos('pinky_01_r'))); 
  for f,a in (('index',(12,18,10)),('middle',(62,78,40)),('ring',(66,80,42)),('pinky',(70,80,42))):
    for i,g_ in enumerate(a): r.rot('%s_0%d_r'%(f,i+1),ax(side,g_*GS))
  r.rot('thumb_01_r',ax(d,-10)); r.ik('upperarm_l','lowerarm_l','hand_l',(26,4,z0-4),(1,-.5,0))
  P('gun hand',r.pos('hand_r'),'idx',r.pos('index_01_r'),'mid',r.pos('middle_01_r'),'tip',r.pos('middle_03_r'),'side',side,'shoulder',sh)
  hr=r.cr[r.i['hand_r']]; hp=r.pos('hand_r'); gp=add(add(hp,mul(d,8.5)),add(mul(nz(cr(up,d)),GX),mul(up,-1.0))); xa,za=d,up; ya=nz(cr(za,xa))
  m3=[[xa[i],ya[i],za[i]] for i in range(3)]; q=mat2q(m3); rq=qm(qi(hr),q); rp=qv(qi(hr),sub(gp,hp)); mz=add(add(gp,mul(d,15)),mul(up,5.5))
  import json; json.dump({'q':rq,'p':rp,'muzzle':mz,'grip':gp},open(B+'gun.json','w'))
  X=(1,0,0);Y=(0,1,0);Z=(0,0,1); br=lambda t: math.sin(2*math.pi*t/3.6)
  bake(r,'A_Gunman',m.get_editor_property('skeleton'),26*30,{'spine_03':lambda t:qm(ax(X,br(t)*.5),ax(Y,noise(5,t,.25)*.6)),'upperarm_r':lambda t:ax(X,noise(6,t,.5)*.35+br(t)*.25),'head':lambda t:ax(Z,noise(7,t,.2)*2.0),'neck_01':lambda t:ax(X,noise(17,t,.22)*1.0)})
GS=-1; GX=-2.5
def mat2q(m):
  t=m[0][0]+m[1][1]+m[2][2]
  if t>0: s=math.sqrt(t+1)*2; return qn(((m[2][1]-m[1][2])/s,(m[0][2]-m[2][0])/s,(m[1][0]-m[0][1])/s,s/4))
  if m[0][0]>m[1][1] and m[0][0]>m[2][2]: s=math.sqrt(1+m[0][0]-m[1][1]-m[2][2])*2; return qn((s/4,(m[0][1]+m[1][0])/s,(m[0][2]+m[2][0])/s,(m[2][1]-m[1][2])/s))
  if m[1][1]>m[2][2]: s=math.sqrt(1+m[1][1]-m[0][0]-m[2][2])*2; return qn(((m[0][1]+m[1][0])/s,s/4,(m[1][2]+m[2][1])/s,(m[0][2]-m[2][0])/s))
  s=math.sqrt(1+m[2][2]-m[0][0]-m[1][1])*2; return qn(((m[0][2]+m[2][0])/s,(m[1][2]+m[2][1])/s,s/4,(m[1][0]-m[0][1])/s))
import builtins
for f in [globals()[n] for n in getattr(builtins,'qpose',('faces','kneel','gunman'))]:
  try: f()
  except Exception: P(f.__name__,traceback.format_exc()[-1200:])
O.close(); print('QPOSE done')
