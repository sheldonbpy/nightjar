exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/t5lib.py').read(),globals())
def behind(d):
  def f(s):
    g=guard(s); p=g.get_actor_location(); v=g.get_actor_forward_vector(); q=p-v*d; s.pawn().teleport(V(q.x,q.y,p.z+4),g.get_actor_rotation()); s.pc().set_control_rotation(unreal.Rotator(0,-8,g.get_actor_rotation().yaw))
  return f
def front(s):
  g=guard(s); p=g.get_actor_location(); v=g.get_actor_forward_vector(); q=p+v*420; s.pawn().teleport(V(q.x,q.y,p.z+4),unreal.Rotator(0,0,g.get_actor_rotation().yaw+180)); s.pc().set_control_rotation(unreal.Rotator(0,-8,g.get_actor_rotation().yaw+180))
def gl(s):
  b=brain(s); g=guard(s); p=s.pawn().get_actor_location(); q=g.get_actor_location(); s.P(round(unreal.GameplayStatics.get_time_seconds(s.w())-s.t0,2),'kade',[round(v) for v in p.to_tuple()],round(s.pawn().get_actor_rotation().yaw),'guard',[round(v) for v in q.to_tuple()],round(g.get_actor_rotation().yaw),'can',b.get_editor_property('CanTD'),'TD',round(b.get_editor_property('TDT'),1),'susp',round(b.get_editor_property('Susp'),2),'al',b.get_editor_property('Alert'),'caught',b.get_editor_property('Caught'),sto(s).get_editor_property('PTxt'))
TK=[(1,skip),(3,behind(120)),(3.02,lambda s:brain(s).set_editor_property('FTest',True)),(4.6,lambda s:brain(s).set_editor_property('FTest',False))]+[(3.2+a,(lambda n:lambda s:s.shot(n))('k%d'%(i+2))) for i,a in enumerate((.5,1.2,1.9,2.6,3.6,4.8,7))]+[(9.5,go(0,1)),(10.3,stopm)]
CT=[(1,skip),(3,front)]+[(3.4+i*.9,(lambda n:lambda s:s.shot(n))('k%d'%(i+1))) for i in range(9)]
import builtins
Run((CT if getattr(builtins,'qct',0) else TK)+[(2+i*.4,gl) for i in range(30)],'t10',13)
