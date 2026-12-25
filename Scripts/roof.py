import unreal,math,random,json,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
ns={}; exec(open(B+'kit.py').read(),ns); Kit=ns['Kit']; T=ns['T']; L=ns['L']; E=ns['E']; RV='ReturnValue'
D='/Game/Merrow/Blueprints/'; AU='/Game/Merrow/Audio/'; V=unreal.Vector; Ro=unreal.Rotator
HEAD=(24,0,141)
#        t0    t1    cam from              cam to               look from        look to          fov0 fov1 shake
SHOTS=[(2.4,10.2,(1750,-1150,980),(1500,-1420,900),(0,0,70),(10,10,85),46,15,1.0),
       (10.2,16.6,(132,160,122),(112,172,126),(2,16,133),(4,14,133),29,26,.25),
       (16.6,25.2,(186,-46,128),(122,-20,138),(24,3,141),(24,1,141),25,23,.20)]
SUB=[(3.1,9.0,'NEWSREADER','You\u2019re looking at live pictures from the roof of the Merrow Exchange.'),(6.6,9.4,'NEWSREADER','The man they call Nightjar... is on his knees.'),(10.9,13.4,'','Look up. The whole city\u2019s watching.'),(14.3,16.0,'','Say your name.'),(19.7,21.2,'KADE','Four days ago...'),(21.2,23.7,'KADE','I delivered parcels.')]
def hud():
  if E.does_asset_exist(D+'BP_ColdHUD'): E.delete_asset(D+'BP_ColdHUD')
  h=T.create(D[:-1],'BP_ColdHUD',unreal.HUD); T.add_variable(h,'Time','Float'); k=Kit(h); ev=T.add_event(h,'ReceiveDrawHUD',unreal.IntPoint(0,0)); k.cur=[(ev,'then')]
  sx=k.F('Conv_IntToDouble',InInt=(ev,'SizeX')); sy=k.F('Conv_IntToDouble',InInt=(ev,'SizeY')); sc=k.F('Divide_DoubleDouble',{'B':'1080.0'},A=sy); UI='/Game/Merrow/UI/F_UI.F_UI'; TI='/Game/Merrow/UI/F_Title.F_Title'; t=lambda:k.V('Time')
  col=lambda r,g,b,a: k.F('MakeColor',{'R':str(r),'G':str(g),'B':str(b),'A':a}) if isinstance(a,str) else k.F('MakeColor',{'R':str(r),'G':str(g),'B':str(b)},A=a)
  X=lambda f: k.MUL(sx,str(f)); Yy=lambda f: k.MUL(sy,str(f)); px=lambda v: k.MUL(sc,str(v))
  def text(s,x,y,c,scale,font=UI,center=False,shadow=None):
    sl=k.MUL(sc,scale); v={'Font':font,'Text':s}
    if center: z=k.N('HUD.GetTextSize',dict(v),Scale=sl); x=k.SUB(x,k.MUL((z,'OutWidth'),'0.5'))
    if shadow: k.DO('HUD.DrawText',dict(v),TextColor=shadow,ScreenX=k.ADD(x,px(2.0)),ScreenY=k.ADD(y,px(2.0)),Scale=sl)
    k.DO('HUD.DrawText',dict(v),TextColor=c,ScreenX=x,ScreenY=y,Scale=sl)
  rect=lambda c,x,y,w,h_: k.DO('HUD.DrawRect',RectColor=c,ScreenX=x,ScreenY=y,ScreenW=w,ScreenH=h_)
  btw=lambda a,b: k.AND(k.GT(t(),str(a)),k.LT(t(),str(b)))
  wh=lambda a: k.F('MakeColor',{'R':'1.0','G':'1.0','B':'1.0'},A=a) if not isinstance(a,str) else k.F('MakeColor',{'R':'1.0','G':'1.0','B':'1.0','A':a})
  def tex(n,x,y,w,h_,a): k.DO('HUD.DrawTexture',{'Texture':'/Game/Merrow/UI/T/U_%s.U_%s'%(n,n),'TextureU':'0.0','TextureV':'0.0','TextureUWidth':'1.0','TextureVHeight':'1.0','BlendMode':'BLEND_Translucent','Scale':'1.0'},ScreenX=x,ScreenY=y,ScreenW=w,ScreenH=h_,TintColor=wh(a))
  io=lambda a,b,f=.4: k.MUL(k.MAP(t(),a,a+f,0.0,1.0),k.MAP(t(),b-f,b,1.0,0.0))
  k.IF(btw(2.4,10.2),lambda:(tex('live',X(.05),Yy(.07),px(330.0),px(56.0),'1.0'),tex('news',X(.05),Yy(.80),px(1700.0),px(168.0),io(3.2,10.3,.35))))
  def bars(): rect(col(0,0,0,'1.0'),X(0),Yy(0),sx,Yy(.105)); rect(col(0,0,0,'1.0'),X(0),Yy(.895),sx,Yy(.106))
  k.IF(btw(10.2,25.0),bars)
  bl=k.F('FMax',A=k.MAP(t(),2.2,2.9,1.0,0.0),B=k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=k.GT(t(),'25.0'))); k.DO('HUD.DrawRect',{'ScreenX':'0.0','ScreenY':'0.0'},RectColor=col(0,0,0,bl),ScreenW=sx,ScreenH=sy)
  mid=lambda n,w,h_,y,a: tex(n,k.SUB(X(.5),px(w/2.0)),k.SUB(Yy(y),px(h_/2.0)),px(float(w)),px(float(h_)),a)
  k.IF(btw(.3,2.4),lambda:mid('sun',1200,120,.5,io(.3,2.4)))
  for a,b,n,y in ((3.1,7.9,'cn1',.735),(7.95,9.4,'cn2',.735),(10.9,13.4,'cg1',.835),(14.3,15.9,'cg2',.835),(19.7,21.1,'ck1',.835),(21.2,23.4,'ck2',.835)): k.IF(btw(a,b),lambda:mid(n,1600,90,y,'1.0'))
  k.IF(btw(25.75,31.2),lambda:mid('title',1920,420,.47,k.MUL(k.MAP(t(),25.75,25.95,0.0,1.0),k.MAP(t(),30.2,31.2,1.0,0.0))))
  k.IF(btw(31.6,34.2),lambda:mid('four',1200,120,.5,io(31.6,34.2,.6)))
  k.IF(btw(3.5,24.0),lambda:tex('skip',X(.85),Yy(.03),px(240.0),px(48.0),k.MAP(t(),7.0,8.0,.75,0.0)))
  print('QR hud',list(T.compile_blueprint(h))); E.save_loaded_asset(h)
def pistol():
  if E.does_asset_exist(D+'BP_Pistol'): E.delete_asset(D+'BP_Pistol')
  b=T.create(D[:-1],'BP_Pistol',unreal.Actor); k=Kit(b); k.comp(unreal.SceneComponent,'Gun'); BS='/Engine/BasicShapes/'; dk='/Game/Merrow/Materials/MI_GunMetal'; gr='/Game/Merrow/Materials/MI_GunGrip'
  for i,(m,mt,l,s,r) in enumerate((('Cube',dk,(6.2,0,5.6),(.185,.026,.028),(0,0,0)),('Cube',gr,(5.6,0,3.55),(.165,.023,.016),(0,0,0)),('Cube',gr,(-.6,0,-1.4),(.045,.026,.095),(-14,0,0)),('Cylinder',dk,(15.6,0,5.7),(.013,.013,.012),(90,0,0)),('Cylinder',gr,(15.75,0,5.7),(.0085,.0085,.0125),(90,0,0)),('Cube',dk,(14.4,0,7.25),(.008,.004,.006),(0,0,0)),('Cube',dk,(-2.2,0,7.25),(.008,.014,.006),(0,0,0)),('Cube',gr,(4.9,0,.55),(.05,.007,.005),(0,0,0)),('Cube',gr,(7.2,0,1.7),(.006,.007,.028),(8,0,0)),('Cube',dk,(4.0,0,1.7),(.005,.006,.02),(-12,0,0)),('Cube',dk,(-3.5,0,6.2),(.012,.008,.018),(-25,0,0)),('Cube',gr,(-2.0,0,5.6),(.004,.0275,.022),(0,0,0)),('Cube',gr,(-.9,0,5.6),(.004,.0275,.022),(0,0,0)),('Cube',gr,(.2,0,5.6),(.004,.0275,.022),(0,0,0)))):
    o=k.comp(unreal.StaticMeshComponent,'G%d'%i,'Gun'); o.set_static_mesh(unreal.load_asset(BS+m)); o.set_material(0,unreal.load_asset(mt)); o.set_editor_property('relative_location',V(*l)); o.set_editor_property('relative_scale3d',V(*s)); o.set_editor_property('relative_rotation',Ro(r[1],r[0],r[2])); o.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
  print('QR pistol',list(T.compile_blueprint(b))); E.save_loaded_asset(b)
def logic():
  if E.does_asset_exist(D+'BP_ColdOpen'): E.delete_asset(D+'BP_ColdOpen')
  b=T.create(D[:-1],'BP_ColdOpen',unreal.Actor)
  for n,ty in (('Time','Float'),('T0','Float'),('Inited','Boolean'),('Snd','Boolean'),('Go','Boolean'),('Puff','Float'),('BKade','SkeletalMeshComponent Object Reference'),('BGuard','SkeletalMeshComponent Object Reference'),('Kade','Actor Object Reference'),('Guard','Actor Object Reference'),('Gun','Actor Object Reference'),('Beam','Actor Object Reference'),('Beacon','Actor Object Reference')): T.add_variable(b,n,ty); L.set_blueprint_variable_instance_editable(b,n,True)
  for i in range(3): T.add_variable(b,'Cam%d'%i,'CineCameraActor Object Reference'); L.set_blueprint_variable_instance_editable(b,'Cam%d'%i,True)
  k=Kit(b); br=k.comp(unreal.StaticMeshComponent,'Breath'); br.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Plane')); br.set_material(0,unreal.load_asset('/Game/Merrow/Materials/M_Breath')); br.set_editor_property('absolute_location',True); br.set_editor_property('cast_shadow',False); br.set_editor_property('bounds_scale',5.0); br.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); L.compile_blueprint(b); unreal.get_default_object(L.generated_class(b)).set_editor_property('Puff',9.0)
  tick=T.add_event(b,'ReceiveTick',unreal.IntPoint(0,0)); k.cur=[(tick,'then')]; dt=(tick,'DeltaSeconds'); t=lambda:k.V('Time'); pc=k.F('GameplayStatics.GetPlayerController')
  def init():
    k.SET('Inited','true'); k.SET('T0',k.F('GameplayStatics.GetRealTimeSeconds')); k.DO('PlayerController.ClientSetHUD',{'NewHUDClass':D+'BP_ColdHUD.BP_ColdHUD_C'},self=pc); k.DO('PlayerController.SetIgnoreMoveInput',{'bNewMoveInput':'true'},self=pc); k.DO('PlayerController.SetIgnoreLookInput',{'bNewLookInput':'true'},self=pc)
    for who,cl,an in (('Kade','/Game/MetaHumans/MHC_Kade/BP_MHC_Kade','A_KadeKneel'),('Guard',D+'BP_GuardLook','A_Gunman')):
      c=k.CAST(cl,k.V(who)); k.SET('B'+who,(k.N(cl+'.Body',self=c),'Body')); k.DO('SkeletalMeshComponent.PlayAnimation',{'NewAnimToPlay':'/Game/Merrow/Anim/%s.%s'%(an,an),'bLooping':'false'},self=k.V('B'+who)); k.DO('SkeletalMeshComponent.SetPlayRate',{'Rate':'0.0'},self=k.V('B'+who))
    g=json.load(open(B+'gun.json')); r=unreal.Quat(*g['q']).rotator()
    k.DO('Actor.K2_AttachToComponent',{'SocketName':'hand_r','LocationRule':'SnapToTarget','RotationRule':'SnapToTarget','ScaleRule':'KeepWorld'},self=k.V('Gun'),Parent=k.V('BGuard'))
    k.DO('Actor.K2_SetActorRelativeLocation',{'NewRelativeLocation':'%f,%f,%f'%tuple(g['p'])},self=k.V('Gun')); k.DO('Actor.K2_SetActorRelativeRotation',{'NewRelativeRotation':'%f,%f,%f'%(r.pitch,r.yaw,r.roll)},self=k.V('Gun'))
  k.IF(k.NOT(k.V('Inited')),init)
  k.SET('Time',k.SUB(k.F('GameplayStatics.GetRealTimeSeconds'),k.V('T0')))
  k.IF(k.AND(k.GT(t(),'0.3'),k.NOT(k.V('Snd'))),lambda:(k.SET('Snd','true'),k.SET('T0',k.F('GameplayStatics.GetRealTimeSeconds')),k.SET('Time','0.0'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_ColdOpen.S_ColdOpen','VolumeMultiplier':'1.35'})))
  hc=k.CAST(D+'BP_ColdHUD',k.F('PlayerController.GetHUD',self=pc)); k.DO('set '+D+'BP_ColdHUD.Time',self=hc,Time=t())
  for who in ('Kade','Guard'):
    m=k.V('B'+who); k.DO('SkeletalMeshComponent.SetPosition',{'bFireNotifies':'false'},self=m,InPos=k.F('FMin',{'B':'25.9'},A=t()))
    if who=='Kade': mouth=k.F('SceneComponent.GetSocketLocation',{'InSocketName':'head'},self=m)
  for i,(a,z,c0,c1,l0,l1,f0,f1,sh) in enumerate(SHOTS):
    def shot():
      cam=k.V('Cam%d'%i); u=k.MAP(t(),a,z,0.0,1.0); e=k.F('Ease',{'FunctionResult' if False else 'EasingFunc':'SinusoidalInOut'},Alpha=u) if False else u
      vv=lambda q: k.VEC(*[str(float(x)) for x in q])
      sw=lambda f1_,f2_,am: k.MUL(k.ADD(k.F('Sin',A=k.MUL(t(),str(f1_))),k.MUL(k.F('Sin',A=k.MUL(t(),str(f2_))),'0.6')),str(am*sh))
      pos=k.F('Add_VectorVector',A=k.F('VLerp',A=vv(c0),B=vv(c1),Alpha=u),B=k.VEC(sw(1.3,3.1,1.2 if i else 9),sw(1.7,2.7,1.2 if i else 9),sw(2.1,4.3,.9 if i else 7)))
      lk=k.F('Add_VectorVector',A=k.F('VLerp',A=vv(l0),B=vv(l1),Alpha=u),B=k.VEC(sw(.9,2.3,1.2 if i else 11),sw(1.1,2.9,1.2 if i else 11),sw(1.5,3.7,1.0 if i else 8)))
      k.DO('Actor.K2_SetActorLocationAndRotation',self=cam,NewLocation=pos,NewRotation=k.F('FindLookAtRotation',Start=pos,Target=lk))
      cc=k.CAST('CineCameraComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/CinematicCamera.CineCameraComponent'},self=cam)); k.DO('CineCameraComponent.SetFieldOfView',self=cc,InFieldOfView=k.MAP(k.F('Sqrt',A=u) if i==0 else u,0.0,1.0,f0,f1))
      k.DO('PlayerController.SetViewTargetWithBlend',{'BlendTime':'0.0'},self=pc,NewViewTarget=cam)
    k.IF(k.AND(k.GT(t(),str(a if i else -1.0)),k.LT(t(),str(z))),shot)
  # breath puffs
  k.SET('Puff',k.ADD(k.V('Puff'),dt))
  for a in (10.7,12.9,15.3,17.5,19.05,20.0,21.65,22.4,23.7): 
    k.IF(k.AND(k.GT(t(),str(a)),k.LT(t(),str(a+.12))),lambda:(k.SET('Puff','0.0'),k.DO('SceneComponent.K2_SetWorldLocation',self=k.V('Breath'),NewLocation=k.F('Add_VectorVector',A=mouth,B=k.VEC('17.0','0.0','-1.0')))))
  k.DO('PrimitiveComponent.SetCustomPrimitiveDataFloat',{'DataIndex':'0'},self=k.V('Breath'),Value=k.F('FMin',{'B':'1.6'},A=k.V('Puff')))
  # helicopter light wanders, tower light blinks
  bp=k.VEC(k.ADD('900.0' if False else k.MUL(k.F('Sin',A=k.MUL(t(),'0.5')),'60.0'),'950.0'),k.ADD(k.MUL(k.F('Cos',A=k.MUL(t(),'0.41')),'70.0'),'-620.0'),k.ADD(k.MUL(k.F('Sin',A=k.MUL(t(),'0.8')),'20.0'),'1180.0'))
  tg=k.VEC(k.MUL(k.F('Sin',A=k.MUL(t(),'1.9')),'22.0'),k.ADD(k.MUL(k.F('Sin',A=k.MUL(t(),'1.43')),'24.0'),'12.0'),'80.0'); k.DO('Actor.K2_SetActorLocationAndRotation',self=k.V('Beam'),NewLocation=bp,NewRotation=k.F('FindLookAtRotation',Start=bp,Target=tg))
  lc=k.CAST('LightComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.LightComponent'},self=k.V('Beacon'))); k.DO('LightComponent.SetIntensity',self=lc,NewIntensity=k.MAP(k.F('Sin',A=k.MUL(t(),'2.6')),.2,.8,10.0,850.0))
  sk=k.F('PlayerController.IsInputKeyDown',{'Key':'SpaceBar'},self=pc)
  k.IF(k.AND(k.OR(k.GT(t(),'34.6'),k.AND(sk,k.GT(t(),'0.5'))),k.NOT(k.V('Go'))),lambda:(k.SET('Go','true'),k.DO('GameplayStatics.OpenLevel',{'LevelName':'/Game/Merrow/Maps/L_OldQuay'})))
  print('QR logic',list(T.compile_blueprint(b))); E.save_loaded_asset(b)
def gm():
  p=D+'BP_ColdGM'
  if E.does_asset_exist(p): return
  b=T.create(D[:-1],'BP_ColdGM',unreal.GameModeBase); L.compile_blueprint(b); unreal.get_default_object(L.generated_class(b)).set_editor_property('default_pawn_class',None); L.compile_blueprint(b); E.save_loaded_asset(b)
def ground(X0,X1,Y0,Y1):
  import math; st=13.0; nx,ny=int((X1-X0)/st),int((Y1-Y0)/st)
  def h(i,j): return math.modf(math.sin(i*127.1+j*311.7)*43758.5453)[0]%1.0
  def n(x,y): i,j=math.floor(x),math.floor(y); f,g=x-i,y-j; f=f*f*(3-2*f); g=g*g*(3-2*g); return (h(i,j)*(1-f)+h(i+1,j)*f)*(1-g)+(h(i,j+1)*(1-f)+h(i+1,j+1)*f)*g
  steps=[]; 
  for a,b,l,ph in ((-420,300,24,0),(-190,60,9,1),(330,-260,16,0)):
    for q in range(l): u=q/float(l); steps.append((a*(1-u)+(-40 if a<0 else 40)*u+(9 if q%2 else -9),b*(1-u)+30*u+(7 if q%2 else -7)))
  vs=[]; ts=[]; uv=[]
  for j in range(ny+1):
    for i in range(nx+1):
      x,y=X0+i*st,Y0+j*st; r=math.hypot(x,y); e=min(x-X0,X1-x,y-Y0,Y1-y)
      # wind-blown ridges, drifts against the walls, a trampled patch where they stand
      z=5+15*n(x/210+3,y/330)+7*n(x/70+y/160,y/95+5)+2.4*n(x/24,y/40+9)+max(0,1-e/170.0)**1.6*(26+30*n(x/140,y/140+20))
      tr=max(0,1-(r/190.0)**2); z=z*(1-.88*tr)+tr*(1.0+4.0*n(x/17,y/17)+2.5*n(x/8,y/8+4))
      for a,b in steps:
        d=math.hypot(x-a,(y-b))
        if d<19: z-=7.5*(1-(d/19)**2)*(1-tr*.5)
      vs.append(unreal.Vector(x,y,max(z,.4))); uv.append(unreal.Vector2D(x/200,y/200))
  for j in range(ny):
    for i in range(nx): a=j*(nx+1)+i; ts+= [unreal.IntVector(a,a+nx+1,a+1),unreal.IntVector(a+1,a+nx+1,a+nx+2)]
  dm=unreal.DynamicMesh(); bf=unreal.GeometryScriptSimpleMeshBuffers(); bf.set_editor_property('vertices',vs); bf.set_editor_property('triangles',ts); bf.set_editor_property('uv0',uv)
  unreal.GeometryScript_MeshEdits.append_buffers_to_mesh(dm,bf,0); unreal.GeometryScript_Normals.set_per_vertex_normals(dm); 
  p='/Game/Merrow/Kits/SM_RoofSnow'
  if E.does_asset_exist(p): E.delete_asset(p)
  o=unreal.GeometryScriptCreateNewStaticMeshAssetOptions(); r=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm,p,o); m=r[0] if isinstance(r,tuple) else r; print('QR snow mesh',m,len(vs)); E.save_asset(p,False); return unreal.load_asset(p)
def level():
  LV='/Game/Merrow/Maps/L_Rooftop'; LE=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem); R=random.Random(5)
  if E.does_asset_exist(LV): 
    LE.load_level(LV); A.destroy_actors([a for a in A.get_all_level_actors() if a.actor_has_tag('merrow')])
  else: LE.new_level(LV)
  M=lambda n:unreal.load_asset('/Game/Merrow/Materials/'+n); BS='/Engine/BasicShapes/'; cube,cyl,sph,cone,plane=[unreal.load_asset(BS+n) for n in ('Cube','Cylinder','Sphere','Cone','Plane')]
  ms={}
  for p in E.list_assets('/Game/Merrow/Kits',True):
    a=unreal.load_asset(p.split('.')[0])
    if isinstance(a,unreal.StaticMesh): ms.setdefault(p.split('/')[4],{})[a.get_name()[-1]]=a
  snow,dark,iron,cityM=M('M_Snow'),M('MI_Dark'),M('MI_Iron'),M('M_City')
  def put(m,x,y,z,yaw=0,sc=(1,1,1),mat=None,f='Roof',sh=True,pit=0,rol=0):
    a=A.spawn_actor_from_object(m,V(x,y,z),Ro(rol,pit,yaw)); a.set_actor_scale3d(V(*sc)); a.tags=['merrow']; a.set_folder_path(f); c=a.static_mesh_component
    if mat: c.set_material(0,mat)
    if not sh: c.set_cast_shadow(False)
    return a
  def lit(cls,x,y,z,r=Ro(0,0,0),f='Lights'): a=A.spawn_actor_from_class(cls,V(x,y,z),r); a.tags=['merrow']; a.set_folder_path(f); return a
  def light(cls,x,y,z,lm,rad,col,r=Ro(0,0,0),vol=1.0,cd=False,shadow=True):
    a=lit(cls,x,y,z,r); c=a.get_component_by_class(unreal.LightComponent); c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.CANDELAS if cd else unreal.LightUnits.LUMENS); c.set_intensity(lm); c.set_attenuation_radius(rad); c.set_light_color(unreal.LinearColor(*col,1)); c.set_volumetric_scattering_intensity(vol); c.set_cast_shadows(shadow); return a
  # roof
  X0,X1,Y0,Y1=-900,1000,-800,900; cx,cy=(X0+X1)/2,(Y0+Y1)/2; w,d=X1-X0,Y1-Y0
  put(cube,cx,cy,-50,0,(w/100,d/100,1),snow); put(cube,cx,cy,-2060,0,((w-8)/100,(d-8)/100,40),cityM)
  for yaw,x,y,l in ((0,X0,Y0,w),(180,X1,Y1,w),(90,X1,Y0,d),(-90,X0,Y1,d)):
    q=0; c_,s_=math.cos(math.radians(yaw)),math.sin(math.radians(yaw))
    while q<l-10: put(ms['Trim']['3'],x+c_*q,y+s_*q,18,yaw,(1,1,1.1)); put(ms['Trim']['3'],x+c_*(q+300),y+s_*(q+300),18,yaw+180,(1,1,1.1)); q+=300
    mx,my=x+c_*l/2,y+s_*l/2; put(cube,mx,my,8,yaw,(l/100,.5,.8),M('MI_Curb')); put(cube,mx,my,77,yaw,(l/100+.3,.62,.10),snow)
  put(ground(X0+20,X1-20,Y0+20,Y1-20),0,0,0,0,(1,1,1),snow)
  # stair hut
  hx,hy=-620,430
  for i,(yaw,x,y) in enumerate(((0,hx-200,hy-160),(90,hx+200,hy-160),(180,hx+200,hy+240),(-90,hx-200,hy+240))): put(ms['Brick1']['1'],x,y,0,yaw,(1,1,.95),f='Hut')
  put(cube,hx,hy+40,296,0,(4.5,4.5,.22),M('MI_Curb'),'Hut'); put(cube,hx,hy+40,312,0,(4.6,4.6,.14),snow,'Hut'); put(cube,hx+204,hy+30,108,0,(.06,1.0,2.15),M('MI_CaseBody'),'Hut'); put(ms['WallLight'][list(ms['WallLight'])[0]],hx+216,hy+30,245,-90,(1.9,1.9,1.9),f='Hut'); light(unreal.PointLight,hx+262,hy+30,238,700,900,(1,.55,.24),vol=1.6)
  # plant, pipes, mast, tank
  for x,y,yw,s in ((-560,-420,8,(1.9,1.3,1.25)),(-300,-600,0,(1.5,1.1,1.0)),(420,640,4,(2.2,1.4,1.3)),(760,-560,-6,(1.3,1.3,1.1))):
    put(cube,x,y,s[2]*50+14,yw,s,iron,'Plant'); put(cube,x,y,s[2]*100+18,yw,(s[0]+.05,s[1]+.05,.12),snow,'Plant')
    for j in range(9): put(cube,x+math.cos(math.radians(yw))*(j-4)*s[0]*10.5,y-s[1]*50-1.5,s[2]*50+14,yw,(.03,.03,s[2]*.8),M('MI_CaseTrim'),'Plant',False)
  for y,l in ((250,9),(268,9)): put(cyl,-300,y,20,0,(.11,.11,l),iron,'Plant',True,90,0)
  for i in range(6): put(cube,-700+i*170,259,8,0,(.1,.5,.16),iron,'Plant',False)
  mx,my=-720,-560
  for dx,dy in ((0,0),(60,0),(0,60),(60,60)): put(cyl,mx+dx,my+dy,420,0,(.07,.07,8.4),iron,'Mast')
  for i in range(8):
    z=60+i*100
    for x,y,yw in ((mx+30,my,0),(mx+30,my+60,0),(mx,my+30,90),(mx+60,my+30,90)): put(cube,x,y,z,yw,(.62,.03,.03),iron,'Mast',False); put(cube,x,y,z+50,yw,(1.1,.025,.025),iron,'Mast',False,60 if i%2 else -60)
  put(cyl,mx+30,my+30,960,0,(.05,.05,3),iron,'Mast'); put(sph,mx+30,my+30,1112,0,(.2,.2,.2),M('MI_Beacon'),'Mast',False); beacon=light(unreal.PointLight,mx+30,my+30,1090,2600,2600,(1,.05,.02),vol=1.2)
  put(cyl,620,560,240,0,(2.6,2.6,2.2),dark,'Tank'); put(cone,620,560,400,0,(2.9,2.9,1.0),snow,'Tank')
  for a_ in range(4): put(cyl,620+95*math.cos(a_*1.571+.785),560+95*math.sin(a_*1.571+.785),65,0,(.1,.1,1.4),iron,'Tank')
  # city
  n=0
  while n<330:
    an=R.uniform(0,6.283); r=2300+20000*R.random()**1.5; x,y=r*math.cos(an),r*math.sin(an); bw,bd=R.uniform(8,20),R.uniform(8,20); top=R.uniform(-1500,150) if R.random()<.86 else R.uniform(200,1500)
    if r<4200: top=min(top,-350)
    h=(top+4200)/100; put(cube,x,y,top-h*50,R.choice((0,0,90,12,-18)),(bw,bd,h),cityM,'City',False); n+=1
  put(cube,0,0,-4200,0,(600,600,1),dark,'City',False)
  for i in range(26): an=R.uniform(0,6.283); r=R.uniform(2200,9000); light(unreal.PointLight,r*math.cos(an),r*math.sin(an),-3300,26000,3800,(1,.50,.22),vol=.5,shadow=False)
  # the whole city is watching
  for x,y,z,yw,s in ((-300,5200,350,-90,1.0),(-4700,900,420,0,1.0),(-3900,4300,150,-48,.8),(3600,4300,60,-130,.7),(-1500,-5400,420,82,1.0),(-4300,-2600,240,30,.75)):
    c_,s_=math.cos(math.radians(yw)),math.sin(math.radians(yw)); W,H=2300*s,1294*s; put(cube,x-c_*320,y-s_*320,z-1500,yw,(5.6,W/100+3,H/100+30),cityM,'Screens',False); put(cube,x,y,z,yw,(.4,W/100+.8,H/100+.8),dark,'Screens',False); put(cube,x+c_*24,y+s_*24,z,yw,(.04,W/100,H/100),M('M_LiveScreen'),'Screens',False)
    a=light(unreal.RectLight,x+c_*60,y+s_*60,z,5000,5000,(.75,.85,1),Ro(0,0,yw),vol=.25,shadow=False); a.get_component_by_class(unreal.RectLightComponent).set_editor_property('source_width',W)
  sc=lit(unreal.SceneCapture2D,900,-820,420,unreal.MathLibrary.find_look_at_rotation(V(900,-820,420),V(0,15,85)),'Game'); q=sc.capture_component2d; q.set_editor_property('texture_target',M('RT_Live')); q.set_editor_property('fov_angle',19.0); q.set_editor_property('capture_source',unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR); q.set_editor_property('capture_every_frame',True)
  # people
  k=A.spawn_actor_from_object(unreal.load_asset('/Game/MetaHumans/MHC_Kade/BP_MHC_Kade'),V(0,0,-7.5),Ro(0,0,-90)); g=json.load(open(B+'gun.json')); yw=-34.0; c_,s_=math.cos(math.radians(yw)),math.sin(math.radians(yw)); mz=g['muzzle']; ax,ay=mz[1],-mz[0]; tip=(5,14)
  gx,gy=tip[0]-(ax*c_-ay*s_),tip[1]-(ax*s_+ay*c_); u=A.spawn_actor_from_object(unreal.load_asset(D+'BP_GuardLook'),V(gx,gy,-5),Ro(0,0,yw-90)); print('QR gunman at',round(gx),round(gy),'muzzle z',round(mz[2]))
  for a,an in ((k,'A_KadeKneel'),(u,'A_Gunman')):
    a.tags=['merrow']; a.set_folder_path('People')
    for c in a.get_components_by_class(unreal.SkeletalMeshComponent):
      if c.get_name()=='Body': c.set_editor_property('component_tags',['BodyA']); c.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE); c.override_animation_data(unreal.load_asset('/Game/Merrow/Anim/'+an),False,True,0.0,0.0); body=c
      if a==k and c.get_name()=='SkeletalMesh': c.set_overlay_material(M('M_SnowCover'))
      if a==u and c.get_name() not in ('Body','Face'): c.set_overlay_material(M('M_SnowCover'))
  p=A.spawn_actor_from_object(unreal.load_asset(D+'BP_Pistol'),V(0,0,0)); p.tags=['merrow']; p.set_folder_path('People');
  # light
  beam=light(unreal.SpotLight,950,-620,1180,2600,4200,(.80,.90,1.0),vol=.9,cd=True); sp=beam.get_component_by_class(unreal.SpotLightComponent); sp.set_inner_cone_angle(8.5); sp.set_outer_cone_angle(12.5); sp.set_editor_property('source_radius',14.0)
  rim=light(unreal.SpotLight,-260,330,330,160,1100,(1,.50,.20),unreal.MathLibrary.find_look_at_rotation(V(-260,330,330),V(0,10,115)),vol=.2,cd=True); rim.get_component_by_class(unreal.SpotLightComponent).set_outer_cone_angle(30)
  fl=light(unreal.RectLight,230,-190,150,26,700,(.62,.76,1.0),unreal.MathLibrary.find_look_at_rotation(V(230,-190,150),V(5,0,125)),vol=0.0,cd=False,shadow=False); fr=fl.get_component_by_class(unreal.RectLightComponent); fr.set_editor_property('source_width',120); fr.set_editor_property('source_height',90)
  fill2=light(unreal.RectLight,150,150,175,60,420,(.66,.80,1.0),unreal.MathLibrary.find_look_at_rotation(V(150,150,175),V(20,4,138)),vol=0.0,shadow=False); f2=fill2.get_component_by_class(unreal.RectLightComponent); f2.set_editor_property('source_width',90); f2.set_editor_property('source_height',70)
  m=lit(unreal.DirectionalLight,0,0,2500,Ro(0,-40,150)); c=m.light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity(.5); c.set_volumetric_scattering_intensity(.15); c.set_light_color(unreal.LinearColor(.5,.66,1,1)); c.set_editor_property('atmosphere_sun_light',False)
  s=lit(unreal.SkyLight,0,0,2500); c=s.light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property('source_type',unreal.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP); c.set_editor_property('cubemap',unreal.load_asset('/Engine/MapTemplates/Sky/DaylightAmbientCubemap')); c.set_intensity(.05); c.set_volumetric_scattering_intensity(.1); c.set_light_color(unreal.LinearColor(.45,.6,1,1))
  f=lit(unreal.ExponentialHeightFog,0,0,-2600); c=f.component; c.set_fog_density(.016); c.set_fog_height_falloff(.055); c.set_volumetric_fog(True); c.set_volumetric_fog_extinction_scale(.7); c.set_volumetric_fog_distance(7000); c.set_fog_inscattering_color(unreal.LinearColor(.011,.014,.023,1)); c.set_volumetric_fog_scattering_distribution(.35)
  pp=lit(unreal.PostProcessVolume,0,0,0); pp.set_editor_property('unbound',True); st=pp.settings
  for a_,b_ in (('auto_exposure_method',unreal.AutoExposureMethod.AEM_MANUAL),('auto_exposure_apply_physical_camera_exposure',False),('auto_exposure_bias',-1.4),('white_temp',5900.0),('bloom_intensity',.75),('vignette_intensity',.55),('film_grain_intensity',.25),('motion_blur_amount',.35)): st.set_editor_property('override_'+a_,True); st.set_editor_property(a_,b_)
  pp.set_editor_property('settings',st)
  for i,rad in ((1,.55),(2,2.2),(3,7.0),(4,26.0)):
    a=put(cyl,0,0,300,0,(rad*2,rad*2,(5,14,36,90)[i-1]),M('MI_Snow%d'%i),'Snow',False); c=a.static_mesh_component; c.set_bounds_scale(400); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
  # cameras
  hd=lit(unreal.TargetPoint,HEAD[0]+4,HEAD[1],HEAD[2]-3,f='Game'); co=A.spawn_actor_from_object(unreal.load_asset(D+'BP_ColdOpen'),V(0,0,200)); co.tags=['merrow']; co.set_folder_path('Game')
  for i,ap in enumerate((11.0,2.8,2.0)):
    c=lit(unreal.CineCameraActor,*SHOTS[i][2],f='Game'); q=c.get_cine_camera_component(); fo=q.get_editor_property('focus_settings'); fo.set_editor_property('focus_method',unreal.CameraFocusMethod.TRACKING); tr=fo.get_editor_property('tracking_focus_settings'); tr.set_editor_property('actor_to_track',hd); fo.set_editor_property('tracking_focus_settings',tr); q.set_editor_property('focus_settings',fo); q.set_editor_property('current_aperture',ap); co.set_editor_property('Cam%d'%i,c)
  for n_,v_ in (('Kade',k),('Guard',u),('Gun',p),('Beam',beam),('Beacon',beacon)): co.set_editor_property(n_,v_)
  lit(unreal.PlayerStart,0,0,-3000,f='Game'); w_=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); w_.get_world_settings().set_editor_property('default_game_mode',unreal.load_asset(D+'BP_ColdGM').generated_class())
  print('QR level',len(A.get_all_level_actors())); LE.save_current_level()
def mats():
  AT=unreal.AssetToolsHelpers.get_asset_tools(); ML=unreal.MaterialEditingLibrary; f=unreal.load_asset('/Game/Merrow/Materials/M_Merrow_Flat')
  for n,c,r,m,g in (('MI_GunMetal',(.035,.037,.042,1),.33,.9,0),('MI_GunGrip',(.012,.012,.013,1),.6,.0,0),('MI_Beacon',(.1,0,0,1),.4,0,25)):
    p='/Game/Merrow/Materials/'+n; i=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset(n,'/Game/Merrow/Materials',unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,f); ML.set_material_instance_vector_parameter_value(i,'Color',unreal.LinearColor(*c)); ML.set_material_instance_scalar_parameter_value(i,'Rough',r); ML.set_material_instance_scalar_parameter_value(i,'Metal',m)
    if g: ML.set_material_instance_vector_parameter_value(i,'Glow',unreal.LinearColor(1,.06,.03,1)); ML.set_material_instance_scalar_parameter_value(i,'GlowAmt',float(g))
    ML.update_material_instance(i); E.save_loaded_asset(i)
def go(fs):
  for f in fs:
    try: f()
    except Exception:
      for l in traceback.format_exc().splitlines(): print('QR',f.__name__,l[:300])
  print('QR DONE')
