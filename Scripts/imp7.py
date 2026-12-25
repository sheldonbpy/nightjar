import unreal,os
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; ts=[]
for d,dst in (('snd7','/Game/Merrow/Audio'),('ui','/Game/Merrow/UI/T')):
  if not os.path.isdir(B+d): continue
  for f in os.listdir(B+d):
    if f[-4:] not in ('.wav','.png'): continue
    t=unreal.AssetImportTask(); t.filename=B+d+'/'+f; t.destination_path=dst; t.automated=True; t.save=True; t.replace_existing=True; t.replace_existing_settings=False; ts.append(t)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(ts)
E=unreal.EditorAssetLibrary
for p in E.list_assets('/Game/Merrow/UI/T'):
  a=unreal.load_asset(p.split('.')[0])
  for x,y in (('compression_settings',unreal.TextureCompressionSettings.TC_EDITOR_ICON),('mip_gen_settings',unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS),('lod_group',unreal.TextureGroup.TEXTUREGROUP_UI),('never_stream',True)): a.set_editor_property(x,y)
  E.save_loaded_asset(a)
print('QT imp7',len(ts))
