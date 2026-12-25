import unreal,re,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
ns={}; exec(open(B+'kit.py').read(),ns); Kit=ns['Kit']; T=ns['T']; L=ns['L']; E=ns['E']; RV='ReturnValue'
AT=unreal.AssetToolsHelpers.get_asset_tools(); ML=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty
D='/Game/Merrow/Blueprints/'; AU='/Game/Merrow/Audio/'
def eye():
  p='/Game/Merrow/Materials/M_Detect'; m=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset('M_Detect','/Game/Merrow/Materials',unreal.Material,unreal.MaterialFactoryNew()); ML.delete_all_material_expressions(m)
  m.set_editor_property('blend_mode',unreal.BlendMode.BLEND_ADDITIVE); m.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('two_sided',True); m.set_editor_property('disable_depth_test',True)
  def X(c,**k):
    e=ML.create_material_expression(m,getattr(unreal,'MaterialExpression'+c))
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
  def cust(code,ins):
    e=X('Custom',code=code,output_type=unreal.CustomMaterialOutputType.CMOT_FLOAT3); l=[]
    for i in ins: q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
    e.set_editor_property('inputs',l)
    for i,s in ins.items(): ML.connect_material_expressions(s,'',e,i)
    return e
  uv=X('TextureCoordinate'); wx=X('WorldPosition',world_position_shader_offset=unreal.WorldPositionIncludedOffsets.WPT_EXCLUDE_ALL_SHADER_OFFSETS); ob=X('ObjectPositionWS'); d=X('Subtract'); ML.connect_material_expressions(wx,'',d,'A'); ML.connect_material_expressions(ob,'',d,'B')
  ML.connect_material_property(cust('float3 r=normalize(cross(float3(0,0,1),ResolvedView.ViewForward)); return r*(UV.x-0.5)*30.0+float3(0,0,1)*(0.5-UV.y)*30.0-L;',{'UV':uv,'L':d}),'',MP.MP_WORLD_POSITION_OFFSET)
  sp=lambda q,i: X('ScalarParameter',parameter_name=q,default_value=0.0,use_custom_primitive_data=True,primitive_data_index=i)
  c=cust('if(S<0.03) return 0; float2 p=(UV-0.5)*2.0; p.y=-p.y; float r=length(p); float ring=smoothstep(0.10,0.04,abs(r-0.78)); float a=frac(atan2(p.x,p.y)/6.2831853+1.0); float fill=step(a,saturate(S)); float3 col=Al>0.5?float3(1.0,0.06,0.03):lerp(float3(0.9,0.9,0.85),float3(1.0,0.42,0.05),saturate((S-0.2)*2.2)); float bar=smoothstep(0.13,0.07,abs(p.x))*step(-0.12,p.y)*step(p.y,0.48); float dotm=smoothstep(0.16,0.08,length(p-float2(0,-0.36))); return col*(ring*(0.18+0.95*fill)+(bar+dotm)*saturate(S*1.6)*(Al>0.5?1.4:0.8))*2.2;',{'UV':uv,'S':sp('Susp',0),'Al':sp('Alert',1)}); ML.connect_material_property(c,'',MP.MP_EMISSIVE_COLOR); ML.recompile_material(m); E.save_loaded_asset(m); return m

def att():
  p=AU+'ATT_Voice'
  a=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset('ATT_Voice',AU[:-1],unreal.SoundAttenuation,unreal.SoundAttenuationFactory())
  s=a.get_editor_property('attenuation'); s.set_editor_property('attenuation_shape_extents',unreal.Vector(500,0,0)); s.set_editor_property('falloff_distance',3200.0); a.set_editor_property('attenuation',s); E.save_loaded_asset(a)
def mats():
  f=unreal.load_asset('/Game/Merrow/Materials/M_Merrow_Flat')
  for n,c,r,m in (('MI_CaseBody',(0.052,0.032,0.020,1),0.46,0.0),('MI_CaseTrim',(0.34,0.33,0.31,1),0.30,1.0)):
    p='/Game/Merrow/Materials/'+n; i=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset(n,'/Game/Merrow/Materials',unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,f); ML.set_material_instance_vector_parameter_value(i,'Color',unreal.LinearColor(*c)); ML.set_material_instance_scalar_parameter_value(i,'Rough',r); ML.set_material_instance_scalar_parameter_value(i,'Metal',m); ML.update_material_instance(i); E.save_loaded_asset(i)
def brain():
  gb=unreal.load_asset(D+'BP_Guard'); gd_=unreal.get_default_object(L.generated_class(gb)); cis=gd_.get_editor_property('CharacterInputState'); tx=cis.export_text()
  sobj=[unreal.load_asset(q.split('.')[0]) for q in E.list_assets('/Game/Blueprints',True) if re.search('/S_[A-Za-z]*InputState[.]',q)]
  def st_(walk):
    t=re.sub('(WantsToWalk[^=]*)=(True|False)',lambda m:m.group(1)+'='+str(walk),tx); t=re.sub('(WantsToStrafe[^=]*)=(True|False)',lambda m:m.group(1)+'=False',t); s=cis.copy(); s.import_text(t); return s
  p=D+'BP_GuardBrain'
  if E.does_asset_exist(p): E.delete_asset(p)
  b=T.create(D[:-1],'BP_GuardBrain',unreal.Actor); k=Kit(b); V=k.V; N=k.N; F=k.F
  for n,ty in (('Susp','Float'),('WaitT','Float'),('CaughtT','Float'),('Alert','Boolean'),('Caught','Boolean'),('Inited','Boolean'),('GoB','Boolean'),('Off','Boolean'),('Inv','Boolean'),('VoiceT','Float'),('Last','Vector Structure'),('PA','Vector Structure'),('PB','Vector Structure'),('CanTD','Boolean'),('TD','Boolean'),('TDT','Float'),('FPrev','Boolean'),('Froze','Boolean'),('GF','Vector Structure'),('CF','Boolean'),('FTest','Boolean'),('GP','Vector Structure'),('KP','Vector Structure')): T.add_variable(b,n,ty)
  for n in ('FTest','Susp','Off'): L.set_blueprint_variable_instance_editable(b,n,True)
  stp=L.get_struct_type(sobj[0])
  for n in ('WalkState','RunState'): L.add_member_variable(b,n,stp)
  sl=k.comp(unreal.SpotLightComponent,'Torch')
  for a,v in (('absolute_location',True),('absolute_rotation',True),('intensity_units',unreal.LightUnits.CANDELAS),('intensity',230.0),('attenuation_radius',1700.0),('inner_cone_angle',9.0),('outer_cone_angle',25.0),('use_temperature',True),('temperature',5800.0),('volumetric_scattering_intensity',1.1),('source_radius',2.0)): sl.set_editor_property(a,v)
  for nm,mesh,mt in (('Eye','Plane',eye()),('TorchLens','Sphere',unreal.load_asset('/Game/Merrow/Materials/MI_Lamp'))):
    o=k.comp(unreal.StaticMeshComponent,nm); o.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/'+mesh)); o.set_material(0,mt); o.set_editor_property('absolute_location',True); o.set_editor_property('cast_shadow',False); o.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    if nm=='Eye': o.set_editor_property('bounds_scale',4.0)
    else: o.set_editor_property('relative_scale3d',unreal.Vector(0.035,0.035,0.035))
  L.compile_blueprint(b); d=unreal.get_default_object(L.generated_class(b))
  for n,v in (('PA',unreal.Vector(2950,470,100)),('PB',unreal.Vector(1900,470,100)),('GoB',False),('WalkState',st_(True)),('RunState',st_(False)),('Last',unreal.Vector(1500,470,100)),('VoiceT',-9.0)): d.set_editor_property(n,v)
  tick=T.add_event(b,'ReceiveTick',unreal.IntPoint(0,0)); k.cur=[(tick,'then')]; dt=(tick,'DeltaSeconds')
  pw=F('GameplayStatics.GetPlayerPawn'); gn=N('GameplayStatics.GetActorOfClass',{'ActorClass':D+'BP_Guard.BP_Guard_C'}); k.flow(gn)
  def body():
    gd=k.CAST('/Game/Blueprints/SandboxCharacter_CMC',(gn,RV)); now=F('KismetSystemLibrary.GetGameTimeInSeconds')
    def look():
      k.SET('Inited','true'); c=k.CAST('ChildActorComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.ChildActorComponent'},self=gd)); k.DO('ChildActorComponent.SetChildActorClass',{'InClass':D+'BP_GuardLook.BP_GuardLook_C'},self=c)
    k.IF(k.AND(k.GT(now,'1.5'),k.NOT(V('Inited'))),look)
    P=F('Actor.K2_GetActorLocation',self=pw); G=F('Actor.K2_GetActorLocation',self=gd); Df=F('Subtract_VectorVector',A=P,B=G); dist=F('VSize',A=Df); Dn=F('Normal',A=Df); Fw=F('Actor.GetActorForwardVector',self=gd); dot=F('Dot_VectorVector',A=Fw,B=Dn)
    def vo(n): k.SET('VoiceT',now); k.DO('GameplayStatics.PlaySoundAtLocation',{'Sound':AU+n+'.'+n,'VolumeMultiplier':'2.4','AttenuationSettings':AU+'ATT_Voice.ATT_Voice'},Location=G)
    tr=N('KismetSystemLibrary.LineTraceSingle',{'bIgnoreSelf':'true'},Start=F('Add_VectorVector',A=G,B=k.VEC(z='58.0')),End=F('Subtract_VectorVector',A=F('Add_VectorVector',A=P,B=k.VEC(z=k.MAP((k.N('KismetMathLibrary.BreakVector',InVec=P),'Z'),94.0,118.0,6.0,22.0))),B=F('Multiply_VectorFloat',{'B':'48.0'},A=Dn))); k.flow(tr)
    clear=k.NOT((tr,RV)); act=k.NOT(V('Off'))
    low=k.LT(F('CapsuleComponent.GetScaledCapsuleHalfHeight',self=k.CAST('CapsuleComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.CapsuleComponent'},self=pw))),'75.0')
    sees=F('BooleanOR',A=k.AND(k.GT(dot,'0.70'),k.LT(dist,F('SelectFloat',{'A':'620.0','B':'900.0'},bPickA=low)),clear),B=k.AND(k.LT(dist,'130.0'),k.GT(dot,'0.1'),clear)); sees=k.AND(sees,act,k.GT(now,'6.0'))
    pv=F('VSize',A=F('Actor.GetVelocity',self=pw)); wt=N('KismetMaterialLibrary.GetScalarParameterValue',{'Collection':'/Game/Merrow/Materials/MPC_Weather.MPC_Weather','ParameterName':'Rain'})
    if any(str(q.get_editor_property('name'))=='execute' for q in k.info(wt).get_editor_property('input_pins')): k.flow(wt)
    hears=k.AND(k.LT(dist,k.MUL(k.MAP(pv,290,585,0,640),F('Lerp',{'A':'1.0','B':'0.6'},Alpha=(wt,RV)))),act)
    rate=F('SelectFloat',A=k.MAP(dist,220,900,0.52,0.05),B=F('SelectFloat',{'A':'0.26','B':'-0.20'},bPickA=hears),bPickA=sees)
    rate=F('SelectFloat',{'A':'2.6'},B=rate,bPickA=k.AND(sees,k.LT(dist,'135.0')))
    k.SET('Susp',F('FClamp',{'Min':'0.0','Max':'1.2'},Value=k.ADD(V('Susp'),k.MUL(rate,dt)))); k.SET('Last',F('SelectVector',A=P,B=V('Last'),bPickA=F('BooleanOR',A=sees,B=hears)))
    k.IF(k.AND(F('GreaterEqual_DoubleDouble',{'B':'1.0'},A=V('Susp')),k.NOT(V('Alert'))),lambda:(k.SET('Alert','true'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_Spotted.S_Spotted','VolumeMultiplier':'0.75'}),vo('VO_g2')))
    k.SET('Alert',k.AND(V('Alert'),k.GT(V('Susp'),'0.4'))); hot=k.GT(V('Susp'),'0.35')
    k.IF(k.AND(hot,k.NOT(V('Inv'))),lambda:(k.SET('Inv','true'),k.IF(k.AND(k.NOT(V('Alert')),k.GT(k.SUB(now,V('VoiceT')),'4.0')),lambda:vo('VO_g1'))))
    k.IF(k.AND(k.LT(V('Susp'),'0.12'),V('Inv'),act),lambda:(k.SET('Inv','false'),vo('VO_g3')))
    goal=F('SelectVector',A=V('Last'),B=F('SelectVector',A=V('PB'),B=V('PA'),bPickA=V('GoB')),bPickA=hot); tg=F('Multiply_VectorVector',A=F('Subtract_VectorVector',A=goal,B=G),B=k.VEC('1.0','1.0')); far=k.AND(k.NOT(V('TD')),k.GT(F('VSizeXY',A=tg),'85.0'),act,k.NOT(V('Caught'))); dr=F('Normal',A=tg)
    gy=(N('KismetMathLibrary.BreakVector',InVec=G),'Y')
    def mv():
      lo=F('Add_VectorVector',A=G,B=k.VEC(z='-45.0')); t2=N('KismetSystemLibrary.SphereTraceSingle',{'bIgnoreSelf':'true','Radius':'26.0'},Start=F('Add_VectorVector',A=lo,B=F('Multiply_VectorFloat',{'B':'45.0'},A=dr)),End=F('Add_VectorVector',A=lo,B=F('Multiply_VectorFloat',{'B':'150.0'},A=dr))); k.flow(t2)
      side=k.VEC('0.0',k.MAP(k.SUB(gy,'470.0'),-30.0,30.0,1.6,-1.6)); dd=F('SelectVector',A=F('Normal',A=F('Add_VectorVector',A=dr,B=side)),B=dr,bPickA=k.AND((t2,RV),k.GT(dist,'130.0'))); k.DO('Pawn.AddMovementInput',{'ScaleValue':'1.0'},self=gd,WorldDirection=dd)
    k.IF(far,mv)
    k.SET('WaitT',F('SelectFloat',{'A':'0.0'},B=k.ADD(V('WaitT'),dt),bPickA=F('BooleanOR',A=far,B=hot)))
    k.IF(k.GT(V('WaitT'),'4.2'),lambda:(k.SET('GoB',k.NOT(V('GoB'))),k.SET('WaitT','0.0')))
    ST='set /Game/Blueprints/SandboxCharacter_CMC.CharacterInputState'
    k.IF(V('Alert'),lambda:k.DO(ST,self=gd,CharacterInputState=V('RunState')),lambda:k.DO(ST,self=gd,CharacterInputState=V('WalkState')))
    mc=k.CAST('SkeletalMeshComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=gd))
    lp=F('Add_VectorVector',A=F('Add_VectorVector',A=F('SceneComponent.GetSocketLocation',{'InSocketName':'spine_05'},self=mc),B=F('Multiply_VectorFloat',{'B':'21.0'},A=Fw)),B=k.VEC(z='2.0'))
    aim=F('SelectVector',A=F('Add_VectorVector',A=Dn,B=k.VEC(z='0.02')),B=F('Add_VectorVector',A=Fw,B=k.VEC(z='-0.17')),bPickA=k.AND(sees,hot))
    k.DO('SceneComponent.K2_SetWorldLocationAndRotation',self=V('Torch'),NewLocation=lp,NewRotation=F('MakeRotFromX',X=aim)); k.DO('SceneComponent.K2_SetWorldLocation',self=V('TorchLens'),NewLocation=F('Subtract_VectorVector',A=lp,B=F('Multiply_VectorFloat',{'B':'3.0'},A=Fw)))
    k.DO('SceneComponent.K2_SetWorldLocation',self=V('Eye'),NewLocation=F('Add_VectorVector',A=G,B=k.VEC(z='122.0'))); k.DO('PrimitiveComponent.SetCustomPrimitiveDataFloat',{'DataIndex':'0'},self=V('Eye'),Value=V('Susp')); k.DO('PrimitiveComponent.SetCustomPrimitiveDataFloat',{'DataIndex':'1'},self=V('Eye'),Value=F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=V('Alert')))
    # paired moves: Kade takes him from behind, or he drops Kade when he catches him
    TA='/Game/Characters/UEFN_Mannequin/Animations/Interactions/Takedowns/M_relaxed_takedown_stand_'; pc=F('GameplayStatics.GetPlayerController'); pm=k.CAST('SkeletalMeshComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=pw)); inst=lambda m: F('SkeletalMeshComponent.GetAnimInstance',self=m)
    def play(m,n,bo='0.3'): k.DO('AnimInstance.PlaySlotAnimationAsDynamicMontage',{'Asset':(TA+n+'_.M_relaxed_takedown_stand_'+n+'_') if n!='B_V' else '/Game/Merrow/Anim/A_GuardFall.A_GuardFall','SlotNodeName':'DefaultSlot','BlendInTime':'0.12','BlendOutTime':bo},self=inst(m))
    flat=lambda v: F('Normal',A=F('Multiply_VectorVector',A=v,B=k.VEC('1.0','1.0'))); zP=(N('KismetMathLibrary.BreakVector',InVec=P),'Z'); bG=N('KismetMathLibrary.BreakVector',InVec=G)
    def place(off,yawv):
      q=N('KismetMathLibrary.BreakVector',InVec=F('Add_VectorVector',A=G,B=off)); k.DO('Actor.K2_TeleportTo',self=pw,DestLocation=k.VEC((q,'X'),(q,'Y'),zP),DestRotation=F('MakeRotFromX',X=yawv))
    k.SET('CanTD',k.AND(k.AND(k.LT(dist,'215.0'),k.LT(dot,'-0.2'),clear),k.AND(act,k.NOT(V('Alert')),k.NOT(V('TD')))))
    fd=lambda: k.OR(F('PlayerController.IsInputKeyDown',{'Key':'F'},self=pc),V('FTest'))
    def take():
      k.SET('GF',flat(Fw)); k.SET('TD','true'); k.SET('Off','true'); k.SET('CanTD','false'); k.DO('PlayerController.SetIgnoreMoveInput',{'bNewMoveInput':'true'},self=pc); k.DO('CharacterMovementComponent.StopMovementImmediately' if False else 'MovementComponent.StopMovementImmediately',self=(N('Character.CharacterMovement',self=gd),'CharacterMovement'))
      k.SET('GP',G); k.SET('KP',P); play(pm,'B_A'); play(mc,'B_V','0.0'); k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_Struggle.S_Struggle','VolumeMultiplier':'1.0'})
    k.IF(k.AND(V('CanTD'),fd(),k.NOT(V('FPrev'))),take); k.SET('FPrev',fd())
    k.SET('TDT',F('SelectFloat',{'B':'0.0'},A=k.ADD(V('TDT'),dt),bPickA=V('TD')))
    mu=lambda a,f: F('Multiply_VectorFloat',A=a,B=f) if not isinstance(f,str) else F('Multiply_VectorFloat',{'B':f},A=a); ad=lambda a,q: F('Add_VectorVector',A=a,B=q)
    def follow(tm,fw,lf,face,ez):
      q=N('KismetMathLibrary.BreakVector',InVec=F('VLerp',A=V('KP'),B=ad(V('GP'),ad(mu(V('GF'),fw),mu(F('Cross_VectorVector',{'B':'0,0,1'},A=V('GF')),lf))),Alpha=k.MAP(tm,0.0,ez,0.0,1.0))); k.DO('Actor.K2_TeleportTo',self=pw,DestLocation=k.VEC((q,'X'),(q,'Y'),zP),DestRotation=F('MakeRotFromX',X=face))
    k.IF(k.AND(V('TD'),k.LT(V('TDT'),'4.2')),lambda:follow(V('TDT'),k.MAP(V('TDT'),0.0,3.1,-91.0,-26.0),k.MAP(V('TDT'),0.0,3.1,0.0,25.0),V('GF'),.22))
    def freeze(): k.SET('Froze','true'); k.DO('PrimitiveComponent.SetCollisionProfileName',{'InCollisionProfileName':'Ragdoll','bUpdateOverlaps':'true'},self=mc); k.DO('PrimitiveComponent.SetCollisionResponseToChannel',{'Channel':'ECC_Pawn','NewResponse':'ECR_Ignore'},self=mc); k.DO('PrimitiveComponent.SetCollisionResponseToChannel',{'Channel':'ECC_Camera','NewResponse':'ECR_Ignore'},self=mc); k.DO('PrimitiveComponent.SetSimulatePhysics',{'bSimulate':'true'},self=mc); k.DO('SkeletalMeshComponent.SetAllBodiesPhysicsBlendWeight' if False else 'SkeletalMeshComponent.SetAllBodiesSimulatePhysics',{'bNewSimulate':'true'},self=mc); cp=k.CAST('CapsuleComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.CapsuleComponent'},self=gd)); [k.DO('PrimitiveComponent.SetCollisionResponseToChannel',{'Channel':c_,'NewResponse':'ECR_Ignore'},self=cp) for c_ in ('ECC_Pawn','ECC_Camera','ECC_Visibility')]; [k.DO('SceneComponent.SetVisibility',{'bNewVisibility':'false'},self=V(c_)) for c_ in ('Torch','TorchLens','Eye')]
    k.IF(k.AND(k.GT(V('TDT'),'2.74'),k.NOT(V('Froze'))),freeze)
    k.IF(k.AND(k.GT(V('TDT'),'4.3'),k.NOT(V('CF'))),lambda:(k.SET('CF','true'),k.DO('PlayerController.ResetIgnoreMoveInput',self=pc),k.DO('AnimInstance.StopSlotAnimation',{'InBlendOutTime':'0.4','SlotNodeName':'DefaultSlot'},self=inst(pm))))
    def got():
      k.SET('Caught','true'); k.SET('GF',flat(Df)); vo('VO_t1'); k.DO('PlayerController.SetIgnoreMoveInput',{'bNewMoveInput':'true'},self=pc); k.DO('Actor.K2_SetActorRotation',{'bTeleportPhysics':'true'},self=gd,NewRotation=F('MakeRotFromX',X=V('GF'))); k.SET('GP',G); k.SET('KP',P); play(mc,'F_A'); play(pm,'F_V','0.0'); k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_Struggle.S_Struggle','VolumeMultiplier':'1.0'})
    k.IF(k.AND(V('Alert'),k.LT(dist,'165.0'),k.OR(clear,k.LT(dist,'125.0')),k.NOT(V('Caught')),act),got)
    k.SET('CaughtT',F('SelectFloat',{'B':'0.0'},A=k.ADD(V('CaughtT'),dt),bPickA=V('Caught')))
    k.IF(V('Caught'),lambda:follow(V('CaughtT'),k.MAP(V('CaughtT'),0.7,1.88,131.0,256.0),'0.0',mu(V('GF'),'-1.0'),.2))
    k.IF(k.AND(k.GT(V('CaughtT'),'1.35'),k.NOT(V('CF'))),lambda:(k.SET('CF','true'),k.DO('PlayerCameraManager.StartCameraFade',{'FromAlpha':'0.0','ToAlpha':'1.0','Duration':'0.45','bHoldWhenFinished':'true','bShouldFadeAudio':'false'},self=F('GameplayStatics.GetPlayerCameraManager'))))
    LV={'LevelName':'/Game/Merrow/Maps/L_OldQuay'}; k.IF(k.GT(V('CaughtT'),'2.4'),lambda:k.IF(k.GT((N('KismetMathLibrary.BreakVector',InVec=P),'X'),'2050.0'),lambda:k.DO('GameplayStatics.OpenLevel',dict(LV,Options='retry?cp')),lambda:k.DO('GameplayStatics.OpenLevel',dict(LV,Options='retry'))))
  k.IF(k.AND(F('KismetSystemLibrary.IsValid',Object=pw),F('KismetSystemLibrary.IsValid',Object=(gn,RV))),body)
  print('QT brain',list(T.compile_blueprint(b))); E.save_loaded_asset(b)
def run(): att(); mats(); brain()
