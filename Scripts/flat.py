import unreal,math,random,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools(); V=unreal.Vector; Ro=unreal.Rotator; MD='/Game/Merrow/Materials/'; ID='/Game/Merrow/Int/'
def meshes():
  d={}
  for q in E.list_assets(ID[:-1],True):
    p=q.split('.')[0]; k=p.split('/')[4]; a=unreal.load_asset(p)
    if isinstance(a,unreal.StaticMesh): d.setdefault(k,{'m':[]})['m'].append(a)
    elif isinstance(a,unreal.Texture2D): d.setdefault(k,{'m':[]})[a.get_name().split('_')[-1]]=a
  return d
def mats(d):
  g={}; exec(open(B+'roofmats.py').read(),g); M=g['M']; MP=unreal.MaterialProperty; F2=unreal.CustomMaterialOutputType.CMOT_FLOAT2; F1=g['F1']; F3=g['F3']
  m=M('M_Int'); p=m.X('WorldPosition'); n=m.X('VertexNormalWS'); uv=m.X('TextureCoordinate'); w=m.H('float3 a=abs(N); float2 q=a.z>0.6?P.xy:(a.x>a.y?float2(P.y,-P.z):float2(P.x,-P.z)); return lerp(UV*Til,q/Size,UseW);',F2,P=p,N=n,UV=uv,Til=m.S('Tiling',1.0),Size=m.S('Size',200.0),UseW=m.S('UseWorld',0.0)); ST=unreal.MaterialSamplerType; t={}; df=d['Planks']
  for a,s in (('B',ST.SAMPLERTYPE_COLOR),('N',ST.SAMPLERTYPE_NORMAL),('ORM',ST.SAMPLERTYPE_LINEAR_COLOR)): t[a]=m.X('TextureSampleParameter2D',parameter_name=a,texture=df[a],sampler_type=s); ML.connect_material_expressions(w,'',t[a],'UVs')
  mu=m.X('Multiply'); ML.connect_material_expressions(t['B'],'RGB',mu,'A'); ML.connect_material_expressions(m.X('VectorParameter',parameter_name='Tint',default_value=unreal.LinearColor(1,1,1,1)),'',mu,'B'); m.out(mu,MP.MP_BASE_COLOR)
  r=m.X('Multiply'); ML.connect_material_expressions(t['ORM'],'G',r,'A'); ML.connect_material_expressions(m.S('RoughMul',1.0),'',r,'B'); m.out(r,MP.MP_ROUGHNESS); ML.connect_material_property(t['N'],'RGB',MP.MP_NORMAL); ML.connect_material_property(t['ORM'],'R',MP.MP_AMBIENT_OCCLUSION); ML.connect_material_property(t['ORM'],'B',MP.MP_METALLIC); base=m.done()
  def mi(nm,par,sc={},ve={},te={}):
    q=MD+nm; i=unreal.load_asset(q) if E.does_asset_exist(q) else AT.create_asset(nm,MD[:-1],unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,par)
    for a,b in sc.items(): ML.set_material_instance_scalar_parameter_value(i,a,float(b))
    for a,b in ve.items(): ML.set_material_instance_vector_parameter_value(i,a,unreal.LinearColor(*b))
    for a,b in te.items(): ML.set_material_instance_texture_parameter_value(i,a,b)
    ML.update_material_instance(i); E.save_loaded_asset(i); return i
  out={}
  for k,q in d.items():
    if not all(x in q for x in ('B','N','ORM')): continue
    i=mi('MI_I_'+k,base,{'UseWorld':1 if k in ('Planks','Wallpaper') else 0,'Size':190 if k=='Planks' else 150,'RoughMul':.75 if k=='Planks' else 1},{'Tint':(.62,.52,.46,1) if k=='Planks' else (.80,.80,.74,1) if k=='Wallpaper' else (.30,.34,.31,1) if k=='Filing' else (.86,.20,.15,1) if k=='Door' else (1,1,1,1)},{x:q[x] for x in ('B','N','ORM')}); out[k]=i
    for a in q['m']: a.set_material(0,i); E.save_loaded_asset(a)
  fl=unreal.load_asset(MD+'M_Merrow_Flat')
  for n_,c,r_ in (('MI_Plaster',(.34,.31,.26,1),.85),('MI_Paper',(.36,.32,.25,1),.85),('MI_PaperNews',(.24,.225,.19,1),.85),('MI_Cork',(.20,.115,.055,1),.95),('MI_String',(.42,.012,.01,1),.7),('MI_WoodDark',(.055,.028,.016,1),.5),('MI_Curtain',(.075,.018,.016,1),.95),('MI_Ink',(.012,.012,.014,1),.6)): out[n_]=mi(n_,fl,{'Rough':r_},{'Color':c})
  out['MI_CartWood']=mi('MI_CartWood',base,{'UseWorld':1,'Size':120,'RoughMul':.7},{'Tint':(.40,.33,.28,1)},{x:d['Planks'][x] for x in ('B','N','ORM')}); out['MI_Shade']=mi('MI_Shade',fl,{'Rough':.9,'GlowAmt':1.6},{'Color':(.5,.38,.22,1),'Glow':(1.0,.52,.19,1)}); out['MI_NightGlass']=mi('MI_NightGlass',fl,{'Rough':.08,'GlowAmt':.10},{'Color':(.01,.015,.03,1),'Glow':(.25,.42,1.0,1)})
  pm=unreal.load_asset(MD+'M_Poster')
  for i in range(1,9): out['MI_D_%d'%i]=mi('MI_D_%d'%i,pm,{'Dark':.52},{},{'T':unreal.load_asset('/Game/Merrow/Signs/D_%d'%i)})
  # blood that soaks one spot on the shirt / a pool on the floor
  b=M('M_BloodCloth',blend_mode=unreal.BlendMode.BLEND_TRANSLUCENT); b.m.set_editor_property('translucency_lighting_mode',unreal.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING)
  try: ML.set_base_material_usage(b.m,unreal.MaterialUsage.MATUSAGE_SKELETAL_MESH)
  except Exception: pass
  HN=g['HN']; pp=b.X('PreSkinnedPosition'); vi=b.X('VertexInterpolator'); ML.connect_material_expressions(pp,'',vi,''); b.out(b.X('Constant3Vector',constant=unreal.LinearColor(.045,.002,.002,1)),MP.MP_BASE_COLOR); b.out(b.S('R',.7),MP.MP_ROUGHNESS); b.out(b.S('Sp',.15),MP.MP_SPECULAR)
  b.out(b.H(HN+'float3 d=(P-float3(5.0,14.0,133.0))/float3(12.0,15.0,19.0); float r=length(d)+(q.n(P.xz*0.35)-0.5)*0.55; return smoothstep(1.05,0.75,r)*0.94;',F1,P=vi),MP.MP_OPACITY); b.done()
  f=M('M_BloodPool',blend_mode=unreal.BlendMode.BLEND_TRANSLUCENT); f.m.set_editor_property('translucency_lighting_mode',unreal.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING); u=f.X('TextureCoordinate'); f.out(f.X('Constant3Vector',constant=unreal.LinearColor(.035,.0015,.0015,1)),MP.MP_BASE_COLOR); f.out(f.S('R',.06),MP.MP_ROUGHNESS)
  f.out(f.H(HN+'float2 d=(UV-0.5)*2.0; float r=length(d*float2(1.0,1.25))+(q.n(UV*7.0)-0.5)*0.5+(q.n(UV*19.0)-0.5)*0.14; return smoothstep(0.70,0.62,r)*0.95;',F1,UV=u),MP.MP_OPACITY); f.done(); return out
def door_split(d):
  R_=(0,1,17,18); L_=(2,5,19,20,21,22); src=[a for a in d['Door']['m'] if a.get_name().startswith('wbmg')][0]; dm=unreal.DynamicMesh(); unreal.GeometryScript_AssetUtils.copy_mesh_from_static_mesh_v2(src,dm,unreal.GeometryScriptCopyMeshFromAssetOptions(),unreal.GeometryScriptMeshReadLOD()); pool=unreal.DynamicMeshPool(); r=unreal.GeometryScript_MeshDecomposition.split_mesh_by_components(dm,pool); parts=r[1] if isinstance(r,tuple) else r
  for nm,ids,off in (('SM_DoorR',R_,-34.0),('SM_DoorL',L_,34.0),('SM_DoorFrame',tuple(i for i in range(len(parts)) if i not in R_+L_),0.0)):
    o=unreal.DynamicMesh(); 
    for i in ids: unreal.GeometryScript_MeshEdits.append_mesh(o,parts[i],unreal.Transform(V(off,0,0)))
    path='/Game/Merrow/Int/Door/'+nm
    if E.does_asset_exist(path): E.delete_asset(path)
    q=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(o,path,unreal.GeometryScriptCreateNewStaticMeshAssetOptions()); m=q[0] if isinstance(q,tuple) else q; m.set_material(0,unreal.load_asset(MD+'MI_I_Door')); bs=m.get_editor_property('body_setup'); bs.set_editor_property('collision_trace_flag',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); E.save_loaded_asset(m); bb=m.get_bounding_box(); print('QT split',nm,o.get_triangle_count(),[round(x) for x in bb.min.to_tuple()],[round(x) for x in bb.max.to_tuple()])
LX,LZ=47.0,214.0
def build(put,lit,point,ms,LEN):
  """put(mesh,x,y,z,yaw,scale,mat,folder,shadow) from street.py"""
  put0=put; allp=[]
  def put(*a,**kw): o=put0(*a,**kw); allp.append(o); return o
  d=meshes(); M=lambda n:unreal.load_asset(MD+n); cube,cyl,sph,plane=[unreal.load_asset('/Engine/BasicShapes/'+n) for n in ('Cube','Cylinder','Sphere','Plane')]; f='Flat'; R=random.Random(4)
  X0=LEN+16.0; DY=460.0; one=lambda k,i=0:d[k]['m'][i]; box=lambda x,y,z,sx,sy,sz,m,yaw=0,sh=True: put(cube,x,y,z,yaw,(sx/100.,sy/100.,sz/100.),m,f,sh)
  # street side of the wall round the door
  pier=ms['BrickBase']['1']; 
  for y0,n,w in ((260,3,140/3.),(520,3,140/3.)):
    for i in range(n): put(pier,LEN,y0+i*w,0,90,(w/50.,1,1),None,f)
  tr=ms['Trim']['3']
  for z in (246,372): put(tr,LEN+4,DY-66,z,90,(.44,.8,.62),M('MI_WoodDark'),f)
  wl_=list(ms['WallLight'].values())[0]; put(wl_,LEN-8,DY,292,90,(1.5,1.5,1.5),None,f); sp_=lit(unreal.SpotLight,LEN-52,DY,286,Ro(0,-82,0)); c_=sp_.spot_light_component; c_.set_mobility(unreal.ComponentMobility.MOVABLE); c_.set_intensity_units(unreal.LightUnits.LUMENS); c_.set_intensity(620); c_.set_attenuation_radius(620); c_.set_inner_cone_angle(20); c_.set_outer_cone_angle(58); c_.set_use_temperature(True); c_.set_temperature(3300); c_.set_volumetric_scattering_intensity(2.0); c_.set_source_radius(6)
  box(LEN+10,DY,325,5,118,96,M('MI_WinWarm')); 
  for y in (-59,-20,20,59): box(LEN+5,DY+y,325,7,4,98,M('MI_WoodDark'))
  box(LEN+5,DY,325,7,118,4,M('MI_WoodDark')); box(LEN-14,DY,3,44,132,7,M('MI_Curb'))
  put(unreal.load_asset('/Game/Merrow/Int/Door/SM_DoorFrame'),LEN+8,DY,0,90,(1.35,1,1),None,f); lv=[]
  for nm,sg in (('SM_DoorR',1),('SM_DoorL',-1)):
    q=put(unreal.load_asset('/Game/Merrow/Int/Door/'+nm),LEN+8,DY+sg*34*1.35,0,90,(1.35,1,1),None,f); q.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE); lv.append(q)
  leaf,leaf2=lv
  box(LEN+8,DY,251,18,150,18,M('MI_WoodDark')); box(LEN+18,DY,262,20,150,40,M('MI_Dark'))
  # hall 4216..4560, room 4560..5160
  HX=X0+330; RX=HX+600; Z=262.0; wood=M('MI_I_Planks'); pl=M('MI_Plaster'); wp=M('MI_I_Wallpaper'); dk=M('MI_WoodDark'); pn=one('Panel')
  box((X0+RX)/2,455,-9,RX-X0+60,760,20,wood); box((X0+RX)/2,455,Z+10,RX-X0+60,760,20,pl)
  def wall(x,y,yaw,l,panel=True):
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); q=0
    box(x+c*l/2-s*-8,y+s*l/2+c*-8,Z/2,l,14,Z,wp,yaw)
    while panel and q<l-1: w=min(200.,l-q); put(pn,x+c*(q+w),y+s*(q+w),0,yaw+180,(w/200.,.55,1.0),None,f); q+=w
    box(x+c*l/2+s*-3,y+s*l/2-c*-3,Z-6,l,9,12,dk,yaw)
  # walls: (x,y,yaw,length); room is on the left of the direction (+90)
  wall(X0,380,0,HX-X0); wall(HX,540,180,HX-X0)
  wall(HX,130,0,RX-HX); wall(RX,130,90,640); wall(RX,770,180,RX-HX); wall(HX,770,-90,230); wall(HX,380,-90,250)
  for y in (380,540): box(HX+2,y,Z/2-10,24,9,Z-20,dk)
  box(HX+2,460,Z-22,24,170,24,dk); box(X0-4,390,Z/2,14,22,Z,dk); box(X0-4,530,Z/2,14,22,Z,dk); box(X0-4,460,Z-8,14,160,18,dk)
  # furniture
  P=lambda k,x,y,z=0,yaw=0,s=1.0,i=0: put(one(k,i),x,y,z,yaw,(s,s,s) if not isinstance(s,tuple) else s,None,f)
  cx,cy=HX+330,430
  P('Rug',cx-10,cy+10,1.2,14,(2.0,2.5,1)); P('LowTable',cx-60,cy+95,0,78,.95); P('Armchair',cx+78,cy+215,0,28); lm=[P('FloorLamp',cx+190,cy+70,0,20,1.0,i_).static_mesh_component for i_ in (0,1)]; [c_.set_cast_shadow(False) for c_ in lm]; lm[1].set_material(0,M('MI_Shade')); put(sph,cx+190,cy+70,139,0,(.07,.07,.09),M('MI_Shade'),f,False)
  P('Shelf',RX-26,300,0,-90,1.0); P('Shelf',RX-26,300,130,-90,1.0); 
  for i in range(16): P(R.choice(('Papers','Binder','Papers')),RX-30+R.uniform(-4,4),205+R.uniform(0,190),R.choice((12,45,78,108,142,176,208)),R.uniform(0,360),R.uniform(.6,.85))
  P('Filing',HX+90,163,0,180); P('Filing',HX+142,165,0,176); P('Drawers',HX+90,165,133,184,1.1); P('Papers',HX+142,165,133,30)
  P('Desk',HX+360,170,0,0,(1.7,1.15,.95),1); P('Desk',HX+360,170,0,0,(1.7,1.15,.95),0); P('DeskLamp',HX+318,160,78,205); P('Papers',HX+380,172,78,12); P('Binder',HX+408,180,78,48); P('Binder',HX+360,190,78,-30,.9)
  P('HistoricPakistanSt',HX+60,742,0,180,1.35,0); P('HistoricPakistanSt',HX+60,742,0,180,1.35,1); a=P('HistoricPakistanSt',HX+18,722,0,248,1.35,2)
  P('Papers',cx-62,cy+92,38,60); P('Binder',cx-88,cy+118,38,15)
  # it has been turned over: papers everywhere, a drawer out, a chair-side table on its side
  sheet=[M('MI_Paper'),M('MI_PaperNews')]; docs=[M('MI_D_%d'%i) for i in range(1,9)]
  def leafp(x,y,z=1.6,big=1.0): a=put(plane,x,y,z+R.uniform(0,.8),R.uniform(0,360),(.21*big,.297*big,1),R.choice(docs+sheet),f,False); a.set_actor_rotation(Ro(R.uniform(-3,3),R.uniform(-3,3),R.uniform(0,360)),False)
  for i in range(70): leafp(HX+R.uniform(20,560),R.uniform(160,740))
  for i in range(16): leafp(X0+R.uniform(30,320),R.uniform(400,520))
  a=P('Drawers',HX+215,255,17,35); a.set_actor_rotation(Ro(90,0,35),False); P('Papers',HX+262,262,0,75,1.1); P('Binder',HX+196,330,0,120); P('Papers',HX+470,650,0,10,1.2); P('Binder',HX+520,600,0,-60)
  a=put(one('LowTable'),HX+175,640,36,0,(.8,.8,.8),None,f); a.set_actor_rotation(Ro(96,0,24),False)
  # window with the rain behind it
  wy=600; wx=RX-6; box(wx-2,wy,150,8,150,170,M('MI_NightGlass'))
  for dy in (-76,0,76): box(wx-7,wy+dy,150,7,6,176,dk)
  for dz in (64,150,236): box(wx-7,wy,dz,7,158,6,dk)
  for sg in (-1,1):
    for i in range(7): put(cyl,wx-18+(i%2)*5,wy+sg*(66+i*7.5),135,0,(.10,.10,2.3),M('MI_Curtain'),f)
  put(cyl,wx-16,wy,252,0,(.03,.03,2.7),dk,f).set_actor_rotation(Ro(90,0,0),False)
  # his wall: who is Nightjar?
  bx,by=HX+360,136; box(bx,by+4,170,240,3,120,M('MI_Cork')); 
  for dz in (108,232): box(bx,by+6,dz,248,6,5,dk)
  for dx in (-123,123): box(bx+dx,by+6,170,5,6,128,dk)
  pins=[]
  for i in range(12):
    x=bx-101+(i%6)*40.5+R.uniform(-5,5); z=170+(29 if i<6 else -29)+R.uniform(-5,5); s_=R.uniform(.215,.27); a=put(plane,x,by+6.4+i*.05,z,0,(s_,s_*1.414,1),docs[(0,4,2,3,7,5,6,1,2,0,3,4)[i]],f,False); a.set_actor_rotation(Ro(90,0,0),False); a.add_actor_world_rotation(Ro(0,R.uniform(-8,8),0),False,False); pins.append((x,z+s_*62))
  c0=(bx+4,178); pins=pins[:12]
  for x,z in pins:
    l=math.hypot(x-c0[0],z-c0[1]); a=put(cyl,(x+c0[0])/2,by+9,(z+c0[1])/2,0,(.006,.006,l/100.),M('MI_String'),f,False); a.set_actor_rotation(Ro(0,math.degrees(math.atan2(x-c0[0],z-c0[1]))*-1,0),False); put(sph,x,by+9,z,0,(.016,.016,.016),M('MI_String'),f,False)
  put(plane,c0[0],by+8.6,c0[1],0,(.42,.30,1),sheet[0],f,False).set_actor_rotation(Ro(90,0,0),False)
  t=lit(unreal.TextRenderActor,c0[0],by+9.4,c0[1]+4,Ro(0,0,90),f); q=t.text_render; q.set_text(unreal.Text('NIGHTJAR')); q.set_world_size(9.5); q.set_text_render_color(unreal.Color(r=20,g=8,b=8,a=255)); q.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
  t=lit(unreal.TextRenderActor,c0[0],by+9.4,c0[1]-8,Ro(0,0,90),f); q=t.text_render; q.set_text(unreal.Text('real?')); q.set_world_size(10.0); q.set_text_render_color(unreal.Color(r=150,g=10,b=8,a=255)); q.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
  # Owen's corner: against the shelf end, under the lamp
  put(plane,cx+36,cy-62,1.9,20,(1.25,1.0,1),M('M_BloodPool'),f,False)
  # light: one warm lamp, one desk lamp, cold window, a slit from the street
  point(cx+190,cy+70,139,560,700,2850,vol=.5,src=9); point(HX+300,178,112,150,320,3000,vol=.3,src=4); point(wx-60,wy,165,150,760,9000,vol=.8,src=3); point(X0+165,460,226,130,460,2700,vol=.4,src=6)
  put(cyl,X0+165,460,Z-10,0,(.02,.02,.3),dk,f,False); put(sph,X0+165,460,236,0,(.10,.10,.12),M('MI_Shade'),f,False)
  # what he can bump into, and what the camera may pass through
  CC=unreal.CollisionChannel.ECC_CAMERA; IG=unreal.CollisionResponseType.ECR_IGNORE
  for a in allp:
    c=a.static_mesh_component; o,e=a.get_actor_bounds(False); m=max(e.x,e.y,e.z)
    if o.x<LEN+30: continue
    if m<24 or min(e.x,e.y,e.z)<1.2: c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    elif (m<95 and e.z<72) or max(e.x,e.y)<32: c.set_collision_response_to_channel(CC,IG)
  for x,y,sx,sy,sz in ((RX-78,331,44,62,150),(cx+190,cy+70,34,34,150)):
    b=put0(cube,x,y,sz/2,0,(sx/100.,sy/100.,sz/100.),None,f,False); b.set_actor_hidden_in_game(True); b.static_mesh_component.set_collision_response_to_channel(CC,IG)
  return dict(HX=HX,RX=RX,X0=X0,cx=cx,cy=cy,leaf=leaf,leaf2=leaf2)
