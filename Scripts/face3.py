import unreal,traceback,builtins,time
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'; E=unreal.EditorAssetLibrary; MD=unreal.AudioDrivenAnimationMood
O=open(B+'face3.txt','w'); P=lambda *a:(O.write(' '.join(map(str,a))+'\n'),O.flush())
S=unreal.get_editor_subsystem(unreal.MetaHumanAnimatorScriptingSubsystem) or unreal.get_engine_subsystem(unreal.MetaHumanAnimatorScriptingSubsystem)
Q=[('ck',MD.CONFIDENCE,.6),('00',MD.BOREDOM,.4),('01',MD.CONFUSION,.4),('03',MD.CONFIDENCE,.4),('05',MD.NEUTRAL,.6),('07',MD.CONFUSION,.5),('09',MD.PLAYFULNESS,.4),('11',MD.FEAR,.4),('12',MD.NEUTRAL,.5),('13',MD.FEAR,.4),('f1',MD.NEUTRAL,.6),('f2',MD.FEAR,.4),('f3',MD.CONFUSION,.5),('f4',MD.FEAR,.6),('f5',MD.CONFUSION,.6),('f6',MD.FEAR,.5),('o1',MD.FEAR,.5),('o2',MD.NEUTRAL,.5),('r1',MD.PLAYFULNESS,.35)]
D='/Game/Merrow/Anim/Face'; cur=[None,None]; t0=time.time()
def tick(dt):
  try:
    if cur[0] is None:
      if not Q or time.time()-t0>600: P('ALL DONE'); O.close(); unreal.unregister_slate_post_tick_callback(h); return
      n,m,i=Q.pop(0); cur[1]=n
      for p in ('PERF_','AS_'):
        if E.does_asset_exist(D+'/'+p+n): E.delete_asset(D+'/'+p+n)
      a=unreal.MetaHumanPerformanceAudioParams(); a.set_editor_property('mood',m); a.set_editor_property('mood_intensity',i)
      l=unreal.MetaHumanAnimatorOutputLocation(); l.set_editor_property('package_path',D); l.set_editor_property('asset_name','PERF_'+n)
      cur[0]=S.generate_animation_from_audio(unreal.load_asset('/Game/Merrow/Audio/VO_'+n),a,l); return
    r=cur[0]
    if r.get_editor_property('is_complete'):
      n=cur[1]; P(n,'err',r.get_editor_property('error')[:400]); cur[0]=None
      if not r.get_editor_property('error'):
        o=unreal.MetaHumanPerformanceAnimationExportOptions(); o.set_editor_property('asset_path',D); o.set_editor_property('asset_name','AS_'+n)
        x=S.export_performance_animation_sequence(unreal.load_asset(D+'/PERF_'+n),o); P('  ',x.get_editor_property('animation_sequence_path'),x.get_editor_property('exported_frame_count'),x.get_editor_property('error_message'))
  except Exception: P(traceback.format_exc()); cur[0]=None
h=unreal.register_slate_post_tick_callback(tick)
