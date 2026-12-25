exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/pose.py').read(),globals())
def fall():
  src=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Animations/Interactions/Takedowns/M_relaxed_takedown_stand_B_V_'); sk=unreal.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin').get_editor_property('skeleton'); L=AL.get_sequence_length(src); n=int(L*30); FR=n+30*12
  a,c=newseq('A_GuardFall',sk,FR); bones=[str(b) for b in AL.get_animation_track_names(src)]; per=[AL.get_bone_poses_for_time(src,bones,i/30.0,False) for i in range(n+1)]; c.open_bracket(unreal.Text('k'),False)
  for j,b in enumerate(bones):
    T=[per[min(i,n)][j] for i in range(FR+1)]; c.add_bone_curve(b,False); c.set_bone_track_keys(b,[t.translation for t in T],[t.rotation for t in T],[t.scale3d for t in T],False)
  c.close_bracket(False); a.set_editor_property('enable_root_motion',True); E.save_loaded_asset(a); ip=bones.index('pelvis'); ir=bones.index('root'); P('fall',L,n,[(round(i/30.,1),[round(v) for v in per[i][ir].translation.to_tuple()],[round(v) for v in per[i][ip].translation.to_tuple()]) for i in range(0,n+1,6)])
try: fall()
except Exception: P(traceback.format_exc())
O.close(); print('QPOSE fall done')
