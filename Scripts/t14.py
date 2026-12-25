import unreal,builtins,time
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
LE=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); U=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); LE.load_level('/Game/Merrow/Maps/L_Rooftop'); LE.editor_request_begin_play(); q={'q0':None,'d':set()}
S=[1.6,4.5,8.5,9.6,12,15.5,18,20.5,23.5]
def tk(dt):
  w=U.get_game_world()
  if not w: return
  if q['q0'] is None: q['q0']=time.time()
  l=time.time()-q['q0']
  for i,a in enumerate(S):
    if l>a and i not in q['d']: q['d'].add(i); unreal.SystemLibrary.execute_console_command(w,'HighResShot 1280x720 filename="%sshots/rf%d.png"'%(B,i+1),None)
  if l>25: unreal.unregister_slate_post_tick_callback(h); LE.editor_request_end_play()
h=unreal.register_slate_post_tick_callback(tk)
