# whole game from the first second: real time, crosses the level change, pictures, fps, log
import unreal,builtins,time,traceback
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; O=open(B+'tfin.txt','w'); P=lambda *a:(O.write(' '.join(map(str,a))+'\n'),O.flush())
LE=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); U=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); LE.load_level('/Game/Merrow/Maps/L_Rooftop'); LE.editor_request_begin_play(); G=unreal.GameplayStatics; V=unreal.Vector
q={'t':time.time(),'n':0,'l':time.time(),'c':None,'done':set()}
def ob(w,n):
  r=[a for a in G.get_all_actors_of_class(w,unreal.Actor) if a.get_name().startswith(n)]; return r[0] if r else None
def shot(w,n): unreal.SystemLibrary.execute_console_command(w,'HighResShot 1280x720 filename="%sshots/%s.png"'%(B,n),None)
def behind(w): g=ob(w,'BP_Guard_C'); p=g.get_actor_location()-g.get_actor_forward_vector()*125; G.get_player_pawn(w,0).teleport(V(p.x,p.y,p.z+3),g.get_actor_rotation()); G.get_player_controller(w,0).set_control_rotation(unreal.Rotator(0,-8,g.get_actor_rotation().yaw))
def tp(x,y,yaw): return lambda w:(G.get_player_pawn(w,0).teleport(V(x,y,100),unreal.Rotator(0,0,yaw)),G.get_player_controller(w,0).set_control_rotation(unreal.Rotator(0,-6,yaw)))
def stick(w):
  if not ob(w,'BP_GuardBrain').get_editor_property('TD'): behind(w)
S=[(1.5,lambda w:shot(w,'a1')),(6,lambda w:shot(w,'a2')),(13,lambda w:shot(w,'a3')),(20.6,lambda w:shot(w,'a4'))]
S+=[(36+i*.8,stick) for i in range(12)]+[(47,lambda w:shot(w,'a5')),(49,tp(4060,460,0))]+[(48+i*.01,lambda w:None) for i in range(1)]+[(78,tp(4970,430,-45)),(79.5,lambda w:shot(w,'a6'))]
def tk(dt):
  try:
    n=time.time(); w=U.get_game_world(); q['n']+=1
    if not w:
      if n-q['t']>25: P('ended'); O.close(); unreal.unregister_slate_post_tick_callback(h); builtins.qqh=None
      return
    nm=w.get_name()
    if nm!=q['c']: q['c']=nm; q['q0']=n; P('LEVEL',nm,'at',round(n-q['t'],1))
    lt=n-q['q0']; qu='OldQuay' in nm
    if n-q['l']>2:
      s=ob(w,'BP_Story_C') if qu else None; b=ob(w,'BP_GuardBrain') if qu else None; P(nm[-10:],round(lt,1),'fps',round(q['n']/(n-q['l'])),*( ['x',round(G.get_player_pawn(w,0).get_actor_location().x),'DS',s.get_editor_property('DS'),'FT',round(s.get_editor_property('FT'),1),'Done',s.get_editor_property('Done'),'P',s.get_editor_property('Prompt'),s.get_editor_property('PTxt'),'TD',round(b.get_editor_property('TDT'),1),'caught',b.get_editor_property('Caught'),'|',s.get_editor_property('CurText')[:36]] if s else [])); q['n']=0; q['l']=n
    for i,(a,f) in enumerate(S if qu else [(5,lambda w:shot(w,'a0'))]):
      if lt>a and (nm,i) not in q['done']: q['done'].add((nm,i)); f(w)
    if n-q['t']>200: LE.editor_request_end_play()
  except Exception: P(traceback.format_exc()[-400:])
h=unreal.register_slate_post_tick_callback(tk); builtins.qqh=h
