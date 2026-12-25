import unreal,math,random,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; E=unreal.EditorAssetLibrary; AL=unreal.AnimationLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools()
O=open(B+'pose.txt','w'); P=lambda *a:(O.write(' '.join(map(str,a))+'\n'),O.flush())
# --- small maths (quat = x,y,z,w)
def qm(a,b): ax,ay,az,aw=a; bx,by,bz,bw=b; return (aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz)
def qi(a): return (-a[0],-a[1],-a[2],a[3])
def qn(a): l=math.sqrt(sum(x*x for x in a)); return tuple(x/l for x in a)
def qv(q,v): r=qm(qm(q,(v[0],v[1],v[2],0)),qi(q)); return r[:3]
def ax(v,deg): v=nz(v); s=math.sin(math.radians(deg)/2); return (v[0]*s,v[1]*s,v[2]*s,math.cos(math.radians(deg)/2))
def nz(v): l=math.sqrt(sum(x*x for x in v)) or 1; return tuple(x/l for x in v)
add=lambda a,b: tuple(x+y for x,y in zip(a,b)); sub=lambda a,b: tuple(x-y for x,y in zip(a,b)); mul=lambda a,s: tuple(x*s for x in a); dot=lambda a,b: sum(x*y for x,y in zip(a,b)); ln=lambda a: math.sqrt(dot(a,a))
cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def arc(a,b):
  a,b=nz(a),nz(b); d=dot(a,b)
  if d<-0.9999: return ax(cr(a,(0.3,0.9,0.2)),180)
  c=cr(a,b); return qn((c[0],c[1],c[2],1+d))
class Rig:
  def __init__(s,mesh):
    c=unreal.SkeletalMeshComponent(); c.set_skinned_asset_and_update(mesh); n=c.get_num_bones(); s.names=[str(c.get_bone_name(i)) for i in range(n)]; s.i={b:k for k,b in enumerate(s.names)}
    s.par=[s.i.get(str(c.get_parent_bone(b)),-1) for b in s.names]; s.lr=[];s.lt=[];s.ls=[]
    for k in range(n): t=c.get_ref_pose_transform(k); q=t.rotation; s.lr.append(qn((q.x,q.y,q.z,q.w))); s.lt.append((t.translation.x,t.translation.y,t.translation.z))
    s.cr=[None]*n; s.ct=[None]*n; s.fk()
  def fk(s):
    for k,p in enumerate(s.par):
      if p<0: s.cr[k]=s.lr[k]; s.ct[k]=s.lt[k]
      else: s.cr[k]=qn(qm(s.cr[p],s.lr[k])); s.ct[k]=add(s.ct[p],qv(s.cr[p],s.lt[k]))
  def rot(s,b,q): # turn a bone by q in body space
    k=s.i[b]; p=s.par[k]; pc=s.cr[p] if p>=0 else (0,0,0,1); s.lr[k]=qn(qm(qi(pc),qm(q,s.cr[k]))); s.fk()
  def pos(s,b): return s.ct[s.i[b]]
  def aim(s,b,ch,d): s.rot(b,arc(sub(s.pos(ch),s.pos(b)),d))
  def ik(s,a,b,c,t,pole):
    A=s.pos(a); l1=ln(sub(s.pos(b),A)); l2=ln(sub(s.pos(c),s.pos(b))); d=sub(t,A); L=min(ln(d),(l1+l2)*.995); u=nz(d); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); w=nz(sub(pole,mul(u,dot(pole,u)))); K=add(A,add(mul(u,x),mul(w,h))); s.aim(a,b,sub(K,A)); s.aim(b,c,sub(t,s.pos(b)))
  def movepelvis(s,z,y=0):
    k=s.i['pelvis']; p=s.par[k]; v=(0,y,z); s.lt[k]=qv(qi(s.cr[p]),sub(v,s.ct[p])); s.fk()
def lerpk(ks,t):
  for (a,x),(b,y) in zip(ks,ks[1:]):
    if t<=b: u=max(0,min(1,(t-a)/(b-a))); u=u*u*(3-2*u); return x+(y-x)*u
  return ks[-1][1]
def noise(seed,t,f):
  r=random.Random(seed); return sum(math.sin(2*math.pi*f*m*t+r.random()*6.28)*g for m,g in ((1,.6),(1.73,.3),(2.9,.2)))
def newseq(name,skel,frames,path='/Game/Merrow/Anim'):
  p=path+'/'+name
  if E.does_asset_exist(p): E.delete_asset(p)
  f=unreal.AnimSequenceFactory(); f.set_editor_property('target_skeleton',skel); a=AT.create_asset(name,path,unreal.AnimSequence,f); c=a.get_editor_property('controller') if hasattr(a,'controller') else unreal.AnimationLibrary.get_animation_data_controller(a)
  c.open_bracket(unreal.Text('make'),False); c.set_frame_rate(unreal.FrameRate(30,1),False); c.set_number_of_frames(unreal.FrameNumber(frames),False); c.close_bracket(False); return a,c
def curves(src): 
  d={}
  for n in AL.get_animation_curve_names(src,unreal.RawCurveTrackTypes.RCT_FLOAT): t,v=AL.get_float_keys(src,n); d.update({str(n):(list(t),list(v))} if len(t) else {})
  return d
def putcurves(a,d):
  try: c_=a.get_editor_property('controller') if hasattr(a,'controller') else unreal.AnimationLibrary.get_animation_data_controller(a)
  except Exception: c_=None
  if c_: c_.open_bracket(unreal.Text('cv'),False)
  try: putc_(a,d)
  finally:
    if c_: c_.close_bracket(False)
def putc_(a,d):
  for n,(t,v) in d.items():
    if not AL.does_curve_exist(a,n,unreal.RawCurveTrackTypes.RCT_FLOAT): AL.add_curve(a,n,unreal.RawCurveTrackTypes.RCT_FLOAT,False)
    AL.add_float_curve_keys(a,n,t,v)
def bake(rig,name,skel,frames,anim,cv={}):
  a,c=newseq(name,skel,frames); N=frames+1; c.open_bracket(unreal.Text('keys'),False); base=[rig.cr[p] if p>=0 else (0,0,0,1) for p in rig.par]
  used=[k for k,b in enumerate(rig.names) if not any(q in b for q in ('_bulge','_half','_pip','_mcp','_dip','_side','_palm','_in_','_slide','twist','corrective','_bck','_fwd','_out','_inn','Root_')) or b in anim]
  for k in used:
    b=rig.names[k]; T=[unreal.Vector(*rig.lt[k])]*N
    if b in anim:
      f=anim[b]; R=[]
      for i in range(N):
        q=f(i/30.0); r=qn(qm(qm(qi(base[k]),qm(q,base[k])),rig.lr[k])); R.append(unreal.Quat(*r))
    else: R=[unreal.Quat(*rig.lr[k])]*N
    c.add_bone_curve(b,False); c.set_bone_track_keys(b,T,R,[unreal.Vector(1,1,1)]*N,False)
  c.close_bracket(False); putcurves(a,cv); E.save_loaded_asset(a); P('baked',name,len(used),'of',len(rig.names),a.get_editor_property('sequence_length') if hasattr(a,'sequence_length') else ''); return a
