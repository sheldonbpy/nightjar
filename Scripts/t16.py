# watches a real play-through (real keys): log every half second, a picture every 3 s
import unreal,builtins,time,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; LE=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); U=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); G=unreal.GameplayStatics
LE.load_level('/Game/Merrow/Maps/'+getattr(builtins,'qmap','L_OldQuay')); LE.editor_request_begin_play(); O=open(B+'t16.txt','w'); q={'t0':time.time(),'l':0,'s':0,'n':0,'k':0,'seen':False}
def ob(w,n):
  r=[a for a in G.get_all_actors_of_class(w,unreal.Actor) if a.get_name().startswith(n)]; return r[0] if r else None
def tk(dt):
  try:
    n=time.time()-q['t0']; w=U.get_game_world(); q['n']+=1
    if not w:
      if q['seen'] or n>60: O.write('ended\n'); O.close(); unreal.unregister_slate_post_tick_callback(h)
      return
    q['seen']=True
    if n>getattr(builtins,'qlen',420): LE.editor_request_end_play(); return
    if n-q['l']>.5:
      fps=q['n']/(n-q['l']); q['l']=n; q['n']=0; s=ob(w,'BP_Story_C'); b=ob(w,'BP_GuardBrain'); g=ob(w,'BP_Guard_C'); p=G.get_player_pawn(w,0)
      if s and b and g and p:
        a=p.get_actor_location(); c=g.get_actor_location(); O.write('%.1f x %d y %d spd %d | g %d %d yaw %d susp %.2f can %s TD %.1f caught %s | DS %s P %s FT %.1f Done %s fps %d %s\n'%(n,a.x,a.y,p.get_velocity().length(),c.x,c.y,g.get_actor_rotation().yaw,b.get_editor_property('Susp'),b.get_editor_property('CanTD'),b.get_editor_property('TDT'),b.get_editor_property('Caught'),s.get_editor_property('DS'),s.get_editor_property('Prompt'),s.get_editor_property('FT'),s.get_editor_property('Done'),fps,s.get_editor_property('CurText')[:9]))
      else: O.write('%.1f %s fps %d\n'%(n,w.get_name(),fps))
      O.flush()
    if n-q['s']>3: q['s']=n; q['k']+=1; unreal.SystemLibrary.execute_console_command(w,'HighResShot 1280x720 filename="%sshots/z%d.png"'%(B,q['k']),None); O.write('   shot z%d\n'%q['k'])
  except Exception: O.write(traceback.format_exc()[-300:]+'\n'); O.flush()
h=unreal.register_slate_post_tick_callback(tk)
