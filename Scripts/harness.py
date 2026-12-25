# one-shot play test: starts play, runs timed steps, saves pictures, stops play, removes itself
import unreal,builtins,time,traceback
S='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/shots/'
class Run:
  def __init__(s,steps,name,end,opts=None):
    s.steps=sorted(steps,key=lambda q:q[0]); s.name=name; s.end=end; s.t0=None; s.hold=[]; s.log=open(S+'../'+name+'.txt','w',encoding='utf-8')
    if getattr(builtins,'qqh',None):
      try: unreal.unregister_slate_post_tick_callback(builtins.qqh)
      except Exception: pass
    s.h=unreal.register_slate_post_tick_callback(s.tick); builtins.qqh=s.h
    s.les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); s.ues=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); s.les.editor_request_begin_play(); s.start=time.time()
  def P(s,*a): s.log.write(' '.join(str(x) for x in a)+'\n'); s.log.flush()
  def w(s): return s.ues.get_game_world()
  def pawn(s): return unreal.GameplayStatics.get_player_pawn(s.w(),0)
  def pc(s): return unreal.GameplayStatics.get_player_controller(s.w(),0)
  def cmd(s,c): unreal.SystemLibrary.execute_console_command(s.w(),c,s.pc())
  def shot(s,n,res='1280x720'): s.cmd('HighResShot %s filename="%s%s.png"'%(res,S,n))
  def key(s,ia,v=(1,0,0)): s.sub().inject_input_vector_for_action(unreal.load_asset(ia),unreal.Vector(*v),[],[])
  def sub(s):
    return [x for x in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if not x.get_name().startswith('Default')][-1]
  def tick(s,dt):
    try:
      if s.t0 is None:
        if s.w() and s.pc(): s.t0=unreal.GameplayStatics.get_time_seconds(s.w()); s.P('begun')
        elif time.time()-s.start>60: s.stop('no start')
        return
      if not s.w(): return s.stop('ended')
      if time.time()-s.start>s.end+30: s.les.editor_request_end_play(); return s.stop('too long')
      t=unreal.GameplayStatics.get_time_seconds(s.w())-s.t0
      for f in s.hold: f(s)
      while s.steps and s.steps[0][0]<=t:
        q=s.steps.pop(0)
        try: q[1](s)
        except Exception: s.P('ERR',q[0],traceback.format_exc()[-500:])
      if t>s.end: s.les.editor_request_end_play(); s.stop('done')
    except Exception: s.P('TICKERR',traceback.format_exc()[-500:]); s.stop('err')
  def stop(s,why):
    s.P(why); s.log.close(); unreal.unregister_slate_post_tick_callback(s.h); builtins.qqh=None
