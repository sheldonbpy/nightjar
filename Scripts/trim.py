import unreal
E=unreal.EditorAssetLibrary; n=0
def cap(d,f):
  global n
  for p in E.list_assets(d,True):
    a=E.find_asset_data(p.split('.')[0])
    if str(a.asset_class_path.asset_name)!='Texture2D': continue
    t=a.get_asset(); m=f(p,max(t.blueprint_get_size_x(),t.blueprint_get_size_y()))
    if m and t.get_editor_property('max_texture_size')!=m and not t.get_editor_property('virtual_texture_streaming'): t.set_editor_property('max_texture_size',m); E.save_loaded_asset(t); n+=1
cap('/Game/Outfits',lambda p,s: 1024 if ('_AO' in p or 'stitches' in p) and s>1024 else 2048 if s>2048 else 0)
cap('/Game/MetaHumans',lambda p,s: 1024 if s>1024 and not 'MHC_Kade' in p and ('Eye' in p or 'Teeth' in p or 'Cards' in p) else 1024 if s>1024 and ('Teeth' in p or 'Cards' in p) else 0)
cap('/Game/Merrow/Kits/Road',lambda p,s: 2048 if s>2048 and (p.endswith('_H') or p.endswith('_ORM')) else 0)
unreal.SystemLibrary.execute_console_command(None,'r.Streaming.PoolSize 1600')
print('QT trimmed',n)
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
exec(open(B+'all.py').read(),{})
import builtins; builtins.qmap='L_OldQuay'; exec(open(B+'t16.py').read(),globals())
