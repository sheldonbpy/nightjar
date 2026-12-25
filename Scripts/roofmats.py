import unreal,traceback
E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; T=unreal.AssetToolsHelpers.get_asset_tools(); D='/Game/Merrow/Materials'; MP=unreal.MaterialProperty
F1=unreal.CustomMaterialOutputType.CMOT_FLOAT1; F3=unreal.CustomMaterialOutputType.CMOT_FLOAT3; EX=unreal.WorldPositionIncludedOffsets.WPT_EXCLUDE_ALL_SHADER_OFFSETS
class M:
  def __init__(s,n,**k):
    p=D+'/'+n; s.m=unreal.load_asset(p) if E.does_asset_exist(p) else T.create_asset(n,D,unreal.Material,unreal.MaterialFactoryNew()); ML.delete_all_material_expressions(s.m)
    for a,b in k.items(): s.m.set_editor_property(a,b)
  def X(s,c,**k):
    e=ML.create_material_expression(s.m,getattr(unreal,'MaterialExpression'+c))
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
  def H(s,code,ot,**ins):
    e=s.X('Custom',code=code,output_type=ot); l=[]
    for i in ins: q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
    e.set_editor_property('inputs',l)
    for i,a in ins.items(): ML.connect_material_expressions(a,'',e,i)
    return e
  def S(s,n,v): return s.X('ScalarParameter',parameter_name=n,default_value=v)
  def CP(s,n,i): return s.X('ScalarParameter',parameter_name=n,default_value=0.0,use_custom_primitive_data=True,primitive_data_index=i)
  def out(s,e,p): ML.connect_material_property(e,'',p)
  def done(s): ML.recompile_material(s.m); E.save_loaded_asset(s.m); return s.m
HN='struct Q{ float h(float2 p){ return frac(sin(dot(p,float2(127.1,311.7)))*43758.5453);} float n(float2 p){ float2 i=floor(p),f=frac(p); f=f*f*(3-2*f); return lerp(lerp(h(i),h(i+float2(1,0)),f.x),lerp(h(i+float2(0,1)),h(i+float2(1,1)),f.x),f.y);} float b(float2 p){ return n(p/90)*.55+n(p/31+7)*.28+n(p/9)*.12+n(p/2.6)*.05; } }; Q q; '
def snow():
  m=M('M_Snow'); w=m.X('WorldPosition'); vn=m.X('VertexNormalWS')
  m.out(m.H(HN+'float b=q.b(P.xy+P.z*0.7); float sp=step(0.985,q.h(floor(P.xy*2.2)))*0.35; return lerp(float3(0.42,0.50,0.62),float3(0.80,0.85,0.92),smoothstep(0.25,0.75,b))+sp;',F3,P=w),MP.MP_BASE_COLOR)
  m.out(m.H(HN+'float e=1.4; float2 p=P.xy+P.z*0.7; float a=q.b(p); return normalize(float3((a-q.b(p+float2(e,0)))*9.0,(a-q.b(p+float2(0,e)))*9.0,1));',F3,P=w),MP.MP_NORMAL)
  m.out(m.S('Rough',0.62),MP.MP_ROUGHNESS); m.done()
def city():
  m=M('M_City'); w=m.X('WorldPosition'); vn=m.X('VertexNormalWS'); o=m.X('ObjectPositionWS')
  m.out(m.H(HN+'''float u=abs(N.x)>0.5?P.y:P.x; float2 c=float2(u/210.0+17.0,P.z/320.0); float2 i=floor(c),f=frac(c); float s=O.x*0.013+O.y*0.021; float h=q.h(i+s); float fl=q.h(float2(i.y,s)); float lit=step(0.70-0.35*step(0.9,fl),h);
float w=step(0.16,f.x)*step(f.x,0.84)*step(0.22,f.y)*step(f.y,0.78); float k=q.h(i*3.1+s); float3 col=k<0.72?float3(1.0,0.56,0.22):float3(0.62,0.80,1.0); return col*w*lit*(0.25+1.1*q.h(i+9.0))*step(abs(N.z),0.5)*Amt;''',F3,P=w,N=vn,O=o,Amt=m.S('Amt',22.0)),MP.MP_EMISSIVE_COLOR)
  m.out(m.H('return N.z>0.5?float3(0.16,0.19,0.24):float3(0.018,0.02,0.026);',F3,N=vn),MP.MP_BASE_COLOR); m.out(m.S('R',0.8),MP.MP_ROUGHNESS); m.done()
def fall():
  m=M('M_Snowfall',blend_mode=unreal.BlendMode.BLEND_ADDITIVE,shading_model=unreal.MaterialShadingModel.MSM_UNLIT,two_sided=True)
  w=m.X('WorldPosition',world_position_shader_offset=EX); o=m.X('ObjectPositionWS'); c=m.X('CameraPositionWS'); d=m.X('Subtract'); ML.connect_material_expressions(c,'',d,'A'); ML.connect_material_expressions(o,'',d,'B'); m.out(d,MP.MP_WORLD_POSITION_OFFSET)
  L=m.X('Subtract'); ML.connect_material_expressions(w,'',L,'A'); ML.connect_material_expressions(o,'',L,'B'); t=m.X('Time')
  m.out(m.H('''float R=length(L.xy); float an=atan2(L.y,L.x); float o=0; for(int k=0;k<3;k++){ float cs=Cell*(1.0+k*0.45); float cols=floor(6.2831853*R/cs); float sd=(k%2==0?1.0:0.8);
 float gust=sin(Tm*0.7+k)*0.22+sin(Tm*1.9+k*2.0)*0.10; float2 v=float2(sin(an-0.6)*Wind*sd, Fall*sd); float2 p=float2(an/6.2831853*cols, (L.z+Cam.z)/cs)+float2(v.x*Tm/cs+gust*2.0*Wind/300.0, v.y*Tm/cs); p.x+=0.18*sin(p.y*1.7+k); float2 i=floor(p); i.x=i.x-cols*floor(i.x/cols); float2 f=frac(p);
 float h=frac(sin(dot(i+k*13.0,float2(127.1,311.7)))*43758.5453); float h2=frac(h*91.17),h3=frac(h*417.3); float2 q=f-float2(0.25+0.5*h2,0.25+0.5*h3); float2 dir=normalize(v+0.001); float al=dot(q,dir), ac=dot(q,float2(-dir.y,dir.x)); float r=Size*(0.45+0.9*h3*h3); float dd=length(float2(al/Streak,ac)); o+=smoothstep(r,r*0.25,dd)*step(1.0-Dens,h)*(0.4+0.6*h2); }
 return Tint*o*Amt*smoothstep(H,H*0.4,abs(L.z));''',F3,L=L,Cam=c,Tm=t,Cell=m.S('Cell',16.0),Wind=m.S('Wind',420.0),Fall=m.S('Fall',130.0),Size=m.S('Size',0.07),Streak=m.S('Streak',2.2),Dens=m.S('Dens',0.6),Amt=m.S('Amt',0.5),H=m.S('H',700.0),Tint=m.X('Constant3Vector',constant=unreal.LinearColor(.80,.88,1.0,1))),MP.MP_EMISSIVE_COLOR); r=m.done()
  for n,sc in (('MI_Snow1',dict(Cell=11,Size=.045,Dens=.30,Amt=.55,Wind=260,Fall=70,Streak=1.5,H=160)),('MI_Snow2',dict(Cell=17,Size=.075,Dens=.5,Amt=.6,Wind=420,Fall=120,Streak=1.35,H=500)),('MI_Snow3',dict(Cell=26,Size=.085,Dens=.6,Amt=.5,Wind=520,Fall=150,Streak=1.3,H=1300)),('MI_Snow4',dict(Cell=60,Size=.085,Dens=.65,Amt=.4,Wind=700,Fall=220,Streak=1.3,H=3500))):
    p=D+'/'+n; i=unreal.load_asset(p) if E.does_asset_exist(p) else T.create_asset(n,D,unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,r)
    for a,b in sc.items(): ML.set_material_instance_scalar_parameter_value(i,a,float(b))
    ML.update_material_instance(i); E.save_loaded_asset(i)
def cover():
  m=M('M_SnowCover',blend_mode=unreal.BlendMode.BLEND_TRANSLUCENT,two_sided=False); m.m.set_editor_property('translucency_lighting_mode',unreal.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING)
  try: ML.set_base_material_usage(m.m,unreal.MaterialUsage.MATUSAGE_SKELETAL_MESH)
  except Exception: pass
  w0=m.X('PreSkinnedPosition'); w=m.X('VertexInterpolator'); ML.connect_material_expressions(w0,'',w,''); n=m.X('VertexNormalWS')
  m.out(m.X('Constant3Vector',constant=unreal.LinearColor(.78,.84,.92,1)),MP.MP_BASE_COLOR); m.out(m.S('Rough',0.7),MP.MP_ROUGHNESS)
  m.out(m.H(HN+'float b=q.n(P.xz*0.55+P.y*0.4)*.5+q.n(P.xz*1.7+P.y)*.3+q.n(P.xz*6.0+P.y*3.0)*.2; return smoothstep(0.42,0.62,b*0.75+saturate(N.z)*0.55-0.10)*Amt*smoothstep(0.1,0.55,N.z);',F1,P=w,N=n,Amt=m.S('Amt',0.92)),MP.MP_OPACITY); m.done()
def breath():
  m=M('M_Breath',blend_mode=unreal.BlendMode.BLEND_ADDITIVE,shading_model=unreal.MaterialShadingModel.MSM_UNLIT,two_sided=True); uv=m.X('TextureCoordinate'); w=m.X('WorldPosition',world_position_shader_offset=EX); o=m.X('ObjectPositionWS'); L=m.X('Subtract'); ML.connect_material_expressions(w,'',L,'A'); ML.connect_material_expressions(o,'',L,'B'); a=m.CP('Age',0)
  m.out(m.H('float3 f=normalize(ResolvedView.ViewForward); float3 r=normalize(cross(float3(0,0,1),f)); float3 u=cross(f,r); float s=6.0+34.0*pow(saturate(A/1.6),0.6); return r*(UV.x-0.5)*s+u*(0.5-UV.y)*s+float3(0.8,0.35,0.12)*24.0*A-L;',F3,UV=uv,L=L,A=a),MP.MP_WORLD_POSITION_OFFSET)
  m.out(m.H(HN+'float2 p=(UV-0.5)*2.0; float n=q.n(p*2.2+float2(A*1.1,3.0-A))*.6+q.n(p*5.0+float2(7.0,A*2.0))*.4; float m=smoothstep(1.0,0.1,length(p)+(n-0.5)*0.9); return float3(0.75,0.86,1.0)*m*n*smoothstep(0.0,0.12,A)*pow(saturate(1.0-A/1.6),1.6)*Amt;',F3,UV=uv,A=a,Amt=m.S('Amt',0.11)),MP.MP_EMISSIVE_COLOR); m.done()
def screen():
  p=D+'/RT_Live'; r=unreal.load_asset(p) if E.does_asset_exist(p) else T.create_asset('RT_Live',D,unreal.TextureRenderTarget2D,unreal.TextureRenderTargetFactoryNew()); r.set_editor_property('size_x',768); r.set_editor_property('size_y',432); E.save_loaded_asset(r)
  m=M('M_LiveScreen',shading_model=unreal.MaterialShadingModel.MSM_UNLIT); uv=m.X('TextureCoordinate'); t=m.X('TextureSampleParameter2D',parameter_name='Tex',texture=r); 
  e=m.X('Custom',code='float2 g=frac(UV*float2(240,135)); float led=smoothstep(0.0,0.35,g.x)*smoothstep(0.0,0.35,g.y); float2 b=UV; float tag=step(0.04,b.x)*step(b.x,0.17)*step(0.06,b.y)*step(b.y,0.16); float bar=step(0.82,b.y); float3 c=lerp(C*2.2,float3(0.9,0.03,0.02),tag); c=lerp(c,float3(0.55,0.03,0.03),bar*0.9); return c*(0.45+0.55*led)*Amt;',output_type=F3); l=[]
  for i in ('UV','C','Amt'): q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
  e.set_editor_property('inputs',l); ML.connect_material_expressions(uv,'',e,'UV'); ML.connect_material_expressions(t,'RGB',e,'C'); ML.connect_material_expressions(m.S('Amt',0.55),'',e,'Amt'); m.out(e,MP.MP_EMISSIVE_COLOR); m.done()
def run():
  for f in (snow,city,fall,cover,breath,screen):
    try: f(); print('QM ok',f.__name__)
    except Exception:
      for l in traceback.format_exc().splitlines()[-3:]: print('QM',f.__name__,l[:250])
