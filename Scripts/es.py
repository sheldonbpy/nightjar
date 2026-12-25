import unreal,time,builtins
S='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/shots/'
def go(cams):
  U=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); q={'i':-1,'n':0}
  def tk(dt):
    q['n']+=1
    if q['i']<0 or q['n']>110:
      q['i']+=1; q['n']=0
      if q['i']>=len(cams): unreal.unregister_slate_post_tick_callback(h); return
      n,p,l=cams[q['i']]; U.set_level_viewport_camera_info(unreal.Vector(*p),unreal.MathLibrary.find_look_at_rotation(unreal.Vector(*p),unreal.Vector(*l)))
    if q['n']==70: unreal.AutomationLibrary.take_high_res_screenshot(1280,720,S+cams[q['i']][0]+'.png')
  h=unreal.register_slate_post_tick_callback(tk)
