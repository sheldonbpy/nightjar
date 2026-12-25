
import unreal,os,wave,random,math,array,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
E=unreal.EditorAssetLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools(); T=unreal.BlueprintToolset; L=unreal.BlueprintEditorLibrary
def mpc():
  p='/Game/Merrow/Materials/MPC_Weather'
  c=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset('MPC_Weather','/Game/Merrow/Materials',unreal.MaterialParameterCollection,unreal.MaterialParameterCollectionFactoryNew())
  if len(c.get_editor_property('scalar_parameters'))<3:
    l=[]
    for n,v in (('Rain',1.0),('Wetness',0.0),('Cover',0.0)):
      q=unreal.CollectionScalarParameter(); q.set_editor_property('parameter_name',n); q.set_editor_property('default_value',v); l.append(q)
    c.set_editor_property('scalar_parameters',l)
    l=[]
    for n,v in (('ShelterMin',(2060,-200,-50,0)),('ShelterMax',(2500,1150,428,0))):
      q=unreal.CollectionVectorParameter(); q.set_editor_property('parameter_name',n); q.set_editor_property('default_value',unreal.LinearColor(*v)); l.append(q)
    c.set_editor_property('vector_parameters',l)
  E.save_loaded_asset(c); print('QQJ mpc',[str(x.get_editor_property('parameter_name')) for x in c.get_editor_property('scalar_parameters')]); return c
def sound():
  p='/Game/Merrow/Audio/S_RainLoop'
  if E.does_asset_exist(p): return unreal.load_asset(p)
  R=random.Random(3); sr=44100; n=sr*8; f=sr; out=[]
  for ch in range(2):
    lo=lo2=hp=0.0; a=[]
    for i in range(n+f):
      w=R.random()*2-1; lo+=0.32*(w-lo); lo2+=0.03*(w-lo2); a.append((lo-lo2)*0.30+lo2*0.55)
    for k in range(1500):
      s=R.randrange(0,n+f-900); fr=R.uniform(900,5200); am=R.uniform(0.02,0.13)*R.random(); d=R.uniform(0.004,0.014)*sr
      for j in range(int(d*4)): 
        if s+j<n+f: a[s+j]+=am*math.sin(6.2832*fr*j/sr)*math.exp(-j/d)
    for i in range(f): x=i/f; a[i]=a[i]*math.sqrt(x)+a[n+i]*math.sqrt(1-x)
    out.append(a[:n])
  s=array.array('h')
  for i in range(n): 
    for c in (0,1): s.append(int(max(-1,min(1,out[c][i]))*30000))
  w=wave.open(B+'S_RainLoop.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(s.tobytes()); w.close()
  t=unreal.AssetImportTask(); t.filename=B+'S_RainLoop.wav'; t.destination_path='/Game/Merrow/Audio'; t.automated=True; t.save=True; AT.import_asset_tasks([t])
  a=unreal.load_asset(p); a.set_editor_property('looping',True); E.save_loaded_asset(a); print('QQJ sound',a); return a
def bp(c,snd):
  p='/Game/Merrow/Blueprints/BP_Weather'
  if E.does_asset_exist(p): E.delete_asset(p)
  if E.does_asset_exist(p): b=unreal.load_asset(p)
  else: b=T.create('/Game/Merrow/Blueprints','BP_Weather',unreal.Actor)
  g=L.find_event_graph(b)
  have=[str(x) for x in L.list_member_variable_names(b)]
  for n in ('RainAmount','Wetness','Cover','WetSpeed','DrySpeed','Duck'):
    if n not in have: T.add_variable(b,n,'Float')
  ss=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); FL=unreal.SubobjectDataBlueprintFunctionLibrary
  hs=ss.k2_gather_subobject_data_for_blueprint(b); names=[str(FL.get_variable_name(ss.k2_find_subobject_data_from_handle(h))) for h in hs]
  def comp(cls,n):
    if n not in names:
      h,why=ss.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=hs[0],new_class=cls,blueprint_context=b)); ss.rename_subobject(h,unreal.Text(n))
    for h in ss.k2_gather_subobject_data_for_blueprint(b):
      d=ss.k2_find_subobject_data_from_handle(h)
      if str(FL.get_variable_name(d))==n: return FL.get_object(d)
  li=comp(unreal.PointLightComponent,'FillLight'); li.set_editor_property('relative_location',unreal.Vector(0,0,0)); li.set_editor_property('intensity_units',unreal.LightUnits.LUMENS); li.set_editor_property('intensity',780.0); li.set_editor_property('attenuation_radius',750.0); li.set_editor_property('cast_shadows',False); li.set_editor_property('specular_scale',0.15); li.set_editor_property('light_color',unreal.Color(150,185,255,255)); li.set_editor_property('volumetric_scattering_intensity',0.0); li.set_editor_property('source_radius',40.0)
  au=comp(unreal.AudioComponent,'RainAudio'); au.set_editor_property('sound',snd); au.set_editor_property('volume_multiplier',0.6); au.set_editor_property('allow_spatialization',False)
  a2=comp(unreal.AudioComponent,'RainCoverAudio'); a2.set_editor_property('sound',unreal.load_asset('/Game/Merrow/Audio/S_RainCover')); a2.set_editor_property('volume_multiplier',0.01); a2.set_editor_property('allow_spatialization',False)
  pl=unreal.load_asset('/Engine/BasicShapes/Plane')
  for cn,mt in (('SplashL','M_Splash'),('SplashR','M_Splash'),('ShoulderRain','M_ShoulderRain')):
    sm=comp(unreal.StaticMeshComponent,cn); sm.set_static_mesh(pl); sm.set_material(0,unreal.load_asset('/Game/Merrow/Materials/'+mt)); sm.set_editor_property('absolute_location',True); sm.set_editor_property('cast_shadow',False); sm.set_editor_property('bounds_scale',4.0); sm.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); sm.set_editor_property('visible',cn!='ShoulderRain')
  for n,ty in (('PrevL','Boolean'),('PrevR','Boolean'),('StepNow','Boolean'),('HairWet','Boolean'),('LastL','Float'),('LastR','Float'),('WetSim','HairSimulationSettings Structure'),('DrySim','HairSimulationSettings Structure')):
    if n not in have: T.add_variable(b,n,ty)
  L.compile_blueprint(b)
  d=unreal.get_default_object(L.generated_class(b))
  for n,v in (('Duck',1.0),('RainAmount',1.0),('Wetness',0.0),('Cover',0.0),('WetSpeed',0.045),('DrySpeed',0.011)): d.set_editor_property(n,v)
  kb=unreal.load_asset('/Game/MetaHumans/MHC_Kade/BP_MHC_Kade'); base=None
  for h in ss.k2_gather_subobject_data_for_blueprint(kb):
    q=FL.get_object(ss.k2_find_subobject_data_from_handle(h))
    if isinstance(q,unreal.GroomComponent) and q.get_name().startswith('Hair_'): base=q.get_editor_property('simulation_settings').copy()
  d.set_editor_property('DrySim',base); ws_=base.copy(); su=ws_.get_editor_property('simulation_setup').copy(); su.set_editor_property('linear_velocity_scale',0.18); su.set_editor_property('angular_velocity_scale',0.22); ws_.set_editor_property('simulation_setup',su); print('QQn',ws_.export_text()[:200])
  d.set_editor_property('WetSim',ws_)
  def info(n): 
    for i in T.get_connected_subgraph(n):
      if i.get_editor_property('node')==n: return i
  def pin(n,name,out=False):
    for q in info(n).get_editor_property('output_pins' if out else 'input_pins'):
      if str(q.get_editor_property('name')).replace(' ','').lower()==name.lower() or (out and name[:2]=='As' and str(q.get_editor_property('name'))[:2]=='As'): return q.get_editor_property('pin_id')
    raise Exception('no pin '+name+' on '+n.get_name()+' has '+str([str(q.get_editor_property('name')) for q in info(n).get_editor_property('output_pins' if out else 'input_pins')]))
  st={'x':0}
  def N(ref,vals={},**links):
    st['x']+=260; n=T.create_node(g,ref,unreal.IntPoint(st['x'],200 if 'KismetMath' in ref or 'get ' in ref else 0))
    for k,(m,o) in links.items(): T.connect_pins(pin(m,o,True),pin(n,k))
    for k,v in vals.items(): T.set_pin_value(pin(n,k),v)
    return n
  def flow(a,b,o='then'): T.connect_pins(pin(a,o,True),pin(b,'execute'))
  for n in list(L.list_nodes(g)) if hasattr(L,'list_nodes') else []: T.delete_node(n)
  M='KismetMathLibrary.'; RV='ReturnValue'
  tick=T.add_event(b,'ReceiveTick',unreal.IntPoint(0,0))
  pw=N('GameplayStatics.GetPlayerPawn'); ok=N('KismetSystemLibrary.IsValid',Object=(pw,RV))
  br=T.create_node(g,[str(r.get_editor_property('reference')) for r in T.find_node_references(g,'Branch',[]) if 'IfThenElse' in str(r) or 'ranch' in str(r.get_editor_property('reference'))][0],unreal.IntPoint(400,0))
  T.connect_pins(pin(ok,RV,True),pin(br,'Condition')); flow(tick,br)
  brref=info(br).get_editor_property('reference'); tn='true' if any(str(q.get_editor_property('name')).lower()=='true' for q in info(br).get_editor_property('output_pins')) else 'then'
  loc=N('Actor.K2_GetActorLocation',self=(pw,RV))
  a1=N(M+'Add_VectorVector',A=(loc,RV),B=(N(M+'MakeVector',{'Z':'110.0'}),RV)); a2=N(M+'Add_VectorVector',A=(loc,RV),B=(N(M+'MakeVector',{'Z':'3500.0'}),RV))
  cm=N('GameplayStatics.GetPlayerCameraManager'); cl=N('PlayerCameraManager.GetCameraLocation',self=(cm,RV))
  mv=N('Actor.K2_SetActorLocation',NewLocation=(N(M+'Add_VectorVector',A=(cl,RV),B=(N(M+'MakeVector',{'Z':'170.0'}),RV)),RV)); flow(br,mv,'true' if any(str(q.get_editor_property('name')).lower()=='true' for q in info(br).get_editor_property('output_pins')) else 'then')
  tr=N('KismetSystemLibrary.LineTraceSingle',{'bIgnoreSelf':'true'},Start=(a1,RV),End=(a2,RV)); flow(mv,tr)
  rn=N('self.RainAmount'); ws=N('self.WetSpeed'); ds=N('self.DrySpeed'); w0=N('self.Wetness'); c0=N('self.Cover')
  tg=N(M+'SelectFloat',{'A':'0.0'},B=(rn,'RainAmount'),bPickA=(tr,RV)); sp=N(M+'SelectFloat',A=(ds,'DrySpeed'),B=(ws,'WetSpeed'),bPickA=(tr,RV)); ct=N(M+'SelectFloat',{'A':'1.0','B':'0.0'},bPickA=(tr,RV))
  fw=N(M+'FInterpTo_Constant',Current=(w0,'Wetness'),Target=(tg,RV),DeltaTime=(tick,'DeltaSeconds'),InterpSpeed=(sp,RV))
  fc=N(M+'FInterpTo_Constant',{'InterpSpeed':'2.5'},Current=(c0,'Cover'),Target=(ct,RV),DeltaTime=(tick,'DeltaSeconds'))
  s1=N('set self.Wetness',Wetness=(fw,RV)); flow(tr,s1); s2=N('set self.Cover',Cover=(fc,RV)); flow(s1,s2)
  last=s2
  for nm in ('Wetness','Cover','RainAmount'):
    gg=N('self.'+nm); q=N('KismetMaterialLibrary.SetScalarParameterValue',{'Collection':'/Game/Merrow/Materials/MPC_Weather.MPC_Weather','ParameterName':'Rain' if nm=='RainAmount' else nm},ParameterValue=(gg,nm)); flow(last,q); last=q
  ra=N('self.RainAudio'); cg=N('self.Cover'); le=N(M+'Lerp',{'A':'0.62','B':'0.11'},Alpha=(cg,'Cover')); rg=N('self.RainAmount'); mu=N(M+'Multiply_DoubleDouble',A=(le,RV),B=(rg,'RainAmount'))
  mu=N(M+'Multiply_DoubleDouble',A=(mu,RV),B=(N('self.Duck'),'Duck'))
  sv=N('AudioComponent.SetVolumeMultiplier',self=(ra,'RainAudio'),NewVolumeMultiplier=(mu,RV)); flow(last,sv); last=sv
  rc=N('self.RainCoverAudio'); mu2=N(M+'Multiply_DoubleDouble',A=(N(M+'Multiply_DoubleDouble',{'B':'0.8'},A=(cg,'Cover')),RV),B=(rg,'RainAmount')); ad2=N(M+'Add_DoubleDouble',{'B':'0.001'},A=(mu2,RV)); sv2=N('AudioComponent.SetVolumeMultiplier',self=(rc,'RainCoverAudio'),NewVolumeMultiplier=(ad2,RV)); flow(last,sv2); last=sv2
  A_='Actor.GetComponentByClass'
  mes=N(A_,{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=(pw,RV)); cap=N(A_,{'ComponentClass':'/Script/Engine.CapsuleComponent'},self=(pw,RV))
  mc_=T.create_node(g,'cast SkeletalMeshComponent',unreal.IntPoint(st['x'],0)); T.connect_pins(pin(mes,RV,True),pin(mc_,'Object')); flow(last,mc_)
  cc_=T.create_node(g,'cast CapsuleComponent',unreal.IntPoint(st['x']+200,0)); T.connect_pins(pin(cap,RV,True),pin(cc_,'Object')); flow(mc_,cc_); last=cc_
  hh=N('CapsuleComponent.GetScaledCapsuleHalfHeight',self=(cc_,'AsCapsuleComponent')); hv=N(M+'MakeVector',Z=(hh,RV)); fl=N(M+'Subtract_VectorVector',A=(loc,RV),B=(hv,RV)); flz=N(M+'BreakVector',InVec=(fl,RV))
  ve=N('Actor.GetVelocity',self=(pw,RV)); spd=N(M+'VSize',A=(ve,RV)); st1=N(M+'MapRangeClamped',{'InRangeA':'60.0','InRangeB':'520.0','OutRangeA':'0.25','OutRangeB':'1.0'},Value=(spd,RV)); cv=N('self.Cover'); dr=N(M+'Lerp',{'A':'1.0','B':'0.0'},Alpha=(cv,'Cover')); stg=N(M+'Multiply_DoubleDouble',A=(st1,RV),B=(dr,RV)); vol=N(M+'MapRangeClamped',{'InRangeA':'0.0','InRangeB':'1.0','OutRangeA':'0.16','OutRangeB':'0.80'},Value=(stg,RV))
  now=N('KismetSystemLibrary.GetGameTimeInSeconds')
  nk=N('SceneComponent.GetSocketLocation',{'InSocketName':'neck_01'},self=(mc_,'AsSkeletalMeshComponent')); sr_=N('self.ShoulderRain'); q=N('SceneComponent.K2_SetWorldLocation',self=(sr_,'ShoulderRain'),NewLocation=(nk,RV)); flow(last,q); last=q
  for side,bone,snd_ in (('L','ball_l','S_WetStep1'),('R','ball_r','S_WetStep3')):
    f_=N('SceneComponent.GetSocketLocation',{'InSocketName':bone},self=(mc_,'AsSkeletalMeshComponent')); fz=N(M+'BreakVector',InVec=(f_,RV)); rel=N(M+'Subtract_DoubleDouble',A=(fz,'Z'),B=(flz,'Z'))
    dn=N(M+'Less_DoubleDouble',{'B':'2.2'},A=(rel,RV)); gd=N(M+'Greater_DoubleDouble',{'B':'-8.0'},A=(rel,RV)); mvn=N(M+'Greater_DoubleDouble',{'B':'60.0'},A=(spd,RV)); pv=N('self.Prev'+side); npv=N(M+'Not_PreBool',A=(pv,'Prev'+side)); ll=N('self.Last'+side); dt_=N(M+'Subtract_DoubleDouble',A=(now,RV),B=(ll,'Last'+side)); far=N(M+'Greater_DoubleDouble',{'B':'0.24'},A=(dt_,RV))
    b1=N(M+'BooleanAND',A=(dn,RV),B=(gd,RV)); b2=N(M+'BooleanAND',A=(b1,RV),B=(mvn,RV)); b3=N(M+'BooleanAND',A=(b2,RV),B=(npv,RV)); b4=N(M+'BooleanAND',A=(b3,RV),B=(far,RV))
    x1=N('set self.StepNow',StepNow=(b4,RV)); flow(last,x1); x2=N('set self.Prev'+side,**{'Prev'+side:(dn,RV)}); flow(x1,x2)
    sn=N('self.StepNow'); bb=T.create_node(g,brref,unreal.IntPoint(st['x'],0)); T.connect_pins(pin(sn,'StepNow',True),pin(bb,'Condition')); flow(x2,bb)
    x3=N('set self.Last'+side,**{'Last'+side:(now,RV)}); flow(bb,x3,tn)
    fx=N(M+'MakeVector',X=(fz,'X'),Y=(fz,'Y'),Z=(flz,'Z')); sc=N('self.Splash'+side); x4=N('SceneComponent.K2_SetWorldLocation',self=(sc,'Splash'+side),NewLocation=(fx,RV)); flow(x3,x4)
    x5=N('PrimitiveComponent.SetCustomPrimitiveDataFloat',{'DataIndex':'0'},self=(sc,'Splash'+side),Value=(now,RV)); flow(x4,x5); x6=N('PrimitiveComponent.SetCustomPrimitiveDataFloat',{'DataIndex':'1'},self=(sc,'Splash'+side),Value=(stg,RV)); flow(x5,x6)
    rp=N(M+'RandomFloatInRange',{'Min':'0.84','Max':'1.18'}); x7=N('GameplayStatics.PlaySound2D',{'Sound':'/Game/Merrow/Audio/'+snd_+'.'+snd_},VolumeMultiplier=(vol,RV),PitchMultiplier=(rp,RV)); flow(x6,x7)
    jn=N('set self.StepNow',{'StepNow':'false'}); flow(x7,jn); flow(bb,jn,'false' if tn=='true' else 'else'); last=jn
  ww=N('self.Wetness'); hwv=N('self.HairWet'); thr=N(M+'SelectFloat',{'A':'0.35','B':'0.55'},bPickA=(hwv,'HairWet')); want=N(M+'Greater_DoubleDouble',A=(ww,'Wetness'),B=(thr,RV)); ne=N(M+'NotEqual_BoolBool',A=(want,RV),B=(hwv,'HairWet'))
  bh=T.create_node(g,brref,unreal.IntPoint(st['x'],0)); T.connect_pins(pin(ne,RV,True),pin(bh,'Condition')); flow(last,bh)
  y1=N('set self.HairWet',HairWet=(want,RV)); flow(bh,y1,tn)
  ka=N('GameplayStatics.GetActorOfClass',{'ActorClass':'/Game/MetaHumans/MHC_Kade/BP_MHC_Kade.BP_MHC_Kade_C'}); flow(y1,ka); gc_=N(A_,{'ComponentClass':'/Script/HairStrandsCore.GroomComponent'},self=(ka,RV)); cg_=T.create_node(g,'cast GroomComponent',unreal.IntPoint(st['x'],0)); T.connect_pins(pin(gc_,RV,True),pin(cg_,'Object')); flow(ka,cg_)
  hw2=N('self.HairWet'); b5=T.create_node(g,brref,unreal.IntPoint(st['x'],0)); T.connect_pins(pin(hw2,'HairWet',True),pin(b5,'Condition')); flow(cg_,b5)
  for sv_,o_ in (('WetSim',tn),('DrySim','false' if tn=='true' else 'else')): vv=N('self.'+sv_); z=N('set GroomComponent.SimulationSettings',self=(cg_,'AsGroomComponent'),SimulationSettings=(vv,sv_)); flow(b5,z,o_)
  print('QQJ compile' ,list(T.compile_blueprint(b))); E.save_loaded_asset(b)
  A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
try:
  bp(mpc(),sound()); print('QQJ all ok')
except Exception: 
  for l in traceback.format_exc().splitlines(): print('QQJ',l[:210])
