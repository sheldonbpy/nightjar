
import unreal,re
ML=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty; E=unreal.EditorAssetLibrary
def tune(p,col,ro,bead,dens,bump=1.0):
  m=unreal.load_asset(p); I=lambda e:list(ML.get_inputs_for_material_expression(m,e)); mk=ML.get_material_property_input_node(m,MP.MP_MATERIAL_ATTRIBUTES); i=I(mk)
  bc=I(i[0]); bc[1].set_editor_property('const_b',col)
  r=i[3]
  if bead is not None:
    r.set_editor_property('const_b',bead); q=I(r); cu=I(q[2])[0] if I(q[2]) else None; r=q[0]
    if isinstance(cu,unreal.MaterialExpressionCustom): cu.set_editor_property('code',re.sub('1.0-[0-9.]+[*]M','1.0-%s*M'%dens,re.sub('d.xz[*]b[*][0-9.]+','d.xz*b*%s'%bump,cu.get_editor_property('code'))))
    else: print('QQO no bead node',p)
  mn=I(r)[1]; mn.set_editor_property('const_b',ro)
  ML.recompile_material(m); E.save_loaded_asset(m); print('QQO tuned',m.get_name(),type(mn).__name__,type(bc[1]).__name__)
