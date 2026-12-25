
import unreal,traceback
E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty; D='/Game/Merrow/Materials/Kade'
MPCa=unreal.load_asset('/Game/Merrow/Materials/MPC_Weather')
F1=unreal.CustomMaterialOutputType.CMOT_FLOAT1; F3=unreal.CustomMaterialOutputType.CMOT_FLOAT3
def wetify(m,kind):
  def X(c,**k):
    e=ML.create_material_expression(m,getattr(unreal,'MaterialExpression'+c),2400,0)
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
  def C(a,b,i,o=''):
    ok=ML.connect_material_expressions(a,o,b,i)
    if not ok: print('QQM link fail',kind,a.get_name(),repr(o),b.get_name(),repr(i))
    return ok
  def cust(code,ins,ot):
    e=X('Custom',code=code,output_type=ot); l=[]
    for i in ins: q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
    e.set_editor_property('inputs',l); return e
  src=ML.get_material_property_input_node(m,MP.MP_MATERIAL_ATTRIBUTES); so=ML.get_material_property_input_node_output_name(m,MP.MP_MATERIAL_ATTRIBUTES)
  if not src: print('QQM no attribute input on',m.get_name()); return False
  br=X('BreakMaterialAttributes'); mk=X('MakeMaterialAttributes')
  bi=[str(x) for x in ML.get_material_expression_input_names(br)]; ML.connect_material_expressions(src,so,br,bi[0] if bi else '')
  names=[str(x) for x in ML.get_material_expression_input_names(mk)]; print('QQM',kind,m.get_name(),'src',src.get_class().get_name(),'in',names)
  W=X('CollectionParameter',collection=MPCa,parameter_name='Wetness'); N=X('VertexNormalWS'); pp=X('PreSkinnedPosition'); vi=X('VertexInterpolator'); ML.connect_material_expressions(pp,'',vi,''); tm=X('Time')
  if kind=='hair': mask=cust('return saturate(W*1.15);',['W'],F1)
  else: mask=cust('float n=frac(sin(dot(floor(P/3.0),float3(12.9,78.2,37.7)))*43758.5); float s=0.5+0.5*sin(P.x*0.35+sin(P.z*0.22)*2.0)*sin(P.y*0.41+P.z*0.13); return saturate(W*2.0-(1.0-saturate(N.z*0.5+0.5))*0.62-s*0.33-n*0.05);',['W','N','P'],F1); C(N,mask,'N'); C(vi,mask,'P')
  C(W,mask,'W')
  col={'cloth':0.40,'skin':0.86,'hair':0.50}[kind]; ro={'cloth':0.27,'skin':0.24,'hair':0.20}[kind]
  ov={}
  a=X('Multiply',const_b=col); C(br,a,'A','BaseColor'); l=X('LinearInterpolate'); C(br,l,'A','BaseColor'); C(a,l,'B'); C(mask,l,'Alpha'); ov['BaseColor']=l
  mn=X('Min',const_b=ro); C(br,mn,'A','Roughness'); l=X('LinearInterpolate'); C(br,l,'A','Roughness'); C(mn,l,'B'); C(mask,l,'Alpha'); rough=l; ov['Roughness']=l
  if kind!='hair':
    sz={'skin':'0.55','cloth':'0.8'}[kind]
    bd=cust('float3 o=0; for(int k=0;k<2;k++){ float s='+sz+'*(1.0+k*0.9); float3 q=P/s+k*5.3; q.z+=Tm*0.05*(1.0+k); float3 i=floor(q); float h=frac(sin(dot(i,float3(127.1,311.7,74.7)))*43758.5); float h2=frac(h*77.3); float3 d=frac(q)-0.5-(float3(h,h2,frac(h2*31.7))-0.5)*0.35; float r=length(d*float3(1,1,0.75)); float b=smoothstep(0.30,0.16,r)*step(1.0-0.34*M,h2); o+=float3(d.xz*b*3.2,b);} return float3(o.xy,saturate(o.z));',['P','Tm','M'],F3); C(vi,bd,'P'); C(tm,bd,'Tm'); C(mask,bd,'M')
    zz=X('ComponentMask',r=False,g=False,b=True,a=False); C(bd,zz,''); xy=X('ComponentMask',r=True,g=True,b=False,a=False); C(bd,xy,'')
    l2=X('LinearInterpolate',const_b=0.05); C(rough,l2,'A'); C(zz,l2,'Alpha'); ov['Roughness']=l2
    if m.get_editor_property('tangent_space_normal'):
      ap=X('AppendVector'); z0=X('Constant',r=0.0); C(xy,ap,'A'); C(z0,ap,'B'); ad=X('Add'); C(br,ad,'A','Normal'); C(ap,ad,'B'); nz=X('Normalize'); C(ad,nz,''); ov['Normal']=nz
  nuv=m.get_editor_property('num_customized_u_vs') if True else 0
  for n in names:
    k=n.replace(' ','')
    if k in ov: C(ov[k],mk,n); continue
    if k.startswith('CustomizedUV') and int(''.join(c for c in k if c.isdigit()))>=nuv: continue
    if not ML.connect_material_expressions(br,k,mk,n) and not ML.connect_material_expressions(br,n,mk,n): print('QQM skip',n)
  if not ML.connect_material_property(mk,'',MP.MP_MATERIAL_ATTRIBUTES): print('QQM final link failed')
  ML.recompile_material(m); E.save_loaded_asset(m); return True
def dup(p,n):
  q=D+'/'+n
  if E.does_asset_exist(q): E.delete_asset(q)
  return E.duplicate_asset(p,q)
masters={}; mids={}
def rechain(mi,kind):
  key=mi.get_path_name()
  if key in mids: return mids[key]
  if isinstance(mi,unreal.Material):
    n=dup(key.split('.')[0],mi.get_name()+'_Wet'); wetify(n,kind); mids[key]=n; return n
  par=rechain(mi.get_editor_property('parent'),kind); n=dup(key.split('.')[0],mi.get_name()+'_Wet'); ML.set_material_instance_parent(n,par); ML.update_material_instance(n); E.save_loaded_asset(n); mids[key]=n; return n
try:
  o='/Game/Outfits/techwearOutfit/techwearOutfit/Common/Materials/M_fabric_simpler'
  if not E.does_asset_exist(o+'_Orig'):
    E.duplicate_asset(o,o+'_Orig'); E.save_asset(o+'_Orig'); wetify(unreal.load_asset(o),'cloth')
  bp=unreal.load_asset('/Game/MetaHumans/MHC_Kade/BP_MHC_Kade'); ss=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); done=set()
  for h in ss.k2_gather_subobject_data_for_blueprint(bp):
    c=unreal.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(h))
    if not isinstance(c,unreal.MeshComponent) or c.get_name() in done: continue
    done.add(c.get_name()); n=c.get_name(); ms=list(c.get_materials()); ov=list(c.get_editor_property('override_materials')); ch=False
    for i,m in enumerate(ms):
      if not m or m.get_name().endswith('_Wet'): continue
      b=m.get_base_material().get_name(); kind='skin' if b=='M_skin_unified_baked' and i in (0,8) else 'hair' if b=='M_hair_v4' and n.startswith(('Hair','Beard','Mustache')) and i==0 else None
      if not kind: continue
      while len(ov)<=i: ov.append(None)
      ov[i]=rechain(m,kind); ch=True; print('QQM set',n,i,ov[i].get_name())
    if ch: c.set_editor_property('override_materials',ov)
  unreal.BlueprintEditorLibrary.compile_blueprint(bp); E.save_loaded_asset(bp); print('QQM done')
except Exception:
  for l in traceback.format_exc().splitlines(): print('QQM',l[:210])
