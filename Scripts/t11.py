exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/t5lib.py').read(),globals())
def off(s): brain(s).set_editor_property('Off',True)
def hd(s):
  k=[a for a in unreal.GameplayStatics.get_all_actors_of_class(s.w(),unreal.Actor) if 'MHC_Kade' in a.get_name()]; k=min(k,key=lambda a:(a.get_actor_location()-s.pawn().get_actor_location()).length()); b=[c for c in k.get_components_by_class(unreal.SkeletalMeshComponent) if c.get_name()=='Body'][0]; s.P(round(unreal.GameplayStatics.get_time_seconds(s.w())-s.t0,2),'AT',round(sto(s).get_editor_property('AT'),2),'DS',sto(s).get_editor_property('DS'),'x',round(s.pawn().get_actor_location().x),{q:[round(v) for v in b.get_socket_location(q).to_tuple()] for q in ('hand_r','middle_01_r','middle_02_r','middle_03_r')})
def sh(n): return lambda s:s.shot(n)
Run([(1,skip),(1.2,off),(1.5,tp(3700,470,0,114)),(4.2,sh('u1')),(5,sh('u2')),(5.4,tp(4080,480,0,114)),(13.5,sh('u3')),(14,E_),(14.2,e_),(14.75,sh('u4')),(15.02,sh('u5')),(15.5,sh('u6')),(24,E_),(24.2,e_),(24.55,sh('u7')),(24.9,sh('u8')),(25.6,sh('u9'))]+[(14+i*.13,hd) for i in range(20)]+[(24.1+i*.15,hd) for i in range(12)],'t11',28)
