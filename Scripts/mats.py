
import unreal
def run():
  E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; T=unreal.AssetToolsHelpers.get_asset_tools()
  D='/Game/Merrow/Materials'; MP=unreal.MaterialProperty
  def new(n):
    p=D+'/'+n
    if E.does_asset_exist(p):
      m=unreal.load_asset(p); ML.delete_all_material_expressions(m); return m
    return T.create_asset(n,D,unreal.Material,unreal.MaterialFactoryNew())
  def X(m,c,**k):
    e=ML.create_material_expression(m,getattr(unreal,'MaterialExpression'+c))
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
  def C(a,b,i,o=''): 
    if not ML.connect_material_expressions(a,o,b,i): print('QQE bad link',a.get_name(),o,b.get_name(),i)
  def P(a,prop,o=''):
    if not ML.connect_material_property(a,o,prop): print('QQE bad prop',a.get_name(),o,prop)
  def cust(m,code,ins,ot):
    e=X(m,'Custom',code=code,output_type=ot)
    l=[]
    for i in ins:
      q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
    e.set_editor_property('inputs',l); return e
  F1=unreal.CustomMaterialOutputType.CMOT_FLOAT1; F2=unreal.CustomMaterialOutputType.CMOT_FLOAT2; F3=unreal.CustomMaterialOutputType.CMOT_FLOAT3
  S=lambda m,n,v: X(m,'ScalarParameter',parameter_name=n,default_value=v)
  MPCa=unreal.load_asset(D+'/MPC_Weather')
  SH='float3 a=smoothstep(SMin.xyz-30.0,SMin.xyz+50.0,P)*(1.0-smoothstep(SMax.xyz-50.0,SMax.xyz+30.0,P)); return a.x*a.y*step(P.z,SMax.z);'
  # wet surface
  m=new('M_Merrow_Wet')
  tx='/Game/Merrow/Kits/Shop/vb3hcbpdw_tier_2/Textures/T_vb3hcbpdw_2K_'
  uv=X(m,'TextureCoordinate'); til=S(m,'Tiling',1.0); mu=X(m,'Multiply'); C(uv,mu,'A'); C(til,mu,'B')
  w0=X(m,'WorldPosition'); wm=X(m,'ComponentMask',r=True,g=True,b=False,a=False); C(w0,wm,''); ws=S(m,'WorldSize',100.0); wd=X(m,'Divide'); C(wm,wd,'A'); C(ws,wd,'B'); uw=S(m,'UseWorldUV',0.0); wl=X(m,'LinearInterpolate'); C(mu,wl,'A'); C(wd,wl,'B'); C(uw,wl,'Alpha'); mu=wl
  ST=unreal.MaterialSamplerType
  ts={}
  for n,s in (('B',ST.SAMPLERTYPE_COLOR),('N',ST.SAMPLERTYPE_NORMAL),('ORM',ST.SAMPLERTYPE_LINEAR_COLOR)):
    t=X(m,'TextureSampleParameter2D',parameter_name=n,texture=unreal.load_asset(tx+n),sampler_type=s); C(mu,t,'UVs'); ts[n]=t
  wp=X(m,'WorldPosition'); vn=X(m,'VertexNormalWS'); tm=X(m,'Time')
  ins=cust(m,SH,['P','SMin','SMax'],F1); C(wp,ins,'P'); C(X(m,'CollectionParameter',collection=MPCa,parameter_name='ShelterMin'),ins,'SMin'); C(X(m,'CollectionParameter',collection=MPCa,parameter_name='ShelterMax'),ins,'SMax')
  def dry(e,k): b=X(m,'Multiply',const_b=k); C(e,b,'A'); q=X(m,'LinearInterpolate'); C(e,q,'A'); C(b,q,'B'); C(ins,q,'Alpha'); return q
  pa=S(m,'Puddles',0.0); dk=S(m,'Darken',0.6); rm=S(m,'RoughMul',0.6)
  pud=cust(m,'''
struct H{ float h(float2 p){ return frac(sin(dot(p,float2(127.1,311.7)))*43758.5453); }
 float n(float2 p){ float2 i=floor(p),f=frac(p); f=f*f*(3-2*f); return lerp(lerp(h(i),h(i+float2(1,0)),f.x),lerp(h(i+float2(0,1)),h(i+float2(1,1)),f.x),f.y);} };
H q; float2 p=WP.xy/170.0; float v=q.n(p)*0.6+q.n(p*2.3+7.0)*0.3+q.n(p*6.1)*0.1;
return smoothstep(1.0-Amt,1.12-Amt,v)*saturate(VN.z*4.0-3.0)*step(0.001,Amt)*(1.0-In);''',['WP','VN','Amt','In'],F1); C(ins,pud,'In')
  C(wp,pud,'WP'); C(vn,pud,'VN'); C(pa,pud,'Amt')
  rip=cust(m,'''
float2 o=0; for(int k=0;k<3;k++){ float2 p=WP.xy/(16.0+k*7.0)+k*3.7; float2 i=floor(p); float h=frac(sin(dot(i+k,float2(127.1,311.7)))*43758.5453);
 float c=Tm*1.3+h; float t=frac(c); float h2=frac(sin(dot(i+floor(c),float2(269.5,183.3)))*43758.5453);
 float2 d=frac(p)-0.5-(float2(h,h2)-0.5)*0.4; float r=length(d)+0.0001; float x=r-t*0.42;
 o+=d/r*sin(x*70.0)*smoothstep(0.09,0.0,abs(x))*(1.0-t)*step(0.35,h2);} 
return float3(o*0.35,1.0);''',['WP','Tm'],F3)
  C(wp,rip,'WP'); C(tm,rip,'Tm')
  a=X(m,'Multiply'); C(ts['B'],a,'A','RGB'); C(dry(dk,1.5),a,'B')
  a2=X(m,'Multiply',const_b=0.6); C(a,a2,'A'); l0=X(m,'LinearInterpolate'); C(a,l0,'A'); C(a2,l0,'B'); C(pud,l0,'Alpha'); P(l0,MP.MP_BASE_COLOR)
  r=X(m,'Multiply'); C(ts['ORM'],r,'A','G'); C(dry(rm,1.75),r,'B')
  l1=X(m,'LinearInterpolate',const_b=0.03); C(r,l1,'A'); C(pud,l1,'Alpha'); P(l1,MP.MP_ROUGHNESS)
  l2=X(m,'LinearInterpolate'); C(ts['N'],l2,'A','RGB'); C(rip,l2,'B'); C(pud,l2,'Alpha'); P(l2,MP.MP_NORMAL)
  P(ts['ORM'],MP.MP_AMBIENT_OCCLUSION,'R'); P(ts['ORM'],MP.MP_METALLIC,'B')
  ML.recompile_material(m); wet=m
  # flat colour / glow
  m=new('M_Merrow_Flat')
  c=X(m,'VectorParameter',parameter_name='Color',default_value=unreal.LinearColor(0.01,0.01,0.012,1)); P(c,MP.MP_BASE_COLOR)
  P(S(m,'Rough',0.1),MP.MP_ROUGHNESS); P(S(m,'Metal',0.0),MP.MP_METALLIC)
  g=X(m,'VectorParameter',parameter_name='Glow',default_value=unreal.LinearColor(0,0,0,1)); gs=S(m,'GlowAmt',1.0); mm=X(m,'Multiply'); C(g,mm,'A'); C(gs,mm,'B'); P(mm,MP.MP_EMISSIVE_COLOR)
  ML.recompile_material(m); flat=m
  # rain
  m=new('M_Merrow_Rain')
  m.set_editor_property('blend_mode',unreal.BlendMode.BLEND_ADDITIVE); m.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('two_sided',True)
  wx=X(m,'WorldPosition',world_position_shader_offset=unreal.WorldPositionIncludedOffsets.WPT_EXCLUDE_ALL_SHADER_OFFSETS); ob=X(m,'ObjectPositionWS'); cam=X(m,'CameraPositionWS'); tm=X(m,'Time')
  s1=X(m,'Subtract'); C(wx,s1,'A'); C(ob,s1,'B'); s2=X(m,'Subtract'); C(cam,s2,'A'); C(ob,s2,'B'); P(s2,MP.MP_WORLD_POSITION_OFFSET)
  st=cust(m,'''
float u=atan2(L.y,L.x)/6.2831853+0.5; float o=0; for(int k=0;k<2;k++){ float x=u*Cols+k*0.37; float i=floor(x); float h=frac(sin(i*12.9898+k*78.2)*43758.5453); float h2=frac(h*91.17);
 float y=(L.z+Cam.z)/Len+Tm*Speed*(0.85+0.3*h)+h2*17.0; float j=frac(sin(floor(y)*7.13+i*3.1)*4375.85); float f=frac(y);
 o+=smoothstep(0.5*Wid,0.0,abs(frac(x)-0.3-0.4*h2))*smoothstep(0.0,0.1,f)*smoothstep(0.34,0.1,f)*step(0.45,j);} 
float3 P=L+Cam; float3 a=step(SMin.xyz,P)*step(P,SMax.xyz); return o*Amt*Rain*(1.0-a.x*a.y*a.z)*smoothstep(700.0,300.0,abs(L.z));''',['L','Cam','Tm','Cols','Len','Speed','Wid','Amt','SMin','SMax','Rain'],F1)
  for q,w in (('SMin','ShelterMin'),('SMax','ShelterMax'),('Rain','Rain')): C(X(m,'CollectionParameter',collection=MPCa,parameter_name=w),st,q)
  C(s1,st,'L'); C(cam,st,'Cam'); C(tm,st,'Tm')
  for n,v in (('Cols',150.0),('Len',140.0),('Speed',6.0),('Wid',0.12),('Amt',0.06)): C(S(m,n,v),st,n)
  tc=X(m,'VectorParameter',parameter_name='Tint',default_value=unreal.LinearColor(0.86,0.78,0.68,1)); mm=X(m,'Multiply'); C(st,mm,'A'); C(tc,mm,'B'); P(mm,MP.MP_EMISSIVE_COLOR)
  ML.recompile_material(m); rain=m
  # instances
  def mi(n,par,sc={},ve={},te={}):
    p=D+'/'+n; i=unreal.load_asset(p) if E.does_asset_exist(p) else T.create_asset(n,D,unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(i,par)
    for a,b in sc.items(): ML.set_material_instance_scalar_parameter_value(i,a,b)
    for a,b in ve.items(): ML.set_material_instance_vector_parameter_value(i,a,unreal.LinearColor(*b))
    for a,b in te.items(): ML.set_material_instance_texture_parameter_value(i,a,b)
    ML.update_material_instance(i); return i
  tex={}; mesh={}
  for p in E.list_assets('/Game/Merrow/Kits',True):
    a=unreal.load_asset(p.split('.')[0]); k=p.split('/')[4]
    if isinstance(a,unreal.Texture2D): tex.setdefault(k,{})[a.get_name().split('_')[-1]]=a
    if isinstance(a,unreal.StaticMesh): mesh.setdefault(k,[]).append(a)
  for k,t in tex.items():
    sc={'Darken':0.62,'RoughMul':0.6}
    if k=='Road': sc={'Darken':0.5,'RoughMul':0.42,'Puddles':0.52}
    if k=='Curb': sc={'Darken':0.5,'RoughMul':0.42}
    if k in ('Shop','Stone2','Trim'): sc['Darken']=0.38
    if k=='Pavement': sc={'Darken':0.5,'RoughMul':0.45,'Puddles':0.40,'UseWorldUV':1.0,'WorldSize':150.0}
    i=mi('MI_'+k,wet,sc,{},{n:t[n] for n in ('B','N','ORM')})
    for a in mesh[k]:
      a.set_material(0,i)
      bs=a.get_editor_property('body_setup')
      if bs: bs.set_editor_property('collision_trace_flag',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
  mi('MI_Glass',flat,{'Rough':0.06}); mi('MI_Dark',flat,{'Rough':0.9},{'Color':(0.004,0.004,0.005,1)})
  mi('MI_Iron',flat,{'Rough':0.35,'Metal':0.6},{'Color':(0.02,0.022,0.025,1)})
  mi('MI_WinWarm',flat,{'GlowAmt':1.3},{'Glow':(1.0,0.50,0.17,1)}); mi('MI_WinCool',flat,{'GlowAmt':0.8},{'Glow':(0.55,0.75,1.0,1)})
  mi('MI_Lamp',flat,{'GlowAmt':30.0},{'Glow':(1.0,0.60,0.26,1)})
  mi('MI_Rain1',rain,{'Cols':190.0,'Amt':0.16,'Len':110.0}); mi('MI_Rain2',rain,{'Cols':420.0,'Amt':0.15,'Len':150.0,'Speed':5.0,'Wid':0.14}); mi('MI_Rain3',rain,{'Cols':800.0,'Amt':0.13,'Len':210.0,'Speed':3.6,'Wid':0.18})
  unreal.EditorLoadingAndSavingUtils.save_dirty_packages(False,True)
  print('QQE materials done',{k:len(v) for k,v in tex.items()})
run()
