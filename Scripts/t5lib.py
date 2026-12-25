exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/tg.py').read().split('steps=[')[0],globals())
def obj(s,n): return [a for a in unreal.GameplayStatics.get_all_actors_of_class(s.w(),unreal.Actor) if a.get_name().startswith(n)][0]
def sto(s): return obj(s,'BP_Story_C')
def sset(s,**k): [sto(s).set_editor_property(a,b) for a,b in k.items()]
def skip(s): sset(s,Time=33.0,Next=8,Until=7,EndAt=0.0,FBuzz=True,FIntro=True,FTap=True,FClick=True,HairOn=True)
def E_(s): sset(s,ETest=True)
def e_(s): sset(s,ETest=False)
def mv(x,y):
  def f(s): s.key('/Game/Input/IA_Move',(x,y,0))
  return f
def go(x,y): return lambda s: setattr(s,'hold',[mv(x,y)])
def stopm(s): s.hold=[]
def sp(s): s.hold.append(lambda s:s.key('/Game/Input/IA_Sprint'))
def cl(s):
  c=obj(s,'BP_Cam_C'); l=c.get_actor_location(); p=s.pawn().get_actor_location(); b=sto(s); s.P(round(unreal.GameplayStatics.get_time_seconds(s.w())-s.t0,2),'pawn',[round(v) for v in p.to_tuple()],'spd',round(s.pawn().get_velocity().length()),'cam',[round(v) for v in l.to_tuple()],'fov',round(c.get_editor_property('Fov')),'dist',round(c.get_editor_property('Hit')),'DS',b.get_editor_property('DS'),'FT',round(b.get_editor_property('FT'),1),'P',b.get_editor_property('Prompt'),b.get_editor_property('PTxt'),'|',b.get_editor_property('CurText')[:30],'view',s.pc().get_view_target().get_name() if s.pc().get_view_target() else '')
def turn(y,p=-6): return lambda s:s.pc().set_control_rotation(unreal.Rotator(0,p,y))
