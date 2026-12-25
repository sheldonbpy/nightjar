
import unreal,math,random
FT0=5.0
def run(fresh=False):
  E=unreal.EditorAssetLibrary; V=unreal.Vector; Ro=unreal.Rotator; R=random.Random(7)
  L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
  if fresh: L.new_level('/Game/Merrow/Maps/L_OldQuay')
  else:
    old=[a for a in A.get_all_level_actors() if a.actor_has_tag('merrow')]
    if old: A.destroy_actors(old)
  ms={}
  for p in E.list_assets('/Game/Merrow/Kits',True):
    a=unreal.load_asset(p.split('.')[0])
    if isinstance(a,unreal.StaticMesh): ms.setdefault(p.split('/')[4],{})[a.get_name()[-1]]=a
  one=lambda k:list(ms[k].values())[0]
  M=lambda n:unreal.load_asset('/Game/Merrow/Materials/'+n)
  cube=unreal.load_asset('/Engine/BasicShapes/Cube'); cyl=unreal.load_asset('/Engine/BasicShapes/Cylinder'); cone=unreal.load_asset('/Engine/BasicShapes/Cone'); sph=unreal.load_asset('/Engine/BasicShapes/Sphere')
  def put(m,x,y,z,yaw=0,sc=(1,1,1),mat=None,f='Street',shadow=True):
    a=A.spawn_actor_from_object(m,V(x,y,z),Ro(0,0,yaw)); a.set_actor_scale3d(V(*sc)); a.tags=['merrow']; a.set_folder_path(f)
    c=a.static_mesh_component
    if mat: c.set_material(0,mat)
    if not shadow: c.set_cast_shadow(False)
    return a
  def lit(cls,x,y,z,rot=Ro(0,0,0),f='Lights'):
    a=A.spawn_actor_from_class(cls,V(x,y,z),rot); a.tags=['merrow']; a.set_folder_path(f); return a
  def wid(m): return round(m.get_bounding_box().max.x)
  glass,dark,iron,warm,cool,lamp=[M(n) for n in ('MI_Glass','MI_Dark','MI_Iron','MI_WinWarm','MI_WinCool','MI_Lamp')]
  def building(name,ox,oy,yaw,floors,roof,skip=False):
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); W=lambda lx,ly:(ox+lx*c-ly*s, oy+lx*s+ly*c)
    z=0; total=0
    for fi,(kit,seq) in enumerate(floors):
      x=0; h=0
      for i in seq:
        m=ms[kit][i]; b=m.get_bounding_box(); w=wid(m); px,py=W(x,0)
        if skip and fi==0 and i=='3': x+=w; h=round(b.max.z); continue
        put(m,px,py,z,yaw,f='Buildings/'+name); h=round(b.max.z)
        if w>=300:
          r=R.random(); mat=warm if (r<0.34 or (kit=='Shop' and r<0.6)) else cool if r<0.40 else glass
          px,py=W(x+w/2,-44 if kit in('Shop','Brick4') else -30); put(cube,px,py,z+h/2,yaw,((w-20)/100,0.02,(h-10)/100),mat,'Buildings/'+name,False)
        x+=w
      total=max(total,x); z+=h
    if roof!='none':
      x=0; t=ms['Trim']; seq=[]
      while total-x>=300: seq.append((t['3'],x)); x+=300
      while total-x>=50: seq.append((t['0'],x)); x+=50
      for m,xx in seq: px,py=W(xx,0); put(m,px,py,z,yaw,f='Buildings/'+name)
      zt=z+52
    if roof=='green':
      x=0; r=ms['Roof']; k=0; wa,wb,wc=wid(r['0']),wid(r['1']),wid(r['2'])
      while total-x>=min(wa,wb,wc):
        m=r['0'] if (k%2==0 and total-x>=wa) else r['1'] if total-x>=wb else r['0'] if total-x>=wa else r['2']
        px,py=W(x,0); put(m,px,py,zt,yaw,f='Buildings/'+name); x+=wid(m); k+=1
    top=zt if roof!='none' else z
    zb=300 if skip else 0; px,py=W(total/2,-360 if not skip else -500); put(cube,px,py,(top+zb)/2-2,yaw,((total-4)/100,6.0 if not skip else 9.4,(top-zb-4)/100),dark,'Buildings/'+name)
    return total
  # layout
  rb=one('Road').get_bounding_box(); K=1.15; rl=(rb.max.y-rb.min.y)*K; rw=(rb.max.x-rb.min.x)*K
  Y1=221.0; Y2=Y1+rw-10; YN=Y2+Y1; LEN=4300
  print('QQS road',round(rl),round(rw),round(rb.max.z),'north',round(YN))
  S1=[('Shop','012'),('Stone2','100'),('Stone2','001')]; S2=[('BrickBase','302'),('Brick1','232'),('Brick1','323')]
  S3=[('Shop','20'),('Stone2','01'),('Stone2','10'),('Stone2','01')]; S4=[('BrickBase','23'),('Brick1','32'),('Brick1','12')]
  x=0
  for n,f,r in (('Cooper St Stores',S1,'green'),('Tar Works',S2,'trim'),('Quay Chambers',S3,'green'),('Rope Loft',S4,'trim')): x+=building(n,x,0,0,f,r)
  LEN=x
  x=LEN
  N1=[('BrickBase','032'),('Brick1','323'),('Brick1','232'),('Brick1','323')]
  for n,f,r in (('Chandlery',N1,'trim'),('Old Exchange',S3,'green'),('Gull Row',S4,'trim'),('Harbour Stores',S1,'green')): x-=building(n,x,YN,180,f,r)
  F=[('BrickBase','232'),('Brick1','333'),('Brick1','232')]
  building('Bonded Warehouse',LEN,-140,90,F,'trim',True); building('Customs Yard',0,YN+140,-90,F,'trim')
  # ground
  n=int(math.ceil(LEN/(rl-6))); step=rl-26
  for i in range(n): put(one('Road'),i*step+(rb.max.y if i%2==0 else -rb.min.y)*K,Y1-5+(-rb.min.x if i%2==0 else rb.max.x)*K,0,90 if i%2==0 else -90,(K,K,1),f='Ground')
  put(cube,LEN/2,YN/2,-60,0,(LEN/100+4,YN/100+4,1),dark,'Ground')
  cb=one('Curb')
  for i in range(int(LEN/200)+1):
    put(cb,i*200,Y1-31,3,0,f='Ground'); put(cb,i*200+200,Y2+31,3,180,f='Ground')
  pav=M('MI_Pavement') or M('MI_Curb')
  for y in (Y1-31-95,Y2+31+95): put(cube,LEN/2,y,-35,0,(LEN/100,1.92,1),pav,'Ground')
  # lamp posts
  k=0; x=350
  while x<LEN-40:
    if 2000<x<2560: x+=620; k+=1; continue
    x=min(x,LEN-230)
    y=Y1-55 if k%2==0 else Y2+55
    put(cyl,x,y,35,0,(0.26,0.26,0.4),iron,'Lamps'); put(cyl,x,y,200,0,(0.1,0.1,3.4),iron,'Lamps'); put(sph,x,y,58,0,(0.24,0.24,0.18),iron,'Lamps'); put(cyl,x,y,368,0,(0.3,0.3,0.05),iron,'Lamps')
    put(cyl,x,y,392,0,(0.2,0.2,0.4),lamp,'Lamps',False); put(cone,x,y,426,0,(0.46,0.46,0.26),iron,'Lamps',False)
    for q in range(4): an=math.pi/4+q*math.pi/2; put(cyl,x+15*math.cos(an),y+15*math.sin(an),392,0,(0.02,0.02,0.44),iron,'Lamps',False)
    p=lit(unreal.PointLight,x,y,380); c=p.point_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.LUMENS); c.set_intensity(860); c.set_attenuation_radius(1150); c.set_use_temperature(True); c.set_temperature(2900); c.set_source_radius(12); c.set_volumetric_scattering_intensity(1.6)
    k+=1; x+=620
  # covered passage
  XA,XB=2080,2480; Z0=430; f='Buildings/Passage'; bk=ms['Brick1']; tr=ms['Trim']
  for yaw,ox,oy,sg in ((90,XA,-35,1),(-90,XB,YN+35,-1)):
    q=0
    for i in '0200300':
      m=bk[i]; w=wid(m); py=oy+q if yaw==90 else oy-q; put(m,ox,py,Z0,yaw,f=f)
      if w>=300: put(cube,ox+sg*34,py+(w/2 if yaw==90 else -w/2),Z0+150,yaw,((w-20)/100,0.02,2.9),warm if i=='3' else glass,f,False)
      q+=w
      if q>=YN+60: break
    q=0
    while q<YN+40: m=tr['3']; put(m,ox,oy+q if yaw==90 else oy-q,Z0+300,yaw,f=f); q+=300
  put(cube,(XA+XB)/2,YN/2,Z0+180,0,((XB-XA-90)/100,(YN+60)/100,3.4),dark,f)
  put(cube,(XA+XB)/2,YN/2,Z0+4,0,((XB-XA-20)/100,(YN+60)/100,0.1),M('MI_Curb'),f)
  for i in range(5): put(cube,XA+22+i*(XB-XA-44)/4,YN/2,Z0-13,0,(0.18,(YN+60)/100,0.28),iron,f)
  for x in (XA+22,XB-22):
    for y in (36,YN-36): put(cube,x,y,(Z0-28)/2,0,(0.34,0.34,(Z0-28)/100),iron,f); put(cube,x,y,32,0,(0.52,0.52,0.36),M('MI_Curb'),f)
  for x in (XA+100,XB-100):
    put(cyl,x,YN/2,Z0-40,0,(0.03,0.03,0.5),iron,f,False); put(cone,x,YN/2,Z0-62,0,(0.42,0.42,0.16),iron,f,False); put(sph,x,YN/2,Z0-74,0,(0.13,0.13,0.15),lamp,f,False)
    p=lit(unreal.PointLight,x,YN/2,Z0-92); c=p.point_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.LUMENS); c.set_intensity(620); c.set_attenuation_radius(900); c.set_use_temperature(True); c.set_temperature(3000); c.set_source_radius(8); c.set_cast_shadows(x<XA+150)
  wb=A.spawn_actor_from_object(unreal.load_asset('/Game/Merrow/Blueprints/BP_Weather'),V(400,YN/2,100)); wb.tags=['merrow']; wb.set_folder_path('Game')
  # door lights
  wl=one('WallLight')
  for x,y,yaw in ((700,34,0),(1500,18,0),(3560,18,0),(LEN-700,YN-34,180),(LEN-1500,YN-18,180)):
    put(wl,x,y,330,yaw,(1.7,1.7,1.7),f='Lamps'); d=1 if yaw==0 else -1
    p=lit(unreal.PointLight,x,y+d*45,318); c=p.point_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.LUMENS); c.set_intensity(150); c.set_attenuation_radius(520); c.set_use_temperature(True); c.set_temperature(3000); c.set_cast_shadows(False)
  # end lights
  for x,yaw,sg in ((LEN-18,90,-1),(18,-90,1)):
    for dy in (-150,150): put(wl,x,YN/2+dy,345,yaw,(1.9,1.9,1.9),f='Lamps')
    p=lit(unreal.PointLight,x+sg*60,YN/2,350); c=p.point_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.LUMENS); c.set_intensity(230); c.set_attenuation_radius(760); c.set_use_temperature(True); c.set_temperature(2900); c.set_source_length(260); c.set_cast_shadows(False)
  # props
  br=one('Barrel'); cr=one('Crate')
  for x,y,z,w,m in ((1420,75,16,10,br),(1505,62,16,70,br),(1460,130,16,35,br),(1980,60,15,12,cr),(2045,66,15,-20,cr),(2010,62,47,30,cr),(3900,70,16,0,br),(3960,95,15,25,cr),(900,YN-65,16,0,br),(980,YN-70,15,15,cr),(982,YN-68,47,-8,cr),(2650,YN-60,16,80,br),(2725,YN-75,16,120,br)): put(m,x,y,z,w,f='Props')
  # cover to hide behind: all of it about 120 cm, higher than Kade's head when he is down
  wood=M('MI_CartWood')
  def crates(x,y,rows,yaw=0):
    q=random.Random(int(x)); w=54
    for i,n in enumerate(rows):
      for j in range(n): put(cr,x+q.uniform(-3,3),y+(i-(len(rows)-1)/2)*w,3+j*31.2,yaw+q.choice((0,180))+q.uniform(-5,5),(1.08,1.0,1),f='Cover')
  def barrels(x,y,ps):
    for i,(dx,dy) in enumerate(ps): put(br,x+dx,y+dy,3,37*i+20,(1.1,1.1,1.24),f='Cover')
  def cart(x,y,yaw):
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); W=lambda a_,b_:(x+a_*c-b_*s,y+a_*s+b_*c)
    def b_(lx,ly,z,sx,sy,sz,m=wood,pit=0): px,py=W(lx,ly); o=put(cube,px,py,z,yaw,(sx/100,sy/100,sz/100),m,'Cover'); return o
    b_(0,0,58,84,186,7); 
    for sd in (-1,1):
      for k_ in range(4): b_(sd*41,0,68+k_*14.5,3.5,186,12.5)
      for k_ in range(3): b_(sd*43.5,-80+k_*80,84,3,8,60,iron)
      px,py=W(0,sd*98); o=put(cyl,px,py,42,yaw,(.84,.84,.06),wood,'Cover'); o.set_actor_rotation(Ro(90,0,yaw),False); o=put(cyl,px,py,42,yaw,(.9,.9,.035),iron,'Cover'); o.set_actor_rotation(Ro(90,0,yaw),False)
    for ly in (-91,91):
      for k_ in range(4): b_(0,ly,68+k_*14.5,80,3.5,12.5)
    b_(0,0,24,8,150,8,iron); b_(0,0,12,8,8,24,iron)
    for i in range(5): px,py=W(-14+i*7,-62+i*31); put(cr,px,py,62+(i%2)*2,yaw+i*17,(.95,.95,1.25),f='Cover')
  def wall(x,y,l):
    n=l/300.0
    for z in (3,54): put(ms['Trim']['3'],x-2,y-l/2,z,90,(n,.45,1.0),f='Cover'); put(ms['Trim']['3'],x+2,y+l/2,z,-90,(n,.45,1.0),f='Cover')
    put(cube,x,y,60,0,(.3,l/100-.04,1.1),M('MI_Curb'),'Cover'); put(cube,x,y,113,0,(.62,l/100+.1,.12),M('MI_Curb'),'Cover')
  crates(640,322,(4,4)); barrels(640,322,((-4,88),)); 
  cart(1085,650,4)
  crates(1500,318,(3,4,4),0); put(br,1452,300,3,60,(1.1,1.1,1.24),f='Cover')
  barrels(1850,640,((0,-78),(4,-2),(-3,76))); put(cr,1803,612,3,24,f='Cover')
  crates(2290,322,(4,4,3)); 
  barrels(2720,640,((2,-80),(-4,2),(3,84))); crates(2776,604,(3,2)); put(cr,2676,684,3,24,f='Cover')
  cart(3130,318,-5)
  barrels(3560,640,((0,-40),(5,38))); crates(3557,735,(4,)); 
  fg={}; exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/flat.py',encoding='utf-8').read(),fg)
  def point(x,y,z,lm,rad,temp,vol=1.0,rad_=8,**kw):
    a=lit(unreal.PointLight,x,y,z); c=a.point_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.LUMENS); c.set_intensity(lm); c.set_attenuation_radius(rad); c.set_use_temperature(True); c.set_temperature(temp); c.set_source_radius(kw.get('src',8)); c.set_volumetric_scattering_intensity(vol); return a
  fl=fg['build'](put,lit,point,ms,LEN); HX,RX=fl['HX'],fl['RX']; ppl={}
  for n_,cl,x,y,z,yw in (('OwenA','MHC_Owen',RX-84,331,-9,90),('KadeA','MHC_Kade',RX-124,398,-8,-128),('RookA','MHC_Rook2',HX+30,455,1,-107)):
    q=A.spawn_actor_from_object(unreal.load_asset('/Game/MetaHumans/%s/BP_%s'%(cl,cl)),V(x,y,z),Ro(0,0,yw)); q.tags=['merrow']; q.set_folder_path('Flat'); ppl[n_]=q; [c_.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION) for c_ in q.get_components_by_class(unreal.PrimitiveComponent)]
    for c in q.get_components_by_class(unreal.SkeletalMeshComponent):
      if n_=='OwenA' and c.get_name()=='SkeletalMesh': c.set_overlay_material(M('M_BloodCloth'))
      if c.get_name()=='Body': c.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE); c.override_animation_data(unreal.load_asset('/Game/Merrow/Anim/A_%sFlat'%n_[:-1]),False,True,FT0,0.0); c.set_update_animation_in_editor(True)
  dg={}; exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/dress.py',encoding='utf-8').read(),dg); dg['build'](put,lit,point,LEN,YN,A)
  for a_ in A.get_all_level_actors():
    if a_.actor_has_tag('merrow') and str(a_.get_folder_path()) in ('Cover','Props','Dressing','Lamps') and isinstance(a_,unreal.StaticMeshActor):
      if max(a_.get_actor_bounds(False)[1].to_tuple())<190: a_.static_mesh_component.set_collision_response_to_channel(unreal.CollisionChannel.ECC_CAMERA,unreal.CollisionResponseType.ECR_IGNORE)
  bc=A.spawn_actor_from_object(unreal.load_asset('/Game/Merrow/Blueprints/BP_Cam'),V(200,330,200)); bc.tags=['merrow']; bc.set_folder_path('Game')
  gu=A.spawn_actor_from_object(unreal.load_asset('/Game/Merrow/Blueprints/BP_Guard'),V(2750,470,112),Ro(0,0,0)); gu.tags=['merrow']; gu.set_folder_path('Game'); [c_.set_collision_response_to_channel(unreal.CollisionChannel.ECC_CAMERA,unreal.CollisionResponseType.ECR_IGNORE) for c_ in gu.get_components_by_class(unreal.PrimitiveComponent)]
  so=A.spawn_actor_from_object(unreal.load_asset('/Game/Merrow/Blueprints/BP_Story'),V(400,470,100)); so.tags=['merrow']; so.set_folder_path('Game'); so.set_editor_property('Leaf',fl['leaf']); so.set_editor_property('Leaf2',fl['leaf2']); [so.set_editor_property(n_,q) for n_,q in ppl.items()]
  gb=A.spawn_actor_from_object(unreal.load_asset('/Game/Merrow/Blueprints/BP_GuardBrain'),V(3300,470,300)); gb.tags=['merrow']; gb.set_folder_path('Game')
  # sky, moon, fog
  m=lit(unreal.DirectionalLight,0,0,2500,Ro(0,-48,118)); c=m.light_component; c.set_intensity(3.4); c.set_light_color(unreal.LinearColor(0.36,0.58,1.0,1)); c.set_editor_property('atmosphere_sun_light',False); c.set_volumetric_scattering_intensity(0.5)
  s=lit(unreal.SkyLight,0,0,2500); c=s.light_component; c.set_editor_property('source_type',unreal.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP); c.set_editor_property('cubemap',unreal.load_asset('/Engine/MapTemplates/Sky/DaylightAmbientCubemap')); c.set_intensity(3.0); c.set_light_color(unreal.LinearColor(0.26,0.50,1.0,1)); c.set_mobility(unreal.ComponentMobility.MOVABLE)
  g=lit(unreal.ExponentialHeightFog,0,0,0); c=g.component; c.set_fog_density(0.055); c.set_fog_height_falloff(0.05); c.set_volumetric_fog(True); c.set_volumetric_fog_extinction_scale(1.0); c.set_volumetric_fog_distance(6000); c.set_volumetric_fog_scattering_distribution(0.55)
  c.set_fog_inscattering_color(unreal.LinearColor(0.010,0.024,0.050,1))
  pp=lit(unreal.PostProcessVolume,0,0,0); pp.set_editor_property('unbound',True); s=pp.settings
  for a,b in (('auto_exposure_method',unreal.AutoExposureMethod.AEM_MANUAL),('auto_exposure_apply_physical_camera_exposure',False),('auto_exposure_bias',-1.25),('white_temp',5600.0),('bloom_intensity',0.85),('vignette_intensity',0.55),('color_contrast',unreal.Vector4(1.10,1.10,1.10,1)),('color_saturation',unreal.Vector4(1.0,1.0,1.0,.94)),('color_gain_shadows',unreal.Vector4(.86,.98,1.16,1)),('color_gain_highlights',unreal.Vector4(1.05,1.0,.95,1)),('sharpen',.55),('scene_fringe_intensity',.12),('lumen_reflection_quality',1.0),('lumen_max_roughness_to_trace_reflections',0.5),('film_grain_intensity',0.12)):
    try: s.set_editor_property('override_'+a,True); s.set_editor_property(a,b)
    except Exception as e: print('QQS pp',a,str(e)[:80])
  pp.set_editor_property('settings',s)
  # rain
  for i,rad in ((1,2.4),(2,7.0),(3,16.0)):
    a=put(cyl,LEN/2,YN/2,300,0,(rad*2,rad*2,15),M('MI_Rain%d'%i),'Rain',False); a.set_actor_enable_collision(False); a.static_mesh_component.set_bounds_scale(400); a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
  cv=lit(unreal.CameraActor,470,100,200,f='Game')
  # player
  ps=lit(unreal.PlayerStart,360,480,120,Ro(0,0,0),'Game')
  w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); w.get_world_settings().set_editor_property('default_game_mode',unreal.load_asset('/Game/Blueprints/GM_Sandbox').generated_class())
  unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).set_level_viewport_camera_info(V(250,YN/2+40,190),Ro(0,2,0))
  print('QQS built',LEN,'actors',len(A.get_all_level_actors())); L.save_current_level()
