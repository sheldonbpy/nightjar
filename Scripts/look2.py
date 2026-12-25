import unreal
E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; n=0
def S(p,s={},v={}):
  global n
  m=unreal.load_asset(p)
  if not isinstance(m,unreal.MaterialInstanceConstant): return
  names=[str(x) for x in ML.get_scalar_parameter_names(m)]
  for a,b in s.items():
    if a in names: ML.set_material_instance_scalar_parameter_value(m,a,b)
  for a,b in v.items(): ML.set_material_instance_vector_parameter_value(m,a,unreal.LinearColor(*b))
  ML.update_material_instance(m); E.save_loaded_asset(m); n+=1
for w in ('Kade','Owen','Rook2'): S('/Game/MetaHumans/MHC_%s/Face/Materials/MI_Teeth_Baked'%w,{'Tongue Basecolor Value':.22,'Tongue Basecolor Saturation':-.25,'Tongue Specular':.18,'Tongue Roughness':.5,'Gums Basecolor Value':.34,'Gum Line Basecolor Value':.45,'Teeth Basecolor Value':.52,'Mouth Occlusion Amount':3.0,'Gums Scatter Depth':.4,'Tongue Scatter Depth':.35})
H=dict(hairMelanin=1.0,hairRedness=0.0,MelaninVariationFine=.15,MelaninVariationRough=.08,Spec0=.16,Spec1=.26,HairRoughness=.46,RIntensity=.10,TRTIntensity=.02)
for d in ('/Game/Merrow/Materials/Kade','/Game/MetaHumans/MHC_Kade/Grooms'):
  for p in E.list_assets(d,True):
    if 'Hair' in p: S(p.split('.')[0],H)
for p in E.list_assets('/Game/MetaHumans/MHC_Rook2/Grooms',True): S(p.split('.')[0],{'hairMelanin':.86,'hairRedness':.12,'MelaninVariationFine':.3,'Spec0':.22,'Spec1':.35})
print('QT look2',n)
g={}; exec(open(B+'flat.py').read(),g); g['mats'](g['meshes']()); g={}; exec(open(B+'dress.py').read(),g)
exec(open(B+'all.py').read(),{})
exec(open(B+'t12.py').read(),globals())
