import unreal,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
try:
  unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('/Game/Merrow/Maps/L_OldQuay')
  if unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world(): raise Exception('game is playing: stop it first')
  for f in ('weather.py',): exec(open(B+f).read(),{})
  for f in ('brain.py','cam.py','story.py','street.py'):
    g={}; exec(open(B+f,encoding='utf-8').read(),g); g['run'](*([False] if f=='street.py' else [])); print('QT ok',f)
  unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True); print('QT ALL DONE')
except Exception:
  for l in traceback.format_exc().splitlines(): print('QT',l[:300])
