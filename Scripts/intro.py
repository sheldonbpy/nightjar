exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/pose.py').read(),globals())
exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/tl.py').read(),globals())
def intro():
  src=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Animations/Idle/M_Neutral_Stand_Idle_Loop'); sk=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin').get_editor_property('skeleton'); L=AL.get_sequence_length(src); FR=int((IEND+4)*30)
  a,c=newseq('A_QuayIntro',sk,FR); bones=[str(b) for b in AL.get_animation_track_names(src)]; P('idle',L,len(bones)); n=int(L*30); c.open_bracket(unreal.Text('k'),False)
  per=[AL.get_bone_poses_for_time(src,bones,i/30.0,False) for i in range(n)]
  for j,b in enumerate(bones):
    T=[per[i%n][j] for i in range(FR+1)]; c.add_bone_curve(b,False); c.set_bone_track_keys(b,[t.translation for t in T],[t.rotation for t in T],[t.scale3d for t in T],False)
  c.close_bracket(False); cv={}
  for f,t0 in [(n,IS[n]+.02) for n in ('00','01','03','05')]:
    for q,(t,v) in curves(unreal.load_asset('/Game/Merrow/Anim/FaceAdd_'+f)).items():
      A,B_=cv.setdefault(q,([0.0],[0.0])); A+= [t0-.1]+[x+t0 for x in t]+[t0+t[-1]+.25]; B_+= [0.0]+list(v)+[0.0]
  def bl(t): return max([0]+[1-abs(t-b)/.1 for b in (1.4,3.4,5.0,8.7,10.2,13.0,15.6,18.9,21.0,26.1,28.4)])
  ts=[i/30.0 for i in range(FR+1)]
  for s in 'LR':
    cv['CTRL_expressions_eyeBlink'+s]=(ts,[min(1,max(0,bl(t))) for t in ts])
    cv['CTRL_expressions_browRaiseOuter'+s]=(ts,[lerpk([(0,0),(2.5,0),(3.0,.28 if s=='R' else .12),(6,.1),(7.8,.0),(8.4,.35),(9.6,.1),(14,0),(60,0)],t) for t in ts])
    cv['CTRL_expressions_browDown'+s]=(ts,[lerpk([(0,.1),(10,.1),(12.2,.32),(14.4,.3),(16,.1),(60,.1)],t) for t in ts])
  putcurves(a,cv); a.set_editor_property('loop',False) if False else None; E.save_loaded_asset(a); P('ok',AL.get_sequence_length(a))
try: intro()
except Exception: P(traceback.format_exc())
O.close(); print('QPOSE intro done')
