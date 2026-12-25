import unreal
E=unreal.EditorAssetLibrary; I='/Game/Input/'
m=unreal.load_asset(I+'IMC_Sandbox')
def k(n): x=unreal.Key(); x.import_text(n); return x
A=lambda n: unreal.load_asset(I+n)
if not E.does_asset_exist('/Game/Merrow/Anim/IMC_Sandbox_Original'): E.duplicate_asset(I+'IMC_Sandbox','/Game/Merrow/Anim/IMC_Sandbox_Original')
for a,ks in (('IA_NextPawn',('N','Gamepad_DPad_Left')),('IA_NextVisualOverride',('M','Gamepad_DPad_Right')),('IA_TeleportToTarget',('J',)),('IA_TriggerRagdoll',('R','Gamepad_FaceButton_Left')),('IA_Takedown',('LeftMouseButton','Gamepad_RightTrigger')),('IA_Walk',('LeftControl',)),('IA_Strafe',('MiddleMouseButton',))):
  for q in ks: m.unmap_key(A(a),k(q))
for a,q in (('IA_Crouch','LeftControl'),('IA_Walk','LeftAlt')):
  if q not in [str(x.get_editor_property('key').export_text()) for x in m.get_editor_property('default_key_mappings').get_editor_property('mappings') if x.get_editor_property('action')==A(a)]: m.map_key(A(a),k(q))
E.save_loaded_asset(m); print('QC',[(x.get_editor_property('action').get_name(),x.get_editor_property('key').export_text(),len(x.get_editor_property('modifiers')),len(x.get_editor_property('triggers'))) for x in m.get_editor_property('default_key_mappings').get_editor_property('mappings')])
