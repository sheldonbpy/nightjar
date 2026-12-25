exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/pose.py').read(),globals())
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def act(name,secs,hand,lean,twist,curl,aimd,palm):
  src=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Animations/Idle/M_Neutral_Stand_Idle_Loop'); mesh=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin'); sk=mesh.get_editor_property('skeleton'); FR=int(secs*30); a,c=newseq(name,sk,FR); bones=[str(b) for b in AL.get_animation_track_names(src)]; r=Rig(mesh)
  per=[AL.get_bone_poses_for_time(src,bones,i/30.0,False) for i in range(FR+1)]; keys={b:([],[]) for b in bones}
  for i in range(FR+1):
    t=i/30.0
    for j,b in enumerate(bones):
      if b in r.i: q=per[i][j]; r.lr[r.i[b]]=qn((q.rotation.x,q.rotation.y,q.rotation.z,q.rotation.w)); r.lt[r.i[b]]=(q.translation.x,q.translation.y,q.translation.z)
    r.fk(); h0=r.pos('hand_r'); w,p=hand(t); le=lean(t); tw=twist(t)
    for b,s in (('spine_01',.35),('spine_03',.4),('spine_05',.25)): r.rot(b,qm(ax(Z,tw*s),ax(X,-le*s)))
    r.rot('neck_01',ax(X,le*.5)); r.rot('neck_01',ax(Z,-tw*.7)); h1=r.pos('hand_r')
    if w>0.001:
      tg=tuple(h1[k]*(1-w)+p[k]*w for k in range(3)); e0=r.pos('lowerarm_r'); r.ik('upperarm_r','lowerarm_r','hand_r',tg,(-.75,-.45,-.75)); cd=nz(sub(r.pos('middle_01_r'),r.pos('hand_r'))); d=nz(tuple(cd[k]*(1-w)+nz(aimd)[k]*w for k in range(3))); r.aim('hand_r','middle_01_r',d)
      sd=nz(sub(r.pos('index_01_r'),r.pos('pinky_01_r'))); up=nz(sub(palm,mul(d,dot(palm,d)))); kk=nz(sub(sd,mul(d,dot(sd,d)))); r.rot('hand_r',ax(d,w*math.degrees(math.atan2(dot(cr(kk,up),d),dot(kk,up)))))
      sd=nz(sub(r.pos('index_01_r'),r.pos('pinky_01_r')))
      for f,an in curl.items():
        for n_,g in enumerate(an):
          if '%s_0%d_r'%(f,n_+1) in r.i: r.rot('%s_0%d_r'%(f,n_+1),ax(sd,-g*w))
    if i in (0,int(FR*.42)): P(name,round(t,2),'hand',[round(v) for v in r.pos('hand_r')],'mid1',[round(v) for v in r.pos('middle_01_r')],'mid3',[round(v) for v in r.pos('middle_03_r')],'el',[round(v) for v in r.pos('lowerarm_r')])
    for b in bones:
      if b in r.i: k=r.i[b]; keys[b][0].append(unreal.Vector(*r.lt[k])); keys[b][1].append(unreal.Quat(*r.lr[k]))
  c.open_bracket(unreal.Text('k'),False)
  for b in bones:
    if keys[b][0]: c.add_bone_curve(b,False); c.set_bone_track_keys(b,keys[b][0],keys[b][1],[unreal.Vector(1,1,1)]*(FR+1),False)
  c.close_bracket(False); E.save_loaded_asset(a); P('ok',name,AL.get_sequence_length(a))
def knock():
  H=(.95,1.21,1.47)
  def hand(t):
    w=lerpk([(0,0),(.1,0),(.7,1),(1.6,1),(2.25,0),(2.7,0)],t); y=30.0
    for h in H: u=abs(t-h); y=max(y,30+9.5*max(0,1-u/.10)**.6)
    return w,(-13,y,138+ (y-30)*-.12)
  act('A_Knock',2.7,hand,lambda t: lerpk([(0,0),(.7,6),(1.6,6),(2.4,0),(2.7,0)],t)+sum(1.4*max(0,1-abs(t-h)/.09) for h in H),lambda t: lerpk([(0,0),(.7,10),(1.6,10),(2.4,0),(2.7,0)],t),{'index':(66,80,40),'middle':(70,82,40),'ring':(72,82,40),'pinky':(74,82,40),'thumb':(10,20,20)},(.10,1,.12),(.55,0,.85))
def push():
  def hand(t): return lerpk([(0,0),(.05,0),(.42,1),(1.02,1),(1.55,0),(1.8,0)],t),(-17,lerpk([(0,27),(.42,31),(.55,32),(1.02,42),(1.8,30)],t),lerpk([(0,112),(1.02,117),(1.8,110)],t))
  act('A_Push',1.8,hand,lambda t: lerpk([(0,0),(.45,5),(1.02,15),(1.6,0),(1.8,0)],t),lambda t: lerpk([(0,0),(.45,6),(1.02,17),(1.6,0),(1.8,0)],t),{'index':(6,8,4),'middle':(4,8,4),'ring':(6,10,4),'pinky':(10,12,6)},(.05,.42,1),(1,0,0))
for f in (knock,push):
  try: f()
  except Exception: P(f.__name__,traceback.format_exc()[-1200:])
O.close(); print('QPOSE acts')
