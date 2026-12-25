import unreal
E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary; B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; o=open(B+'teeth.txt','w')
for w in ('Kade','Owen','Rook2'):
  m=unreal.load_asset('/Game/MetaHumans/MHC_%s/Face/Materials/MI_Teeth_Baked'%w); o.write('%s parent %s\n'%(w,m.get_editor_property('parent').get_path_name()))
  for n in ML.get_texture_parameter_names(m):
    t=ML.get_material_instance_texture_parameter_value(m,n); o.write('  %s %s\n'%(n,t.get_path_name() if t else None))
    if t and t.get_name()=='T_Teeth_BC' and 'MHC_' in t.get_path_name(): t.set_editor_property('adjust_brightness',.40); t.set_editor_property('adjust_saturation',.62); E.save_loaded_asset(t); o.write('   adjusted %s\n'%t.get_path_name())
o.close()
