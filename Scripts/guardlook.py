
import unreal
E=unreal.EditorAssetLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools(); ML=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty; D='/Game/Merrow/Materials'
p=D+'/M_Uniform'; m=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset('M_Uniform',D,unreal.Material,unreal.MaterialFactoryNew()); ML.delete_all_material_expressions(m); m.set_editor_property('used_with_skeletal_mesh',True); m.set_editor_property('used_with_morph_targets',True)
def X(c,**k):
  e=ML.create_material_expression(m,getattr(unreal,'MaterialExpression'+c))
  for a,b in k.items(): e.set_editor_property(a,b)
  return e
def C(a,b,i,o=''): 
  if not ML.connect_material_expressions(a,o,b,i): print('QRg bad',i)
k=unreal.load_asset('/Game/MetaHumans/Kellan/BP_Kellan'); ss=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); FO=unreal.SubobjectDataBlueprintFunctionLibrary.get_object
src={}
for h in ss.k2_gather_subobject_data_for_blueprint(k):
  o=FO(ss.k2_find_subobject_data_from_handle(h))
  if isinstance(o,unreal.SkeletalMeshComponent) and o.get_name().split('_')[0] in ('Torso','Legs','Feet'): mi=o.get_materials()[0]; src[o.get_name().split('_')[0]]={n:ML.get_material_instance_texture_parameter_value(mi,n) for n in ('BaseColor','Normal')}
t0=src['Torso']; vt=t0['BaseColor'].get_editor_property('virtual_texture_streaming'); print('QRg vt',vt)
bc=X('TextureSampleParameter2D',parameter_name='BaseColor',texture=t0['BaseColor'],sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_VIRTUAL_COLOR if vt else unreal.MaterialSamplerType.SAMPLERTYPE_COLOR)
nt=t0['Normal'].get_editor_property('virtual_texture_streaming'); nm=X('TextureSampleParameter2D',parameter_name='Normal',texture=t0['Normal'],sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_VIRTUAL_NORMAL if nt else unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
w=X('CollectionParameter',collection=unreal.load_asset(D+'/MPC_Weather'),parameter_name='Rain'); vn=X('VertexNormalWS'); ti=X('VectorParameter',parameter_name='Tint',default_value=unreal.LinearColor(0.012,0.016,0.028,1))
def cust(code,ins,ot):
  e=X('Custom',code=code,output_type=ot); l=[]
  for i in ins: q=unreal.CustomInput(); q.set_editor_property('input_name',i); l.append(q)
  e.set_editor_property('inputs',l)
  for i,(s,o) in ins.items(): C(s,e,i,o)
  return e
F1=unreal.CustomMaterialOutputType.CMOT_FLOAT1; F3=unreal.CustomMaterialOutputType.CMOT_FLOAT3
wm=cust('return saturate(W*(0.45+0.55*saturate(N.z*0.5+0.6)));',{'W':(w,''),'N':(vn,'')},F1)
ML.connect_material_property(cust('float l=dot(BC,float3(0.4,0.4,0.2)); return T.rgb*lerp(0.75,1.45,saturate(l*1.3))*lerp(1.0,0.55,M);',{'BC':(bc,'RGB'),'T':(ti,''),'M':(wm,'')},F3),'',MP.MP_BASE_COLOR)
ML.connect_material_property(cust('return lerp(0.82,0.52,M);',{'M':(wm,'')},F1),'',MP.MP_ROUGHNESS); s=X('Constant',r=0.35); ML.connect_material_property(s,'',MP.MP_SPECULAR); ML.connect_material_property(nm,'RGB',MP.MP_NORMAL); ML.recompile_material(m); E.save_loaded_asset(m)
q='/Game/Merrow/Blueprints/BP_GuardLook'
if E.does_asset_exist(q): E.delete_asset(q)
g=E.duplicate_asset('/Game/MetaHumans/Kellan/BP_Kellan',q)
for n,tint in (('Torso',(0.012,0.016,0.028,1)),('Legs',(0.009,0.010,0.013,1)),('Feet',(0.006,0.006,0.006,1))):
  ip=D+'/MI_Guard_'+n; i=unreal.load_asset(ip) if E.does_asset_exist(ip) else AT.create_asset('MI_Guard_'+n,D,unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,m)
  for a in ('BaseColor','Normal'): ML.set_material_instance_texture_parameter_value(i,a,src[n][a])
  ML.set_material_instance_vector_parameter_value(i,'Tint',unreal.LinearColor(*tint)); ML.update_material_instance(i); E.save_loaded_asset(i)
for h in ss.k2_gather_subobject_data_for_blueprint(g):
  o=FO(ss.k2_find_subobject_data_from_handle(h)); n=o.get_name().split('_')[0] if o else ''
  if isinstance(o,unreal.SkeletalMeshComponent) and n in src: o.set_editor_property('override_materials',[unreal.load_asset(D+'/MI_Guard_'+n)])
  if isinstance(o,unreal.LODSyncComponent): o.set_editor_property('forced_lod',2)
unreal.BlueprintEditorLibrary.compile_blueprint(g); E.save_loaded_asset(g); print('QRg look ok')
