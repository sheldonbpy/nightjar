FPS=30
exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/pose.py').read().replace('unreal.FrameRate(30,1)','unreal.FrameRate(FPS,1)').replace('q=f(i/30.0)','q=f(W(i/float(FPS)))'),globals())
X=(1,0,0);Y=(0,1,0);Z=(0,0,1); comb=lambda p,y,z: qm(ax(Z,y),qm(ax(X,p),ax(Y,z)))
N_=37*15; M_=37*30
exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/tl.py').read(),globals())
WM=[(0,0),(1.0,1.0),(3.5,C['o1']),(8.2,C['f5']-.2),(10.8,C['o2']-.2),(15.3,C['f6']-.3),(18.2,C['r1']-2.7),(19.2,C['r1']-1.7),(20.7,C['r1']-.2),(20.9,C['r1']),(23.4,C['e1']-.4),(24.0,C['e1']),(27,min(29.4,C['e1']+2.8)),(28,30),(35,37)]
def W(t):
  for (a,x),(b,y) in zip(WM,WM[1:]):
    if t<=y: return a+(b-a)*(t-x)/(y-x)
  return 35.0
LT={k:v for k,v in C.items() if k!='e1'}
def adds():
  sk=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin').get_editor_property('skeleton')
  for n in ('f1','f2','f3'):
    d=curves(unreal.load_asset('/Game/Merrow/Anim/Face/AS_'+n)); fr=max(1,int(round(max(t[-1] for t,v in d.values())*30)))
    a,c=newseq('FaceAdd_'+n,sk,fr); putcurves(a,d); a.set_editor_property('additive_anim_type',unreal.AdditiveAnimationType.AAT_LOCAL_SPACE_BASE); a.set_editor_property('ref_pose_type',unreal.AdditiveBasePoseType.ABPT_REF_POSE); E.save_loaded_asset(a)
def facecv(lines,extra,blinks):
  cv={}
  for f,t0 in lines:
    t0=LT[f]
    for q,(t,v) in curves(unreal.load_asset('/Game/Merrow/Anim/Face/AS_'+f)).items():
      if any(z in q for z in ('LipDepress','LipRaise','Stretch','CornerPull','UpperLip')): v=[x*.5 for x in v]
      elif 'jawOpen' in q: v=[x*.8 for x in v]
      A,B_=cv.setdefault(q,([0.0],[0.0])); A+=[t0-.1]+[x+t0 for x in t]+[t0+t[-1]+.3]; B_+=[0.0]+list(v)+[0.0]
  ts=[i/30.0 for i in range(M_+1)]; bl=lambda t: max([0]+[1-abs(t-b)/.1 for b in blinks])
  def base(q,x):
    if q not in cv: return 0.0
    a,b=cv0[q]; i=bisect.bisect_right(a,x)-1
    if i<0 or i>=len(a)-1: return 0.0
    u=(x-a[i])/max(1e-5,a[i+1]-a[i]); return b[i]+(b[i+1]-b[i])*u
  import bisect; cv0=dict(cv)
  for n,f in extra.items():
    for s in 'LR':
      q='CTRL_expressions_'+n+s; cv[q]=(ts,[max(0,min(1,base(q,t)*.6+f(W(t),s)+(bl(W(t)) if n=='eyeBlink' else 0))) for t in ts])
  return cv
def owen():
  globals()['FPS']=15
  m=unreal.load_asset('/Game/MetaHumans/MHC_Owen/Body/SKM_MHC_Owen_BodyMesh'); r=Rig(m); r.movepelvis(13.0,0)
  r.rot('pelvis',ax(X,14)); P('owen side',r.pos('spine_05'),r.pos('pelvis'))
  if r.pos('spine_05')[1]>0: r.rot('pelvis',ax(X,-52))
  p=r.pos('pelvis')
  r.aim('thigh_l','calf_l',(.02,1,.03)); r.aim('calf_l','foot_l',(.0,1,-.10)); r.aim('foot_l','ball_l',(.55,.35,.8))
  r.ik('thigh_r','calf_r','foot_r',(-24,p[1]+58,9),(-.35,.1,1)); r.aim('foot_r','ball_r',(-.35,1,-.25))
  r.rot('spine_03',ax(X,9 if r.pos('neck_01')[1]<0 else -9)); s=r.pos('spine_03')
  r.ik('upperarm_l','lowerarm_l','hand_l',(3,s[1]+17,s[2]-9),(1,.2,-.5)); r.aim('hand_l','middle_01_l',(-1,.22,-.1))
  e=r.pos('upperarm_r'); r.ik('upperarm_r','lowerarm_r','hand_r',(-36,-2,6),(-1,-.6,.3)); r.aim('hand_r','middle_01_r',(-.35,1,-.12))
  P('owen',{b:tuple(round(x,1) for x in r.pos(b)) for b in ('pelvis','spine_05','neck_01','head','hand_l','hand_r','foot_l','foot_r','calf_r','calf_l','ball_l')})
  # chin on chest, finds Kade (to his left, +X), sinks away
  pit=lambda t: lerpk([(0,-24),(2.2,-22),(3.6,-2),(5.2,0),(8.0,-3),(10.6,-5),(11.4,3),(14.4,1),(16.0,-20),(17.0,-27),(27,-27),(27.9,-24),(35,-24)],t)
  yaw=lambda t: lerpk([(0,-9),(2.2,-8),(3.8,20),(8,18),(10.8,16),(12.6,24),(14.6,20),(17,4),(27,4),(27.9,-9),(35,-9)],t); rol=lambda t: lerpk([(0,6),(3.6,1),(10,3),(14.6,3),(17,12),(27,12),(27.9,6),(35,6)],t)
  liv=lambda t: 0.0 if 17.2<t<27 else 1.0; br=lambda t: (max(0,math.sin(2*math.pi*t/2.0))**.7*2-1)*liv(t); tr=lambda t: noise(3,t,3.4)*.45*liv(t)
  an={'neck_01':lambda t:comb(pit(t)*.38+tr(t),yaw(t)*.35,rol(t)*.3),'neck_02':lambda t:comb(pit(t)*.2,yaw(t)*.2,rol(t)*.2),'head':lambda t:comb(pit(t)*.42+tr(t+2)*.6,yaw(t)*.45,rol(t)*.5),'spine_03':lambda t:comb(br(t)*1.0,0,noise(5,t,.3)*.5*liv(t)),'spine_05':lambda t:comb(br(t)*1.5+tr(t)*.4,0,0),'clavicle_l':lambda t:ax(Y,-br(t)*1.8),'clavicle_r':lambda t:ax(Y,br(t)*1.8),'lowerarm_l':lambda t:ax(Z,tr(t)*1.0)}
  cv=facecv((('o1',3.5),('o2',10.9)),{'eyeBlink':lambda t,s:lerpk([(0,.62),(2.4,.6),(3.4,.16),(8,.24),(10.6,.34),(11.4,.1),(14.2,.16),(15.6,.55),(16.3,.72),(27,.72),(27.9,.62),(35,.62)],t),'browRaiseIn':lambda t,s:lerpk([(0,.15),(3.2,.2),(4.2,.62),(8,.5),(14,.6),(16,.0),(27,0),(28,.15),(35,.15)],t),'browDown':lambda t,s:lerpk([(0,.3),(3,.3),(4,.05),(14,.05),(16,0),(27,0),(28,.3),(35,.3)],t),'eyeSquintInner':lambda t,s:.25*liv(t),'noseWrinkle':lambda t,s:.10*liv(t)},[4.9,7.2,12.2])
  js=[i/30.0 for i in range(M_+1)]; q='CTRL_expressions_jawOpen'; a0=cv.get(q,([0,35],[0,0]))
  import bisect
  def b0(x): a,b=a0; i=max(0,min(len(a)-2,bisect.bisect_right(a,x)-1)); u=(x-a[i])/max(1e-5,a[i+1]-a[i]); return b[i]+(b[i+1]-b[i])*max(0,min(1,u))
  cv[q]=(js,[min(1,b0(t)+lerpk([(0,.09),(15,.09),(17,.20),(27,.20),(28,.09),(35,.09)],W(t))+.03*br(W(t))) for t in js])
  bake(r,'A_OwenFlat',m.get_editor_property('skeleton'),N_,an,cv)
def kade():
  globals()['FPS']=15
  m=unreal.load_asset('/Game/MetaHumans/MHC_Kade/Body/SKM_MHC_Kade_BodyMesh'); r=Rig(m); th=ln(sub(r.pos('calf_l'),r.pos('thigh_l'))); hip=r.pos('pelvis')[2]-r.pos('thigh_l')[2]
  # one knee down, leaning in over him
  r.movepelvis(th*.80+12.5+hip,-6); r.rot('pelvis',ax(X,-9))
  p=r.pos('pelvis'); r.aim('thigh_r','calf_r',(-.12,.36,-1)); r.aim('calf_r','foot_r',(-.05,-1,-.10)); r.aim('foot_r','ball_r',(-.05,-1,-.10)); r.ik('thigh_l','calf_l','foot_l',(16,p[1]+41,9),(.35,1,.5)); r.aim('foot_l','ball_l',(.15,1,-.35))
  r.rot('spine_01',ax(X,-9)); r.rot('spine_03',ax(X,-7))
  if r.pos('neck_01')[1]<p[1]: P('WRONG lean')
  # right hand on Owen's shoulder, left on his own knee
  r.ik('upperarm_r','lowerarm_r','hand_r',(2,p[1]+66,58),(-1,-.1,-.7)); r.aim('hand_r','middle_01_r',(.25,1,-.20)); k=r.pos('calf_l'); r.ik('upperarm_l','lowerarm_l','hand_l',(k[0]+1,k[1]-7,k[2]+9),(1,-.2,.1)); r.aim('hand_l','middle_01_l',(-.2,1,-.35))
  P('kade',{b:tuple(round(x,1) for x in r.pos(b)) for b in ('pelvis','calf_l','calf_r','foot_l','foot_r','head','hand_l','hand_r','neck_01')})
  # looks down at Owen, freezes at the creak, turns his head to the dark
  pit=lambda t: lerpk([(0,-12),(8,-10),(10.8,-8),(15,-14),(17.6,-17),(18.5,-15),(18.95,-1),(20.4,0),(23.6,1),(25.2,3),(35,3)],t); yaw=lambda t: lerpk([(0,4),(8,2),(17.5,4),(18.6,4),(19.9,-34),(20.7,-46),(23.6,-46),(24.2,-22),(26,-20),(35,-20)],t); br=lambda t: math.sin(2*math.pi*t/2.7); tr=lambda t: noise(13,t,.5)*.8
  tw=lambda t: lerpk([(0,0),(19.0,0),(20.5,-16),(23.6,-18),(24.4,-6),(35,-6)],t)
  an={'neck_01':lambda t:comb(pit(t)*.35+tr(t)*.5,yaw(t)*.33,0),'neck_02':lambda t:comb(pit(t)*.2,yaw(t)*.22,0),'head':lambda t:comb(pit(t)*.45+tr(t+3)*.5,yaw(t)*.45,noise(9,t,.3)*1.2),'spine_03':lambda t:comb(br(t)*.8,tw(t)*.5,noise(7,t,.25)*.6),'spine_05':lambda t:comb(br(t)*.9,tw(t)*.5,0),'clavicle_l':lambda t:ax(Y,-br(t)*1.1),'clavicle_r':lambda t:ax(Y,br(t)*1.1)}
  wide=lambda t: lerpk([(0,0),(18.5,0),(18.8,.55),(22,.45),(24.1,.45),(24.4,.8),(26,.7),(35,0)],t)
  cv=facecv((('f4',1.0),('f5',8.4),('f6',15.5)),{'eyeBlink':lambda t,s:lerpk([(0,.10),(17,.16),(18.6,.12),(18.9,0),(35,0)],t),'eyeWiden':lambda t,s:wide(t),'browRaiseIn':lambda t,s:lerpk([(0,.35),(8,.25),(15,.45),(18.5,.4),(19,.2),(26,.25),(35,.2)],t),'browDown':lambda t,s:lerpk([(0,.2),(9,.28),(15,.2),(19,.35),(24,.3),(35,.2)],t),'mouthCornerDepress':lambda t,s:lerpk([(0,.12),(16.8,.12),(17.6,.28),(35,.2)],t)},[2.9,7.9,9.9,13.0,17.3,21.9])
  bake(r,'A_KadeFlat',m.get_editor_property('skeleton'),N_,an,cv)
def rook():
  globals()['FPS']=15
  m=unreal.load_asset('/Game/MetaHumans/MHC_Rook2/Body/SKM_MHC_Rook2_BodyMesh'); r=Rig(m); z=r.pos('pelvis')[2]; r.movepelvis(z-1.5,0)
  for s,x in (('l',1),('r',-1)):
    f=r.pos('foot_'+s); r.ik('thigh_'+s,'calf_'+s,'foot_'+s,(x*15,(6 if s=='l' else -6),f[2]),(x*.15,1,0)); h=r.pos('upperarm_'+s); r.ik('upperarm_'+s,'lowerarm_'+s,'hand_'+s,(x*(abs(h[0])+13),4 if s=='l' else 2,z-6),(x*.7,-1,0)); r.aim('hand_'+s,'middle_01_'+s,(-x*.08,.18,-1))
    for f_,a in (('index',(18,22,12)),('middle',(24,28,14)),('ring',(28,30,16)),('pinky',(30,32,16))):
      side=nz(sub(r.pos('index_01_'+s),r.pos('pinky_01_'+s)))
      for i,g_ in enumerate(a): r.rot('%s_0%d_%s'%(f_,i+1,s),ax(side,(-g_ if s=='r' else g_)))
  br=lambda t: math.sin(2*math.pi*t/4.2)
  pit=lambda t: lerpk([(0,-13),(19.6,-13),(20.8,-9),(21.6,-4),(23.4,-6),(35,-6)],t); rol=lambda t: lerpk([(0,0),(20.6,0),(21.5,7),(23.4,8),(35,8)],t); sway=lambda t: lerpk([(0,0),(19.2,0),(21.2,2.2),(27,2.4),(35,2.4)],t)
  an={'neck_01':lambda t:comb(pit(t)*.4,noise(5,t,.15)*1.5,rol(t)*.3),'head':lambda t:comb(pit(t)*.5,noise(6,t,.2)*1.2,rol(t)*.6),'spine_03':lambda t:comb(br(t)*.5-sway(t),noise(4,t,.13)*.8,0),'spine_05':lambda t:comb(br(t)*.6,0,0),'clavicle_l':lambda t:ax(Y,-br(t)*.7),'clavicle_r':lambda t:ax(Y,br(t)*.7)}
  cv=facecv((('r1',20.9),),{'eyeBlink':lambda t,s:.13,'mouthCornerPull':lambda t,s:(1.0 if s=='L' else .45)*lerpk([(0,.04),(20.8,.05),(22.4,.12),(23.0,.42),(27,.42),(35,.4)],t),'eyeSquintInner':lambda t,s:lerpk([(0,.2),(22.5,.2),(23.1,.42),(35,.4)],t),'browDown':lambda t,s:.18},[22.75])
  bake(r,'A_RookFlat',m.get_editor_property('skeleton'),N_,an,cv)
import builtins
for f in [globals()[n] for n in getattr(builtins,'qpose2',('adds','owen','kade','rook'))]:
  try: f()
  except Exception: P(f.__name__,traceback.format_exc()[-1200:])
O.close(); print('QPOSE2 done')
