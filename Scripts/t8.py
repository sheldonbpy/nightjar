exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/t5lib.py').read(),globals())
def hp(s):
  b=sto(s); s.P(round(b.get_editor_property('FT'),1),*[n+str([[round(v) for v in b.get_editor_property(n).get_socket_location(q).to_tuple()] for q in ('head','neck_01','hand_r')]) for n in ('BOwen','BKadeA','BRook')])
def go2(s): sset(s,DS=3)
exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/tl.py').read(),globals())
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('/Game/Merrow/Maps/L_OldQuay')
Run([(1,skip),(1.2,lambda s:brain(s).set_editor_property('Off',True)),(1.5,tp(4970,430,-45,114)),(2,go2),(4.6,E_),(4.9,e_)]+[(4.62+a,(lambda n:lambda s:s.shot(n))('o%d'%(i+1))) for i,a in enumerate((C['f4']+1.2,C['o1']+2.2,C['f5']+1.0,C['o2']+1.5,C['f6']+.7,C['f6']+2.4,C['r1']-1,C['r1']+1.3,C['e1']+.5))]+[(5.6+i*2,hp) for i in range(12)],'t8',33)
