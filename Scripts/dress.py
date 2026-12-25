import unreal,math,random,os
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools(); V=unreal.Vector; Ro=unreal.Rotator; MD='/Game/Merrow/Materials/'; SG='/Game/Merrow/Signs'; MP=unreal.MaterialProperty
def imp():
  ts=[]
  for f in os.listdir(B+'signs'): t=unreal.AssetImportTask(); t.filename=B+'signs/'+f; t.destination_path=SG; t.automated=True; t.save=True; t.replace_existing=True; ts.append(t)
  AT.import_asset_tasks(ts)
def mats():
  def new(n):
    p=MD+n; m=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset(n,MD[:-1],unreal.Material,unreal.MaterialFactoryNew()); ML.delete_all_material_expressions(m); return m
  X=lambda m,c,**k: [(lambda e:([e.set_editor_property(a,b) for a,b in k.items()],e)[1])(ML.create_material_expression(m,getattr(unreal,'MaterialExpression'+c)))][0]
  m=new('M_Neon'); m.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('blend_mode',unreal.BlendMode.BLEND_ADDITIVE); m.set_editor_property('two_sided',True)
  t=X(m,'TextureSampleParameter2D',parameter_name='T',texture=unreal.load_asset(SG+'/N_anchor')); a=X(m,'ScalarParameter',parameter_name='Amt',default_value=9.0); fl=X(m,'ScalarParameter',parameter_name='Flick',default_value=0.0); tm=X(m,'Time'); c=X(m,'Custom',code='float f=frac(sin(floor(Tm*14.0)*12.9898)*43758.5453); float g=frac(sin(floor(Tm*0.7)*78.233)*43758.5453); float k=lerp(1.0,(g>0.72&&f<0.5)?0.12:1.0,F); return T*T*A*k*(0.96+0.04*sin(Tm*90.0));',output_type=unreal.CustomMaterialOutputType.CMOT_FLOAT3); l=[]
  for i in ('T','A','F','Tm'): q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
  c.set_editor_property('inputs',l); ML.connect_material_expressions(t,'RGB',c,'T'); ML.connect_material_expressions(a,'',c,'A'); ML.connect_material_expressions(fl,'',c,'F'); ML.connect_material_expressions(tm,'',c,'Tm'); ML.connect_material_property(c,'',MP.MP_EMISSIVE_COLOR); ML.recompile_material(m); E.save_loaded_asset(m)
  p=new('M_Poster'); p.set_editor_property('blend_mode',unreal.BlendMode.BLEND_MASKED); t=X(p,'TextureSampleParameter2D',parameter_name='T',texture=unreal.load_asset(SG+'/P_who')); dk=X(p,'ScalarParameter',parameter_name='Dark',default_value=.55); mu=X(p,'Multiply'); ML.connect_material_expressions(t,'RGB',mu,'A'); ML.connect_material_expressions(dk,'',mu,'B'); ML.connect_material_property(mu,'',MP.MP_BASE_COLOR); ML.connect_material_property(t,'A',MP.MP_OPACITY_MASK); r=X(p,'Constant',r=.34); ML.connect_material_property(r,'',MP.MP_ROUGHNESS); ML.recompile_material(p); E.save_loaded_asset(p)
  def mi(n,par,tx={},sc={}):
    q=MD+n; i=unreal.load_asset(q) if E.does_asset_exist(q) else AT.create_asset(n,MD[:-1],unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,par); [ML.set_material_instance_texture_parameter_value(i,a,b) for a,b in tx.items()]; [ML.set_material_instance_scalar_parameter_value(i,a,float(b)) for a,b in sc.items()]; ML.update_material_instance(i); E.save_loaded_asset(i)
  for n,am,fk in (('anchor',7,0),('hotel',8,1),('open',6,0)): mi('MI_N_'+n,m,{'T':unreal.load_asset(SG+'/N_'+n)},{'Amt':am,'Flick':fk})
  for n in ('who','reg','gig','salt'): mi('MI_P_'+n,p,{'T':unreal.load_asset(SG+'/P_'+n)})
  mi('MI_P_fish',p,{'T':unreal.load_asset(SG+'/S_fish')},{'Dark':.8})
  wet=unreal.load_asset(MD+'M_Merrow_Wet')
  for q in E.list_assets('/Game/Merrow/St/Van',True):
    a=unreal.load_asset(q.split('.')[0])
    if isinstance(a,unreal.Texture2D): vt=a
    if isinstance(a,unreal.StaticMesh): vm=a
  v=new('M_Van'); t=X(v,'TextureSampleParameter2D',parameter_name='T',texture=vt); c=X(v,'Custom',code='float s=max(T.r,max(T.g,T.b)); float3 g=T*float3(0.20,0.24,0.27); return lerp(T*0.45,g,smoothstep(0.35,0.7,s)*(1.0-smoothstep(0.12,0.4,s-min(T.r,min(T.g,T.b)))));',output_type=unreal.CustomMaterialOutputType.CMOT_FLOAT3); i=unreal.CustomInput(); i.set_editor_property('input_name','T'); c.set_editor_property('inputs',[i]); ML.connect_material_expressions(t,'RGB',c,'T'); ML.connect_material_property(c,'',MP.MP_BASE_COLOR); r=X(v,'Constant',r=.22); ML.connect_material_property(r,'',MP.MP_ROUGHNESS); mt=X(v,'Constant',r=.25); ML.connect_material_property(mt,'',MP.MP_METALLIC); ML.recompile_material(v); E.save_loaded_asset(v); vm.set_material(0,v); E.save_loaded_asset(vm)
  for k in ('TrashBag','Bin','Boxes','Pallet','Pipe'):
    tx={}
    for q in E.list_assets('/Game/Merrow/St/'+k,True):
      a=unreal.load_asset(q.split('.')[0])
      if isinstance(a,unreal.Texture2D): tx[a.get_name().split('_')[-1]]=a; a.set_editor_property('max_texture_size',1024); E.save_loaded_asset(a)
    mi('MI_S_'+k,wet,tx,{'Darken':.62 if k!='TrashBag' else .8,'RoughMul':.62 if k!='TrashBag' else .8,'Puddles':0})
    for q in E.list_assets('/Game/Merrow/St/'+k,True):
      a=unreal.load_asset(q.split('.')[0])
      if isinstance(a,unreal.StaticMesh): a.set_material(0,unreal.load_asset(MD+'MI_S_'+k)); E.save_loaded_asset(a)
def build(put,lit,point,LEN,YN,A):
  M=lambda n:unreal.load_asset(MD+n); pl=unreal.load_asset('/Engine/BasicShapes/Plane'); cyl=unreal.load_asset('/Engine/BasicShapes/Cylinder'); cube=unreal.load_asset('/Engine/BasicShapes/Cube'); f='Dressing'; R=random.Random(11); W=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); st={}
  for q in E.list_assets('/Game/Merrow/St',True):
    a=unreal.load_asset(q.split('.')[0])
    if isinstance(a,unreal.StaticMesh): st.setdefault(q.split('/')[4],[]).append(a)
  def hit(x,z,s): # s=-1 south wall, 1 north wall
    y0=YN/2; h=unreal.SystemLibrary.line_trace_single(W,V(x,y0,z),V(x,-60 if s<0 else YN+60,z),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,True,[],unreal.DrawDebugTrace.NONE,True)
    if not h: return None
    d=h.to_dict(); return d['impact_point'].y
  def flat(x,z,s,w,h_,tol=1.6):
    q=[hit(x+dx*w/2,z+dz*h_/2,s) for dx in (-1,0,1) for dz in (-1,0,1)]
    if any(v is None for v in q) or max(q)-min(q)>tol: return None
    return max(q) if s<0 else min(q)
  def sign(mat,x,y,z,w,h_,rot): a=put(pl,x,y,z,0,(w/100.,h_/100.,1),mat,f,False); a.set_actor_rotation(rot,False); a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); return a
  def neon(n,x,y,z,w,h_,col,lm,arm):
    sign(M('MI_N_'+n),x,y,z,w,h_,Ro(90,0,90)); b=put(cube,x+4,y,z,0,(.05,w/100.+.06,h_/100.+.06),M('MI_Dark'),f); put(cyl,x+4,(y+arm)/2,z+h_/2-8,0,(.03,.03,abs(y-arm)/100.),M('MI_Iron'),f).set_actor_rotation(Ro(90,0,0),False)
    p=lit(unreal.PointLight,x-45,y,z); c=p.point_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.LUMENS); c.set_intensity(lm); c.set_attenuation_radius(1000); c.set_light_color(unreal.LinearColor(*col,1)); c.set_source_radius(20); c.set_volumetric_scattering_intensity(1.6); c.set_cast_shadows(False)
  neon('anchor',1330,125,318,190,95,(1.0,.20,.25),520,15); neon('hotel',1900,YN-75,300,62,248,(1.0,.16,.55),620,YN-15); neon('open',3020,100,285,110,55,(1.0,.42,.10),340,15); neon('hotel',620,YN-70,330,56,224,(1.0,.16,.55),260,YN-15)
  # posters where the wall is truly flat
  ps=['who','reg','salt','gig','who','salt','reg','gig','who']; n=0; tries=[(x,s) for x in range(420,4150,46) for s in (-1,1)]; R.shuffle(tries); used=[]
  for x,s in tries:
    if n>=16 or any(abs(x-u)<(210 if s==t_ else 0) for u,t_ in used) or 2040<x<2520: continue
    z=R.uniform(150,185); w,h_=62,88; y=flat(x,z,s,w,h_)
    if y is None or not (-40<y<120 or YN-120<y<YN+40): continue
    p=ps[n%len(ps)]; sign(M('MI_P_'+p),x,y-s*1.2,z,w,h_,Ro(90,0,0 if s<0 else 180)).set_actor_rotation(Ro(90 ,R.uniform(-2.5,2.5),0 if s<0 else 180),False); n+=1; used.append((x,s))
  y=flat(3120,335,1,300,50,14); sign(M('MI_P_fish'),3120,(y if y else YN-20)-3,335,320,52,Ro(90,0,180)); print('QQD posters',n,used,'fish',y)
  # drain pipes, wires overhead
  pp=st['Pipe'][0]; k=0
  for x,s in ((452,-1),(905,1),(1392,-1),(1698,1),(2720,-1),(3080,-1),(3330,1),(3790,-1),(3905,1)):
    y=hit(x,120,s)
    if y is None: continue
    for j in range(3): put(pp,x,y-(0 if s<0 else 0),15+j*236,0 if s<0 else 180,(1,1,1),None,f)
    k+=1
  for x,z in ((760,545),(1210,560),(1640,535),(2760,550),(3290,540),(3700,560)):
    x2=x+R.uniform(-160,160); N=9; pts=[(x+(x2-x)*i/N,-5+(YN+10)*i/N,z-46*(1-(2.0*i/N-1)**2)) for i in range(N+1)]
    for a,b in zip(pts,pts[1:]): d=V(b[0]-a[0],b[1]-a[1],b[2]-a[2]); o=put(cyl,(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,0,(.016,.016,d.length()/100.+.004),M('MI_Dark'),f,False); o.set_actor_rotation(unreal.MathLibrary.make_rot_from_z(d),False); o.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
  # rubbish by the walls
  tb,bx=st['TrashBag'],st['Boxes']
  def heap(x,y,s):
    put(st['Bin'][0],x,y,15,R.uniform(0,360),(1.25,1.25,1.3),None,f)
    for i in range(3): put(tb[(i+int(x))%4],x+52+i*46+R.uniform(-8,8),y+s*R.uniform(-4,20),16,R.uniform(0,360),(1,1,1),None,f)
    put(tb[(int(x)+3)%4],x+92,y+s*8,56,R.uniform(0,360),(.9,.9,.8),None,f)
    for i in range(3): c=R.uniform(2.6,3.4); m=bx[(i*2+int(x))%6]; put(m,x-55-i*34,y+s*R.uniform(0,16),16-m.get_bounding_box().min.z*c,R.uniform(-25,25),(c,c,c),None,f)
  heap(840,62,1); heap(1640,YN-62,-1); heap(2660,58,1); heap(3420,YN-60,-1)
  for x,y,yw in ((1230,72,4),(2900,YN-78,184),(3650,76,-6)): put(st['Pallet'][0],x,y,15,yw,(1,1,1),None,f)
  # Kade's van, left running at the kerb
  s_=520/19072.; van=put(st['Van'][0],250,662,3+3723*s_,180,(s_,s_,s_),None,f)
  for dy in (-72,72):
    p=lit(unreal.SpotLight,250+VD*243,662+dy,72,Ro(0,-9,0 if VD>0 else 180)); c=p.spot_light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.CANDELAS); c.set_intensity(110); c.set_attenuation_radius(1500); c.set_inner_cone_angle(10); c.set_outer_cone_angle(27); c.set_use_temperature(True); c.set_temperature(4300); c.set_volumetric_scattering_intensity(2.2); c.set_cast_shadows(dy<0)
VD=1
