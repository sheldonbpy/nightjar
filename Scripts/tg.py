exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/harness.py').read(),globals())
V=unreal.Vector
def guard(s): return [a for a in unreal.GameplayStatics.get_all_actors_of_class(s.w(),unreal.Actor) if a.get_name().startswith('BP_Guard_C')][0]
def brain(s): return [a for a in unreal.GameplayStatics.get_all_actors_of_class(s.w(),unreal.Actor) if a.get_name().startswith('BP_GuardBrain')][0]
def st(s,n=''):
  k=[a for a in unreal.GameplayStatics.get_all_actors_of_class(s.w(),unreal.Actor) if 'MHC_Kade' in a.get_name()][0]; b=[c for c in k.get_components_by_class(unreal.SkeletalMeshComponent) if c.get_name()=='Body'][0]; h=b.get_socket_location('head'); p=s.pawn().get_actor_location(); g=guard(s).get_actor_location(); b=brain(s)
  s.P(n,'t',round(unreal.GameplayStatics.get_time_seconds(s.w())-s.t0,1),'kade',round(p.x),round(p.y),round(p.z),'head',round(h.z),'guard',round(g.x),round(g.y),'susp',round(b.get_editor_property('Susp'),2),'alert',b.get_editor_property('Alert'),'caught',b.get_editor_property('Caught'))
def skip(s): s.pc()
def tp(x,y,yaw=0,z=88): return lambda s:(s.pawn().teleport(V(x,y,z),unreal.Rotator(0,0,yaw)),s.pc().set_control_rotation(unreal.Rotator(0,-8,yaw)))
steps=[(20.6,lambda s:(tp(1400,318,0,114)(s),s.key('/Game/Input/IA_Crouch'))),(22.6,lambda s:s.shot('g_a')),(23.5,tp(2620,640)),(26,lambda s:s.shot('g_b')),(29,tp(3030,318)),(31.5,lambda s:s.shot('g_c')),(33.5,lambda s:s.shot('g_d')),(35,lambda s:s.key('/Game/Input/IA_Crouch')),(37.5,lambda s:(st(s,'STOOD'),s.shot('g_e')))]+[(21+i,(lambda s:st(s))) for i in range(18)]
def rec0(s): unreal.AudioMixerLibrary.start_recording_output(s.w(),42.0,None)
def rec1(s): unreal.AudioMixerLibrary.stop_recording_output(s.w(),unreal.AudioRecordingExportType.WAV_FILE,'quay','',None,None)
steps+=[(0.0,rec0),(39.5,rec1)]
Run(steps,'tg',40)
