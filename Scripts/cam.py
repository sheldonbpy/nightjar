import unreal
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
ns={}; exec(open(B+'kit.py').read(),ns); Kit=ns['Kit']; T=ns['T']; L=ns['L']; E=ns['E']; RV='ReturnValue'; D='/Game/Merrow/Blueprints/'
def run():
  if E.does_asset_exist(D+'BP_Cam'): E.delete_asset(D+'BP_Cam')
  b=T.create(D[:-1],'BP_Cam',unreal.Actor); k=Kit(b); V=k.V; F=k.F
  c=k.comp(unreal.CameraComponent,'View'); c.set_editor_property('constrain_aspect_ratio',False)
  for n,ty in (('On','Boolean'),('Indoor','Float'),('Tight','Float'),('Piv','Vector Structure'),('Dist','Float'),('Side','Float'),('Fov','Float'),('Hit','Float'),('Snap','Boolean'),('Tm','Float'),('Spd','Float'),('Cr','Float'),('Kick','Float'),('Hid','Boolean')): T.add_variable(b,n,ty)
  L.compile_blueprint(b); d=unreal.get_default_object(L.generated_class(b)); tk=d.get_editor_property('primary_actor_tick'); tk.set_editor_property('tick_group',unreal.TickingGroup.TG_POST_PHYSICS); d.set_editor_property('primary_actor_tick',tk)
  for n,v in (('Snap',True),('Dist',220.0),('Side',46.0),('Fov',66.0),('Hit',220.0)): d.set_editor_property(n,v)
  tick=T.add_event(b,'ReceiveTick',unreal.IntPoint(0,0)); k.cur=[(tick,'then')]; dt=(tick,'DeltaSeconds'); pw=F('GameplayStatics.GetPlayerPawn'); pc=F('GameplayStatics.GetPlayerController')
  ad=lambda a,q: F('Add_VectorVector',A=a,B=q); mu=lambda a,f: F('Multiply_VectorFloat',{'B':f},A=a) if isinstance(f,str) else F('Multiply_VectorFloat',A=a,B=f); it=lambda cur,tg,sp: F('FInterpTo',{'InterpSpeed':str(sp)},Current=cur,Target=tg,DeltaTime=dt)
  def body():
    k.SET('Tm',k.ADD(V('Tm'),dt)); loc=F('Actor.K2_GetActorLocation',self=pw); cp=k.CAST('CapsuleComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.CapsuleComponent'},self=pw)); low=k.LT(F('CapsuleComponent.GetScaledCapsuleHalfHeight',self=cp),'75.0')
    k.SET('Spd',it(V('Spd'),F('VSizeXY',A=F('Actor.GetVelocity',self=pw)),5.0)); k.SET('Cr',it(V('Cr'),F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=low),6.0))
    # the point he pivots round: just above the shoulders, eased so steps and stairs never jolt
    pv=ad(loc,k.VEC('0.0','0.0',F('Lerp',{'A':'46.0','B':'34.0'},Alpha=V('Cr')))); xy=F('VInterpTo',{'InterpSpeed':'13.0'},Current=V('Piv'),Target=pv,DeltaTime=dt); bz=k.N('KismetMathLibrary.BreakVector',InVec=xy); z2=it((k.N('KismetMathLibrary.BreakVector',InVec=V('Piv')),'Z'),(k.N('KismetMathLibrary.BreakVector',InVec=pv),'Z'),7.0)
    k.SET('Piv',F('SelectVector',A=pv,B=k.VEC((bz,'X'),(bz,'Y'),z2),bPickA=V('Snap')))
    run=k.MAP(V('Spd'),380.0,570.0,0.0,1.0); lp=lambda a,q,al: F('Lerp',{'B':str(q)},A=a,Alpha=al) if not isinstance(a,float) else F('Lerp',{'A':str(a),'B':str(q)},Alpha=al)
    k.SET('Dist',it(V('Dist'),lp(lp(lp(lp(205.0,262.0,run),182.0,V('Cr')),138.0,V('Indoor')),165.0,V('Tight')),3.2))
    k.SET('Side',it(V('Side'),lp(lp(lp(47.0,30.0,run),52.0,V('Cr')),40.0,V('Indoor')),3.2))
    k.SET('Fov',it(V('Fov'),lp(lp(lp(lp(66.0,75.0,run),62.0,V('Cr')),70.0,V('Indoor')),60.0,V('Tight')),3.6))
    # breathing hand-held drift, a little step bob when he runs
    sn=lambda f,ph=0.0: F('Sin',A=k.ADD(k.MUL(V('Tm'),str(f)),str(ph))); amp=k.MAP(V('Spd'),0.0,560.0,0.0,1.0)
    rp=k.ADD(k.ADD(k.MUL(sn(.83),'0.16'),k.MUL(sn(1.91,1.0),'0.09')),k.MUL(k.MUL(sn(11.2),amp),'0.16')); ry=k.ADD(k.ADD(k.MUL(sn(.61,2.0),'0.20'),k.MUL(sn(1.47),'0.10')),k.MUL(k.MUL(sn(5.6,.6),amp),'0.17')); rr=k.ADD(k.MUL(sn(.47,.5),'0.12'),k.MUL(k.MUL(sn(5.6),amp),'0.14'))
    cr=k.N('KismetMathLibrary.BreakRotator',InRot=F('Pawn.GetControlRotation',self=pw)); rot=F('MakeRotator',Pitch=k.ADD((cr,'Pitch'),rp),Yaw=k.ADD((cr,'Yaw'),ry),Roll=rr); fw=F('GetForwardVector',InRot=rot); rt=F('GetRightVector',InRot=rot)
    org=V('Piv'); want=ad(ad(org,mu(rt,V('Side'))),k.VEC('0.0','0.0','13.0'))
    TR='KismetSystemLibrary.SphereTraceSingle'; TV={'bIgnoreSelf':'true','TraceChannel':'TraceTypeQuery2','Radius':'13.0'}
    def tr(a,q): 
      ar=k.N('KismetArrayLibrary.Array_Get') if False else None; n=k.N(TR,TV,Start=a,End=q); k.flow(n); h=k.N('GameplayStatics.BreakHitResult',Hit=(n,'OutHit')); return n,h
    n1,h1=tr(org,want); shp=F('SelectVector',A=(h1,'Location'),B=want,bPickA=(n1,RV)); en=F('Subtract_VectorVector',A=shp,B=mu(fw,V('Dist'))); n2,h2=tr(shp,en)
    free=F('SelectFloat',A=(h2,'Distance'),B=V('Dist'),bPickA=(n2,RV)); k.SET('Hit',F('SelectFloat',A=free,B=it(V('Hit'),free,4.5),bPickA=k.OR(k.LT(free,V('Hit')),V('Snap')))); k.SET('Snap','false')
    k.DO('Actor.K2_SetActorLocationAndRotation',self=F('ActorComponent.GetOwner',self=V('View')),NewLocation=F('Subtract_VectorVector',A=shp,B=mu(fw,F('FMax',{'B':'24.0'},A=V('Hit')))),NewRotation=rot); k.DO('CameraComponent.SetFieldOfView',self=V('View'),InFieldOfView=V('Fov'))
    cm=F('GameplayStatics.GetPlayerCameraManager'); k.DO('set PlayerCameraManager.ViewPitchMin',{'ViewPitchMin':'-52.0'},self=cm); k.DO('set PlayerCameraManager.ViewPitchMax',{'ViewPitchMax':'48.0'},self=cm)
    k.IF(k.AND(V('On'),F('NotEqual_ObjectObject',A=F('Controller.GetViewTarget' if False else 'PlayerCameraManager.GetOwningPlayerController',self=cm) if False else F('Actor.GetOwner',self=pw),B=pw)) if False else V('On'),lambda:(k.SET('On','false'),k.SET('Snap','true'),k.DO('PlayerController.SetViewTargetWithBlend',{'BlendTime':'1.3','BlendFunc':'VTBlend_Cubic','BlendExp':'2.0'},self=pc,NewViewTarget=F('ActorComponent.GetOwner',self=V('View')))))
  k.IF(F('KismetSystemLibrary.IsValid',Object=pw),body); print('QT cam',list(T.compile_blueprint(b))); E.save_loaded_asset(b)
