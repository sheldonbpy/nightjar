import unreal,sys,traceback,json
B='C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/'
ns={}; exec(open(B+'kit.py').read(),ns); Kit=ns['Kit']; T=ns['T']; L=ns['L']; E=ns['E']; RV='ReturnValue'
D='/Game/Merrow/Blueprints/'; AU='/Game/Merrow/Audio/'
LN=[('00', 'KADE', 'line 00', 2.68), ('0w', 'W', 'line 0w', 2.04), ('01', 'KADE', 'line 01', 3.83), ('02', 'W', 'line 02', 1.95), ('03', 'KADE', 'line 03', 4.1), ('04', 'W', 'line 04', 4.3), ('05', 'KADE', 'line 05', 3.08), ('06', 'W', 'line 06', 2.71), ('07', 'KADE', 'line 07', 2.69), ('08', 'W', 'line 08', 3.53), ('09', 'KADE', 'line 09', 2.83), ('10', 'W', 'line 10', 2.33), ('11', 'KADE', 'line 11', 2.36), ('12', 'KADE', 'line 12', 2.15), ('13', 'KADE', 'line 13', 2.47), ('14', 'O', 'line 14', 1.0), ('f1', 'KADE', 'line f1', 2.37), ('f2', 'KADE', 'line f2', 2.34), ('f3', 'KADE', 'line f3', 2.54), ('f4', 'KADE', 'line f4', 2.76), ('o1', 'O', 'line o1', 5.32), ('f5', 'KADE', 'line f5', 2.37), ('o2', 'O', 'line o2', 4.35), ('f6', 'KADE', 'line f6', 2.02), ('r1', 'R', 'line r1', 2.97), ('e1', 'W', 'line e1', 1.11)]
exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/tl.py').read(),globals())
LN=[(a,w,t_,DU.get(a,d_)) for a,w,t_,d_ in LN]
CUE=[(C[n],19+i) for i,n in enumerate(('f4','o1','f5','o2','f6','r1','e1'))]; FEND=FE
KB='/Game/MetaHumans/MHC_Kade/BP_MHC_Kade'; AB='/Game/Merrow/Anim/ABP_Kade'
def fonts():
  for n,sz in (('F_UI',26),('F_Title',110)):
    p='/Game/Merrow/UI/'+n
    if not E.does_asset_exist(p): f=E.duplicate_asset('/Engine/EngineFonts/Roboto',p); f.set_editor_property('legacy_font_size',sz); E.save_loaded_asset(f)
def make():
  for n in ('BP_Story','BP_StoryHUD'):
    if E.does_asset_exist(D+n): E.delete_asset(D+n)
  b=T.create(D[:-1],'BP_Story',unreal.Actor)
  for n,ty in (('Texts','Array of String'),('Who','Array of String'),('Snds','Array of SoundBase Object Reference'),('Durs','Array of Float'),('Next','Integer'),('Until','Integer'),('EndAt','Float'),('Time','Float'),('CurText','String'),('CurWho','String'),('Inited','Boolean'),('Retry','Boolean'),('FBuzz','Boolean'),('FIntro','Boolean'),('FGuard','Boolean'),('FDry','Boolean'),('FNear','Boolean'),('Prompt','Boolean'),('Done','Boolean'),('DoneT','Float'),('FOwen','Boolean'),('FTitle','Boolean'),('HintT','Float'),('Black','Float'),('Tens','Float'),('Leaving','Boolean'),('Duck','Float'),('Cine','Boolean'),('CineSet','Boolean'),('Shot','Integer'),('ShotT','Float'),('Rigged','Boolean'),('HairOn','Boolean'),('EHit','Boolean'),('EPrev','Boolean'),('SHit','Boolean'),('SPrev','Boolean'),('HdS','Vector Structure'),('Crouch','Float'),('Tap','Vector Structure'),('TapW','Float'),('TapOn','Boolean'),('FTap','Boolean'),('FClick','Boolean'),('Faces','Array of AnimSequenceBase Object Reference'),('Body','SkeletalMeshComponent Object Reference'),('Face','SkeletalMeshComponent Object Reference'),('DS','Integer'),('KT','Float'),('Swing','Float'),('PTxt','String'),('In','Boolean'),('FHall','Boolean'),('FRoom','Boolean'),('FBoard','Boolean'),('Fin','Boolean'),('FT','Float'),('CueN','Integer'),('FSnd','Boolean'),('FView','Boolean'),('Bars','Boolean'),('Leaf','Actor Object Reference'),('Leaf2','Actor Object Reference'),('OwenA','Actor Object Reference'),('KadeA','Actor Object Reference'),('RookA','Actor Object Reference'),('BOwen','SkeletalMeshComponent Object Reference'),('BKadeA','SkeletalMeshComponent Object Reference'),('BRook','SkeletalMeshComponent Object Reference'),('PRev','Boolean'),('FHit','Boolean'),('FPrev','Boolean'),('ETest','Boolean'),('Subs','Array of Texture2D Object Reference'),('CurTex','Texture2D Object Reference'),('PLoc','Vector Structure'),('PDot','Boolean'),('PTake','Boolean'),('PA','Float'),('DA','Float'),('ObjT','Float'),('ObjN','Float'),('CrT','Float'),('TkT','Float'),('Act','Integer'),('AT','Float'),('AP','Vector Structure'),('AHit','Boolean'),('Walkd','Boolean')): T.add_variable(b,n,ty)
  for n in ('Time','Next','Until','EndAt','FBuzz','FIntro','FTap','FClick','HairOn','ETest','DS','ObjT','Leaf','Leaf2','OwenA','KadeA','RookA'): L.set_blueprint_variable_instance_editable(b,n,True)
  k=Kit(b)
  am=k.comp(unreal.AudioComponent,'Amb'); am.set_editor_property('sound',unreal.load_asset(AU+'S_QuayAmb')); am.set_editor_property('volume_multiplier',0.9); am.set_editor_property('allow_spatialization',False)
  rm=k.comp(unreal.AudioComponent,'Room'); rm.set_editor_property('sound',unreal.load_asset(AU+'S_Room')); rm.set_editor_property('volume_multiplier',0.001); rm.set_editor_property('allow_spatialization',False)
  te=k.comp(unreal.AudioComponent,'Tension'); te.set_editor_property('sound',unreal.load_asset(AU+'S_Tension')); te.set_editor_property('volume_multiplier',0.01); te.set_editor_property('allow_spatialization',False)
  c=k.comp(unreal.SceneComponent,'CaseRoot'); c.set_editor_property('absolute_location',True); c.set_editor_property('absolute_rotation',True)
  cube=unreal.load_asset('/Engine/BasicShapes/Cube'); cyl=unreal.load_asset('/Engine/BasicShapes/Cylinder'); iron=unreal.load_asset('/Game/Merrow/Materials/MI_CaseBody'); trim=unreal.load_asset('/Game/Merrow/Materials/MI_CaseTrim')
  for i,(m,mt,loc,sc,rot) in enumerate(((cube,iron,(0,0,-19),(.42,.105,.29),(0,0,0)),(cube,trim,(0,0,-19),(.428,.012,.298),(0,0,0)),(cube,trim,(-20,0,-19),(.03,.112,.30),(0,0,0)),(cube,trim,(20,0,-19),(.03,.112,.30),(0,0,0)),(cube,trim,(-8,0,-4.6),(.035,.05,.03),(0,0,0)),(cube,trim,(8,0,-4.6),(.035,.05,.03),(0,0,0)),(cyl,iron,(0,0,-0.6),(.028,.028,.17),(90,0,0)),(cyl,iron,(-8,0,-2.4),(.02,.02,.045),(0,0,0)),(cyl,iron,(8,0,-2.4),(.02,.02,.045),(0,0,0)))):
    o=k.comp(unreal.StaticMeshComponent,'Case%d'%i,'CaseRoot'); o.set_static_mesh(m); o.set_material(0,mt); o.set_editor_property('relative_location',unreal.Vector(*loc)); o.set_editor_property('relative_scale3d',unreal.Vector(*sc)); o.set_editor_property('relative_rotation',unreal.Rotator(rot[1],rot[0],rot[2])); o.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
  er=k.comp(unreal.SceneComponent,'EarRoot'); bud,ring,led=[unreal.load_asset('/Game/Merrow/Materials/'+n) for n in ('MI_Bud','MI_CaseTrim','MI_BudLed')]; sph=unreal.load_asset('/Engine/BasicShapes/Sphere')
  for i,(m,mt,loc,sc,rot) in enumerate(((sph,bud,(0,0,0),(.0145,.0145,.0145),(0,0,0)),(cyl,bud,(0,.55,0),(.0125,.0125,.007),(0,0,90)),(cyl,ring,(0,.75,0),(.0128,.0128,.0012),(0,0,90)),(cyl,bud,(0,.62,-1.3),(.0058,.0058,.020),(0,0,0)),(sph,bud,(0,.62,-2.3),(.0058,.0058,.0058),(0,0,0)),(sph,led,(0,1.0,-.1),(.0036,.0036,.0036),(0,0,0)))):
    o=k.comp(unreal.StaticMeshComponent,'Bud%d'%i,'EarRoot'); o.set_static_mesh(m); o.set_material(0,mt); o.set_editor_property('relative_location',unreal.Vector(*loc)); o.set_editor_property('relative_scale3d',unreal.Vector(*sc)); o.set_editor_property('relative_rotation',unreal.Rotator(rot[2],rot[0],rot[1])); o.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
  bl=k.comp(unreal.PointLightComponent,'BudLight','EarRoot'); bl.set_editor_property('relative_location',unreal.Vector(0,2.2,0)); bl.set_editor_property('intensity_units',unreal.LightUnits.LUMENS); bl.set_editor_property('intensity',0.35); bl.set_editor_property('attenuation_radius',22.0); bl.set_editor_property('light_color',unreal.Color(r=255,g=140,b=50,a=255)); bl.set_editor_property('cast_shadows',False)
  cc=k.comp(unreal.CineCameraComponent,'Cam'); cc.set_editor_property('absolute_location',True); cc.set_editor_property('absolute_rotation',True); cc.set_editor_property('current_aperture',3.2)
  ky=k.comp(unreal.PointLightComponent,'Key','Cam'); ky.set_editor_property('relative_location',unreal.Vector(-6,-55,34)); ky.set_editor_property('intensity_units',unreal.LightUnits.LUMENS); ky.set_editor_property('intensity',0.0); ky.set_editor_property('attenuation_radius',330.0); ky.set_editor_property('source_radius',16.0); ky.set_editor_property('light_color',unreal.Color(r=205,g=226,b=255,a=255)); ky.set_editor_property('volumetric_scattering_intensity',0.0); ky.set_editor_property('cast_shadows',False)
  L.compile_blueprint(b); d=unreal.get_default_object(L.generated_class(b)); tk=d.get_editor_property('primary_actor_tick'); tk.set_editor_property('tick_group',unreal.TickingGroup.TG_POST_UPDATE_WORK); d.set_editor_property('primary_actor_tick',tk); d.set_editor_property('Shot',-1)
  fa=lambda n: unreal.load_asset('/Game/Merrow/Anim/FaceAdd_'+n) if E.does_asset_exist('/Game/Merrow/Anim/FaceAdd_'+n) else None
  d.set_editor_property('Faces',[fa(l[0]) if l[1]=='KADE' and l[0] not in ('f4','f5','f6') else None for l in LN])
  d.set_editor_property('Subs',[unreal.load_asset('/Game/Merrow/UI/T/U_x'+l[0]) for l in LN]); d.set_editor_property('ObjT',999.0); d.set_editor_property('CrT',-99.0); d.set_editor_property('TkT',-99.0)
  d.set_editor_property('Texts',[l[2] for l in LN]); d.set_editor_property('Who',[l[1] for l in LN]); d.set_editor_property('Durs',[l[3] for l in LN]); d.set_editor_property('Snds',[unreal.load_asset(AU+'VO_'+l[0]) for l in LN]); d.set_editor_property('Until',-1); d.set_editor_property('Black',1.0)
  return b,k
def hud(b):
  h=T.create(D[:-1],'BP_StoryHUD',unreal.HUD); k=Kit(h); ev=T.add_event(h,'ReceiveDrawHUD',unreal.IntPoint(0,0)); k.cur=[(ev,'then')]
  sx=k.F('Conv_IntToDouble',InInt=(ev,'SizeX')); sy=k.F('Conv_IntToDouble',InInt=(ev,'SizeY')); gn=k.N('GameplayStatics.GetActorOfClass',{'ActorClass':D+'BP_Story.BP_Story_C'}); k.flow(gn); st=k.CAST(D+'BP_Story',(gn,RV)); S=lambda n:(k.N(D+'BP_Story.'+n,self=st),n)
  sc=k.F('Divide_DoubleDouble',{'B':'1080.0'},A=sy); X=lambda f:k.MUL(sx,str(f)); Y_=lambda f:k.MUL(sy,str(f)); px=lambda v:k.MUL(sc,str(v))
  wh=lambda a: k.F('MakeColor',{'R':'1.0','G':'1.0','B':'1.0'},A=a) if not isinstance(a,str) else k.F('MakeColor',{'R':'1.0','G':'1.0','B':'1.0','A':a}); bk=lambda a: k.F('MakeColor',{'R':'0.0','G':'0.0','B':'0.0'},A=a) if not isinstance(a,str) else k.F('MakeColor',{'R':'0.0','G':'0.0','B':'0.0','A':a})
  def tex(n,x,y,w,h_,a,ref=None):
    v={'TextureU':'0.0','TextureV':'0.0','TextureUWidth':'1.0','TextureVHeight':'1.0','BlendMode':'BLEND_Translucent','Scale':'1.0'}; l=dict(ScreenX=x,ScreenY=y,ScreenW=w,ScreenH=h_,TintColor=wh(a))
    if ref is None: v['Texture']='/Game/Merrow/UI/T/U_%s.U_%s'%(n,n)
    else: l['Texture']=ref
    k.DO('HUD.DrawTexture',v,**l)
  rect=lambda c,x,y,w,h_: k.DO('HUD.DrawRect',RectColor=c,ScreenX=x,ScreenY=y,ScreenW=w,ScreenH=h_)
  t=S('Time'); io=lambda t0,d,f=.5: k.MUL(k.MAP(k.SUB(t,t0),0.0,f,0.0,1.0),k.MAP(k.SUB(t,t0),d-f,d,1.0,0.0))
  live=k.AND(k.NOT(S('Bars')),k.NOT(S('Done')))
  # a mark on the thing itself: a dot from afar, the key when he can reach it
  def mark():
    p=k.F('HUD.Project',Location=S('PLoc')); br=k.N('KismetMathLibrary.BreakVector',InVec=p)
    def dr():
      w=k.MUL(sc,'46.0'); tex('dot',k.SUB((br,'X'),k.MUL(w,'0.5')),k.SUB((br,'Y'),k.MUL(w,'0.5')),w,w,k.MUL(S('DA'),'0.85'))
      w=k.MUL(px(82.0),k.MAP(S('PA'),0.0,1.0,.55,1.0)); x=k.SUB((br,'X'),k.MUL(w,'0.5')); y=k.SUB((br,'Y'),k.MUL(w,'0.5'))
      k.IF(k.GT(S('PA'),'0.02'),lambda:k.IF(S('PTake'),lambda:tex('keyF',x,y,w,w,S('PA')),lambda:tex('keyE',x,y,w,w,S('PA'))))
    k.IF(k.GT((br,'Z'),'0.0'),dr)
  k.IF(live,mark)
  def info():
    a=k.MUL(io(S('ObjT'),9.0,.7),k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=k.LT(S('ObjN'),'1.0'))); k.IF(k.GT(a,'0.01'),lambda:tex('obj1',X(.045),Y_(.06),px(1000.0),px(110.0),a)); a2=io(S('ObjN'),8.0,.7); k.IF(k.AND(k.GT(S('ObjN'),'1.0'),k.GT(a2,'0.01')),lambda:tex('obj2',X(.045),Y_(.06),px(1000.0),px(110.0),a2))
    for v,n,h_,d_ in (('ObjT','h_move',142.0,8.0),('CrT','h_crouch',78.0,7.0),('TkT','h_take',78.0,5.0)): 
      q=io(S(v),d_,.5); q=q if v!='ObjT' else k.MUL(q,k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=k.OR(k.LT(S('CrT'),'0.0'),k.LT(t,S('CrT'))))); k.IF(k.GT(q,'0.01'),lambda:tex(n,k.SUB(X(.965),px(660.0)),k.SUB(Y_(.80),px(h_)),px(660.0),px(h_),q))
  k.IF(live,info)
  k.DO('HUD.DrawRect',{'ScreenX':'0.0','ScreenY':'0.0'},RectColor=bk(S('Black')),ScreenW=sx,ScreenH=sy)
  def bars(): rect(bk('1.0'),X(0),Y_(0),sx,Y_(.105)); rect(bk('1.0'),X(0),Y_(.895),sx,Y_(.106)); tex('skip',k.SUB(X(.965),px(240.0)),Y_(.026),px(240.0),px(48.0),'0.55')
  k.IF(S('Bars'),bars)
  k.IF(k.AND(k.NOT(S('Retry')),k.LT(t,'6.0')),lambda:tex('loc',X(.055),Y_(.62),px(1000.0),px(220.0),k.MUL(k.MAP(t,.9,1.7,0.0,1.0),k.MAP(t,4.3,5.0,1.0,0.0))))
  k.IF(k.AND(k.F('KismetStringLibrary.NotEqual_StrStr',{'B':''},A=S('CurText')),k.F('KismetSystemLibrary.IsValid',Object=S('CurTex'))),lambda:tex('',k.SUB(X(.5),px(800.0)),Y_(.805),px(1600.0),px(90.0),'1.0',S('CurTex')))
  dn=S('DoneT'); k.IF(k.GT(dn,'1.4'),lambda:(tex('tbc',k.SUB(X(.5),px(700.0)),Y_(.38),px(1400.0),px(240.0),k.MAP(dn,1.4,2.6,0.0,1.0)),tex('again',k.SUB(X(.5),px(250.0)),Y_(.84),px(500.0),px(80.0),k.MAP(dn,7.0,8.0,0.0,.8))))
  print('QT hud',list(T.compile_blueprint(h))); E.save_loaded_asset(h)
def flat(b,k,V,t,dt,pw,pc,say):
  MH='/Game/MetaHumans/'; HX=LEN+346; RX=HX+600; F=k.F; ad=lambda a,q: F('Add_VectorVector',A=a,B=q); vv=lambda q: k.VEC(*[str(float(x)) for x in q])
  def first():
    k.SET('PRev','true')
    for who,cl,an in (('OwenA',MH+'MHC_Owen/BP_MHC_Owen','A_OwenFlat'),('KadeA',MH+'MHC_Kade/BP_MHC_Kade','A_KadeFlat'),('RookA',MH+'MHC_Rook2/BP_MHC_Rook2','A_RookFlat')):
      nm={'OwenA':'BOwen','KadeA':'BKadeA','RookA':'BRook'}[who]; c=k.CAST(cl,V(who)); k.SET(nm,(k.N(cl+'.Body',self=c),'Body')); k.DO('SkeletalMeshComponent.PlayAnimation',{'NewAnimToPlay':'/Game/Merrow/Anim/%s.%s'%(an,an),'bLooping':'false'},self=V(nm)); k.DO('SkeletalMeshComponent.SetPlayRate',{'Rate':'0.0'},self=V(nm))
      if who!='OwenA': k.DO('Actor.SetActorHiddenInGame',{'bNewHidden':'true'},self=V(who))
  ok=F('KismetSystemLibrary.IsValid',Object=V('RookA')); k.IF(k.AND(ok,k.NOT(V('PRev'))),first)
  k.SET('FT',F('SelectFloat',{'B':'0.0'},A=k.ADD(V('FT'),dt),bPickA=V('Fin'))); ft=lambda:V('FT'); k.SET('Bars',k.OR(V('Cine'),k.AND(k.GT(ft(),'0.42'),k.NOT(V('Done')))))
  pos=F('SelectFloat',A=F('FMin',{'B':'28.6'},A=ft()),B=k.ADD(F('Fmod' if False else 'Percent_FloatFloat',{'B':'6.0'},A=t()),'30.0'),bPickA=V('Fin'))
  def ppl():
    for nm in ('BOwen','BKadeA','BRook'): k.DO('SkeletalMeshComponent.SetPosition',{'bFireNotifies':'false'},self=V(nm),InPos=pos)
  k.IF(V('PRev'),ppl)
  def view():
    k.SET('FView','true'); k.DO('Actor.SetActorHiddenInGame',{'bNewHidden':'true'},self=pw); ca=k.CAST('ChildActorComponent',F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.ChildActorComponent'},self=pw)); k.DO('Actor.SetActorHiddenInGame',{'bNewHidden':'true'},self=(k.N('ChildActorComponent.ChildActor',self=ca),'ChildActor')); [k.DO('SceneComponent.SetVisibility',{'bNewVisibility':'false','bPropagateToChildren':'true'},self=V(c_)) for c_ in ('CaseRoot','EarRoot')]; k.DO('Actor.SetActorHiddenInGame',{'bNewHidden':'false'},self=V('KadeA')); k.DO('PlayerController.SetViewTargetWithBlend',{'BlendTime':'0.0'},self=pc,NewViewTarget=F('ActorComponent.GetOwner',self=V('Cam')))
  k.IF(k.AND(k.GT(ft(),'0.45'),k.NOT(V('FView'))),view)
  k.IF(k.AND(k.GT(ft(),str(C['f6']-2.7)),k.LT(ft(),str(C['f6']-2.4))),lambda:k.DO('Actor.SetActorHiddenInGame',{'bNewHidden':'false'},self=V('RookA')))
  k.IF(k.AND(k.GT(ft(),str(C['r1']-2.7)),k.NOT(V('FSnd'))),lambda:(k.SET('FSnd','true'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_Board.S_Board','VolumeMultiplier':'1.2'}),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_Rook.S_Rook','VolumeMultiplier':'1.0'})))
  for i,(a,q) in enumerate(CUE): k.IF(k.AND(k.GT(ft(),str(a)),F('EqualEqual_IntInt',{'B':str(i)},A=V('CueN'))),lambda:(k.SET('CueN',str(i+1)),say(q,q),k.SET('EndAt','0.0')))
  def cam():
    for i,(a,z,c0,c1,l0,l1,f0,f1,sh,fc) in enumerate(FS(HX,RX)):
      def shot():
        u=k.MAP(ft(),a,z,0.0,1.0); sw=lambda f1_,f2_: k.MUL(k.ADD(F('Sin',A=k.MUL(ft(),str(f1_))),k.MUL(F('Sin',A=k.MUL(ft(),str(f2_))),'0.5')),str(sh))
        p=ad(F('VLerp',A=vv(c0),B=vv(c1),Alpha=u),k.VEC(sw(1.2,2.9),sw(1.5,2.6),sw(1.9,3.7))); lk=F('VLerp',A=vv(l0),B=vv(l1),Alpha=u); k.DO('SceneComponent.K2_SetWorldLocationAndRotation',self=V('Cam'),NewLocation=p,NewRotation=F('FindLookAtRotation',Start=p,Target=lk)); k.DO('CineCameraComponent.SetFieldOfView',self=V('Cam'),InFieldOfView=k.MAP(u,0.0,1.0,f0,f1))
        k.DO('set CineCameraComponent.FocusSettings',self=V('Cam'),FocusSettings=(k.N('make CameraFocusSettings',{'FocusMethod':'Manual'},ManualFocusDistance=F('VSize',A=F('Subtract_VectorVector',A=lk if fc is None else vv(fc),B=p))),'CameraFocusSettings'))
      k.IF(k.AND(k.GT(ft(),str(a)),k.LT(ft(),str(z))),shot)
  k.IF(k.AND(k.GT(ft(),'0.4'),k.LT(ft(),str(FB[8]))),cam)
  k.IF(k.AND(k.OR(k.GT(ft(),str(FEND)),k.AND(k.GT(ft(),'1.2'),V('SHit'))),k.NOT(V('Done'))),lambda:(k.SET('Done','true'),k.SET('CurText',(k.N('KismetStringLibrary.Concat_StrStr'),RV)),k.SET('Next','1'),k.SET('Until','0'),k.SET('EndAt','0.0')))
LEN=4200.0; DOFF=(-44.0,6.0,-42.0,4.0); KNK=.95
def ds_ok(k,V): return k.F('EqualEqual_IntInt',{'B':'0'},A=V('Act'))
def FS(HX,RX):
  O=(RX-69,331,83); O2=(RX-69,331,86); K=(RX-96,376,124); KF=(RX-96,376,133); D=(RX-250,388,143); R=(HX+38,453,198); W=(RX-250,431,132)
  return [(FB[0],FB[1],(RX-192,196,112),(RX-178,206,106),(RX-88,354,90),(RX-86,354,90),48,45,.5,None),
   (FB[1],FB[2],(RX-168,336,94),(RX-158,335,92),O,O,30,27,.35,None),
   (FB[2],FB[3],(RX-50,350,112),(RX-53,351,114),K,K,46,43,.35,KF),
   (FB[3],FB[4],(RX-158,331,92),(RX-146,331,90),O2,O2,29,25,.3,None),
   (FB[4],FB[5],(RX-52,356,122),(RX-55,358,123),D,D,50,46,.35,KF),
   (FB[5],FB[6],(RX-58,200,140),(RX-62,206,140),W,W,68,64,.35,(HX+200,440,150)),
   (FB[6],FB[7],(HX+168,416,176),(HX+146,422,181),R,R,26,23,.35,None),
   (FB[7],FB[8],(RX-46,360,122),(RX-53,363,124),KF,KF,44,37,.6,KF)]
def story(b,k):
  tick=T.add_event(b,'ReceiveTick',unreal.IntPoint(0,0)); k.cur=[(tick,'then')]; dt=(tick,'DeltaSeconds')
  pw=k.F('GameplayStatics.GetPlayerPawn'); pc=k.F('GameplayStatics.GetPlayerController'); bn=k.N('GameplayStatics.GetActorOfClass',{'ActorClass':D+'BP_GuardBrain.BP_GuardBrain_C'}); k.flow(bn)
  k.IF(k.AND(k.F('KismetSystemLibrary.IsValid',Object=pw),k.F('KismetSystemLibrary.IsValid',Object=(bn,RV))),lambda:body(b,k,dt,pw,pc,bn)); 
  print('QT story',list(T.compile_blueprint(b))); E.save_loaded_asset(b)
def body(b,k,dt,pw,pc,bn):
  br=k.CAST(D+'BP_GuardBrain',(bn,RV)); G=lambda n:(k.N(D+'BP_GuardBrain.'+n,self=br),n); V=k.V
  cb=k.N('GameplayStatics.GetActorOfClass',{'ActorClass':D+'BP_Cam.BP_Cam_C'}); k.flow(cb); cmr=k.CAST(D+'BP_Cam',(cb,RV)); CAMON=lambda:k.DO('set '+D+'BP_Cam.On',{'On':'true'},self=cmr); CS=lambda n,v:k.DO('set '+D+'BP_Cam.'+n,self=cmr,**{n:v})
  t=lambda:V('Time'); k.SET('Time',k.ADD(t(),dt))
  for q,kk in (('E','E'),('S','SpaceBar'),('F','F')):
    dn_=lambda kk=kk:k.F('PlayerController.IsInputKeyDown',{'Key':kk},self=pc) if kk!='E' else k.OR(k.F('PlayerController.IsInputKeyDown',{'Key':kk},self=pc),V('ETest'))
    k.SET(q+'Hit',k.AND(dn_(),k.NOT(V(q+'Prev')))); k.SET(q+'Prev',dn_())
  k.IF(k.F('PlayerController.IsInputKeyDown',{'Key':'Escape'},self=pc),lambda:k.DO('KismetSystemLibrary.QuitGame',{'QuitPreference':'Quit'},SpecificPlayer=pc))
  def init():
    k.SET('Inited','true'); k.DO('KismetSystemLibrary.ExecuteConsoleCommand',{'Command':'DisableAllScreenMessages'}); gm=k.F('GameplayStatics.GetGameMode'); op=(k.N('GameModeBase.OptionsString',self=gm),'OptionsString'); k.SET('Retry',k.F('GameplayStatics.HasOption',{'InKey':'retry'},Options=op)); k.DO('PlayerController.ClientSetHUD',{'NewHUDClass':D+'BP_StoryHUD.BP_StoryHUD_C'},self=pc)
    def rt():
      for f in ('FBuzz','FIntro','FGuard','FTap','FClick'): k.SET(f,'true')
      k.SET('Time','40.0'); k.SET('EndAt','41.0'); k.SET('ObjT','41.0'); CAMON(); k.IF(k.F('GameplayStatics.HasOption',{'InKey':'cp'},Options=op),lambda:k.DO('Actor.K2_TeleportTo',{'DestLocation':'2230,330,100','DestRotation':'0,0,0'},self=pw))
    def st(): k.SET('Cine','true'); k.DO('AnimInstance.PlaySlotAnimationAsDynamicMontage',{'Asset':'/Game/Merrow/Anim/A_QuayIntro.A_QuayIntro','SlotNodeName':'DefaultSlot','BlendInTime':'0.0','BlendOutTime':'0.4'},self=k.F('SkeletalMeshComponent.GetAnimInstance',self=k.CAST('SkeletalMeshComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=pw)))); (k.DO('PlayerController.SetIgnoreMoveInput',{'bNewMoveInput':'true'},self=pc),k.DO('Actor.DisableInput',self=pw,PlayerController=pc)); k.DO('PlayerController.SetIgnoreLookInput',{'bNewLookInput':'true'},self=pc)
    k.IF(V('Retry'),rt,st)
  k.IF(k.NOT(V('Inited')),init)
  k.SET('Black',k.F('FMax',A=k.F('SelectFloat',A=k.MAP(t(),40.1,41.2,1.0,0.0),B=k.MAP(t(),.4,2.0,1.0,0.0),bPickA=V('Retry')),B=k.F('FMax',A=k.MAP(V('DoneT'),0.0,.06,0.0,1.0),B=k.F('FMin',A=k.MAP(V('FT'),.02,.4,0.0,1.0),B=k.MAP(V('FT'),.6,1.1,1.0,0.0)))))
  k.IF(k.AND(k.GT(t(),'2.4'),k.NOT(V('FBuzz'))),lambda:(k.SET('FBuzz','true'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_EarBuzz.S_EarBuzz','VolumeMultiplier':'0.9'})))
  def say(a,z): k.SET('Next',str(a)); k.SET('Until',str(z))
  k.IF(k.AND(k.GT(t(),'5.2'),k.NOT(V('FIntro'))),lambda:(k.SET('FIntro','true'),say(0,7)))
  k.SET('FTap','true')
  k.IF(k.AND(k.GT(t(),'4.75'),k.NOT(V('FClick'))),lambda:(k.SET('FClick','true'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_EarTap.S_EarTap','VolumeMultiplier':'0.9'})))
  k.SET('TapOn','false')
  idle=lambda:k.AND(k.F('Greater_IntInt',A=V('Next'),B=V('Until')),k.GT(t(),V('EndAt')),V('FIntro'),k.NOT(V('Done')),k.LT(G('Susp'),'0.35'))
  pl=k.F('Actor.K2_GetActorLocation',self=pw); px=(k.N('KismetMathLibrary.BreakVector',InVec=pl),'X')
  k.IF(k.AND(k.AND(idle(),k.NOT(V('Cine'))),k.AND(k.NOT(V('FGuard')),k.OR(k.GT(px,'760.0'),k.GT(t(),k.ADD(V('ObjT'),'11.0'))))),lambda:(k.SET('FGuard','true'),k.SET('CrT',k.ADD(t(),'2.6')),say(8,9)))
  k.IF(k.AND(idle(),k.GT(px,'2130.0'),k.LT(px,'2460.0'),k.NOT(V('FDry'))),lambda:(k.SET('FDry','true'),say(10,10)))
  k.IF(k.AND(idle(),k.GT(px,'3000.0'),k.NOT(V('FNear'))),lambda:(k.SET('FNear','true'),say(11,12)))
  near=lambda x,y,r: k.LT(k.F('VSizeXY',A=k.F('Subtract_VectorVector',A=k.VEC(str(float(x)),str(float(y)),(k.N('KismetMathLibrary.BreakVector',InVec=pl),'Z')),B=pl)),str(float(r)))
  key=lambda:V('EHit'); ds=lambda i:k.F('EqualEqual_IntInt',{'B':str(i)},A=V('DS')); LX_=LEN; HX=LEN+16+330; RX=HX+600
  def pr(c,s_): k.IF(c,lambda:(k.SET('Prompt','true'),k.SET('PTxt',s_)))
  free=k.AND(k.AND(k.NOT(V('Fin')),k.NOT(G('Caught'))),k.AND(k.NOT(G('TD')) if False else k.OR(k.NOT(G('TD')),k.GT(G('TDT'),'4.4')),ds_ok(k,V))); k.SET('Prompt','false'); k.SET('PDot','false'); k.SET('PTake','false')
  def pr(c,r,x,y,z,cr): 
    def on(): k.SET('PDot','true'); k.SET('PLoc',k.VEC(str(float(x)),str(float(y)),str(float(z)))); k.IF(near(*cr),lambda:k.SET('Prompt','true'))
    k.IF(k.AND(c,free,near(cr[0],cr[1],r)),on)
  pr(k.AND(ds(0),k.NOT(G('Alert'))),2600,LX_+4,500,142,(LX_-40,460,115)); pr(ds(2),900,LX_+4,500,142,(LX_-40,460,115)); pr(ds(3),420,RX-74,331,62,(RX-100,350,140))
  gl=k.N('GameplayStatics.GetActorOfClass',{'ActorClass':D+'BP_Guard.BP_Guard_C'}); k.flow(gl)
  def tkp(): k.SET('PDot','true'); k.SET('PTake','true'); k.SET('Prompt','true'); k.SET('PLoc',k.F('Add_VectorVector',A=k.F('Actor.K2_GetActorLocation',self=(gl,RV)),B=k.VEC('0.0','0.0','34.0'))); k.IF(k.LT(V('TkT'),'0.0'),lambda:k.SET('TkT',t()))
  k.IF(k.AND(G('CanTD'),free,k.F('KismetSystemLibrary.IsValid',Object=(gl,RV))),tkp)
  k.SET('PA',k.F('FInterpTo',{'InterpSpeed':'11.0'},Current=V('PA'),Target=k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=V('Prompt')),DeltaTime=dt)); k.SET('DA',k.F('FInterpTo',{'InterpSpeed':'7.0'},Current=V('DA'),Target=k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=k.AND(k.AND(V('PDot'),k.NOT(V('Prompt'))),k.GT(t(),V('ObjT')))),DeltaTime=dt))
  hit=k.AND(V('Prompt'),key(),k.NOT(V('PTake')))
  msh=lambda: k.F('SkeletalMeshComponent.GetAnimInstance',self=k.CAST('SkeletalMeshComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=pw)))
  def begin(i,an): k.SET('Act',str(i)); k.SET('AT','0.0'); k.SET('AHit','false'); k.SET('AP',pl); (k.DO('PlayerController.SetIgnoreMoveInput',{'bNewMoveInput':'true'},self=pc),k.DO('Actor.DisableInput',self=pw,PlayerController=pc)); k.DO('AnimInstance.PlaySlotAnimationAsDynamicMontage',{'Asset':'/Game/Merrow/Anim/%s.%s'%(an,an),'SlotNodeName':'DefaultSlot','BlendInTime':'0.3','BlendOutTime':'0.35'},self=msh())
  def knock(): k.SET('DS','1'); k.DO('set '+D+'BP_GuardBrain.Off',{'Off':'true'},self=br); begin(1,'A_Knock'); say(13,13); k.SET('EndAt',k.ADD(t(),'1.95'))
  def goin(): k.SET('DS','4'); begin(2,'A_Push')
  def helpc(): k.SET('Fin','true'); (k.DO('PlayerController.SetIgnoreMoveInput',{'bNewMoveInput':'true'},self=pc),k.DO('Actor.DisableInput',self=pw,PlayerController=pc)); k.DO('PlayerController.SetIgnoreLookInput',{'bNewLookInput':'true'},self=pc); k.SET('CurText',(k.N('KismetStringLibrary.Concat_StrStr'),RV)); k.SET('Next','1'); k.SET('Until','0')
  k.IF(k.AND(hit,ds(0)),knock,lambda:k.IF(k.AND(hit,ds(2)),goin,lambda:k.IF(k.AND(hit,ds(3)),helpc)))
  # he steps square to the door, his hand does the rest
  def acting():
    k.SET('AT',k.ADD(V('AT'),dt)); isk=k.F('EqualEqual_IntInt',{'B':'1'},A=V('Act'))
    tgt=k.F('SelectVector',A=k.VEC(str(LX_+DOFF[0]),str(460.0+DOFF[1]),(k.N('KismetMathLibrary.BreakVector',InVec=pl),'Z')),B=k.VEC(str(LX_+DOFF[2]),str(460.0+DOFF[3]),(k.N('KismetMathLibrary.BreakVector',InVec=pl),'Z')),bPickA=isk)
    k.IF(k.LT(V('AT'),'1.7'),lambda:k.DO('Actor.K2_TeleportTo',{'DestRotation':'0,0,0'},self=pw,DestLocation=k.F('VLerp',A=V('AP'),B=tgt,Alpha=k.F('FInterpEaseInOut',{'A':'0.0','B':'1.0','Exponent':'2.0'},Alpha=k.MAP(V('AT'),0.0,.6,0.0,1.0)))))
    k.IF(k.AND(isk,k.GT(V('AT'),str(KNK)),k.NOT(V('AHit'))),lambda:(k.SET('AHit','true'),k.DO('GameplayStatics.PlaySoundAtLocation',{'Sound':AU+'S_Knock3.S_Knock3','VolumeMultiplier':'1.4','Location':'%f,455,140'%(LX_+6)})))
    k.IF(k.AND(k.NOT(isk),k.GT(V('AT'),'0.5'),k.NOT(V('AHit'))),lambda:(k.SET('AHit','true'),k.SET('DS','3'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_DoorOpen.S_DoorOpen','VolumeMultiplier':'1.0'})))
    k.IF(k.GT(V('AT'),k.F('SelectFloat',{'A':'2.35','B':'1.35'},bPickA=isk)),lambda:(k.SET('Act','0'),(k.DO('PlayerController.ResetIgnoreMoveInput',self=pc),k.DO('Actor.EnableInput',self=pw,PlayerController=pc))))
  k.IF(k.F('Greater_IntInt',{'B':'0'},A=V('Act')),acting)
  k.SET('KT',k.F('SelectFloat',{'B':'0.0'},A=k.ADD(V('KT'),dt),bPickA=k.F('Greater_IntInt',{'B':'0'},A=V('DS'))))
  k.IF(k.AND(k.GT(V('KT'),'5.2'),ds(1)),lambda:(k.SET('DS','2'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_DoorOpen.S_DoorOpen','VolumeMultiplier':'0.55'}),say(14,14),k.SET('EndAt',k.ADD(t(),'1.3'))))
  k.SET('Swing',k.F('FInterpTo',Current=V('Swing'),Target=k.F('SelectFloat',{'A':'-96.0'},B=k.F('SelectFloat',{'A':'-9.0','B':'0.0'},bPickA=k.OR(ds(2),ds(4))),bPickA=ds(3)),DeltaTime=dt,InterpSpeed=k.F('SelectFloat',{'A':'2.6','B':'1.5'},bPickA=ds(3))))
  k.IF(k.F('KismetSystemLibrary.IsValid',Object=V('Leaf')),lambda:k.DO('Actor.K2_SetActorRotation',{'bTeleportPhysics':'true'},self=V('Leaf'),NewRotation=k.F('MakeRotator',{'Pitch':'0.0','Roll':'0.0'},Yaw=k.F('Subtract_DoubleDouble',{'A':'90.0'},B=V('Swing')))))
  k.IF(k.F('KismetSystemLibrary.IsValid',Object=V('Leaf2')),lambda:k.DO('Actor.K2_SetActorRotation',{'bTeleportPhysics':'true'},self=V('Leaf2'),NewRotation=k.F('MakeRotator',{'Pitch':'0.0','Roll':'0.0'},Yaw=k.MAP(V('Swing'),-10.0,-96.0,90.0,-6.0))))
  k.SET('In',k.GT(px,str(LX_+20.0))); CS('Indoor',k.MAP(px,LX_-60.0,LX_+70.0,0.0,1.0)); CS('Tight',k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=k.OR(k.OR(k.AND(G('TD'),k.LT(G('TDT'),'4.4')),G('Caught')),k.F('Greater_IntInt',{'B':'0'},A=V('Act')))))
  MC='KismetMaterialLibrary.SetVectorParameterValue'
  def slow():
    S_='/Game/Blueprints/Data/S_PlayerInputState'; SC_='/Game/Blueprints/SandboxCharacter_Mover'; c_=k.CAST(SC_,pw); br_=k.N('break '+S_,S_PlayerInputState=(k.N(SC_+'.PlayerInputState',self=c_),'PlayerInputState')); q_={n.split('_')[0]:n for n in ('WantsToSprint_1_840C190D4B23289C5C46E0B5A4C5C936','WantsToWalk_3_78963B154975E3BDE244A3BE438473E3','WantsToStrafe_5_64E842184F7691CD179DFCBA7158A4D9','WantsToAim_7_3A4AA0AA4DE529A3B213E68BECD246F8','WantsToCrouch_9_47D0791142F36BB93FFD9EA12F96F2B9')}
    mk=k.N('make '+S_,{q_['WantsToSprint']:'false',q_['WantsToWalk']:'true'},**{q_[n]:(br_,q_[n]) for n in ('WantsToStrafe','WantsToAim','WantsToCrouch')}); k.DO('set '+SC_+'.PlayerInputState',self=c_,PlayerInputState=(mk,'S_PlayerInputState'))
  def goi(): slow(); k.SET('FHall','true'); k.SET('ObjN',k.ADD(t(),'2.6')); say(16,16); [k.DO(MC,{'Collection':'/Game/Merrow/Materials/MPC_Weather.MPC_Weather','ParameterName':a_},ParameterValue=k.F('MakeColor',dict(zip('RGBA',[str(float(x)) for x in b_])))) for a_,b_ in (('ShelterMin',(LX_-6,100,-50,0)),('ShelterMax',(RX+60,820,330,0)))]
  k.IF(k.AND(k.AND(V('In'),k.NOT(V('FHall'))),k.GT(t(),V('EndAt'))),goi)
  k.IF(k.AND(k.AND(k.GT(px,str(HX+40.0)),k.NOT(V('FRoom'))),k.AND(k.GT(t(),V('EndAt')),free)),lambda:(k.SET('FRoom','true'),say(17,17)))
  k.IF(k.AND(k.AND(near(HX+360,190,150),k.NOT(V('FBoard'))),k.AND(k.GT(t(),V('EndAt')),free)),lambda:(k.SET('FBoard','true'),say(18,18)))
  k.DO('AudioComponent.SetVolumeMultiplier',self=V('Amb'),NewVolumeMultiplier=k.MAP(px,LX_-40.0,LX_+260.0,.9,.16)); k.DO('AudioComponent.SetVolumeMultiplier',self=V('Room'),NewVolumeMultiplier=k.MAP(px,LX_-20.0,LX_+200.0,.001,.8))
  flat(b,k,V,t,dt,pw,pc,say)
  k.SET('DoneT',k.F('SelectFloat',{'B':'0.0'},A=k.ADD(V('DoneT'),dt),bPickA=V('Done')))
  k.IF(k.AND(k.GT(V('DoneT'),'1.4'),k.NOT(V('FTitle'))),lambda:(k.SET('FTitle','true'),k.DO('GameplayStatics.PlaySound2D',{'Sound':AU+'S_Title.S_Title','VolumeMultiplier':'1.0'})))
  k.IF(k.AND(k.GT(V('DoneT'),'7.0'),key(),k.NOT(V('Leaving'))),lambda:(k.SET('Leaving','true'),k.DO('GameplayStatics.OpenLevel',{'LevelName':'/Game/Merrow/Maps/L_Rooftop'})))
  def play():
    it=lambda arr:(k.N('KismetArrayLibrary.Array_Get',TargetArray=V(arr),Index=V('Next')),'Item')
    k.DO('GameplayStatics.PlaySound2D',{'VolumeMultiplier':'2.5'},Sound=it('Snds')); k.IF(k.AND(k.F('KismetSystemLibrary.IsValid',Object=it('Faces')),k.NOT(V('Bars'))),lambda:k.DO('AnimInstance.PlaySlotAnimationAsDynamicMontage',{'SlotNodeName':'DefaultSlot','BlendInTime':'0.05','BlendOutTime':'0.2'},self=k.F('SkeletalMeshComponent.GetAnimInstance',self=k.CAST('SkeletalMeshComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=pw))),Asset=it('Faces'))); k.SET('CurTex',it('Subs')); k.SET('CurText',it('Texts')); k.SET('CurWho',it('Who')); k.SET('EndAt',k.ADD(k.ADD(t(),it('Durs')),'0.4')); k.SET('Next',k.F('Add_IntInt',{'B':'1'},A=V('Next')))
  k.IF(k.AND(k.F('LessEqual_IntInt',A=V('Next'),B=V('Until')),k.GT(t(),V('EndAt'))),play,lambda:k.IF(k.GT(t(),V('EndAt')),lambda:k.SET('CurText',(k.N('KismetStringLibrary.Concat_StrStr'),RV))))
  k.SET('Tens',k.F('FInterpTo',{'InterpSpeed':'1.6'},Current=V('Tens'),Target=k.F('SelectFloat',{'A':'0.0'},B=k.F('FMin',{'B':'1.0'},A=G('Susp')),bPickA=V('Done')),DeltaTime=dt)); k.DO('AudioComponent.SetVolumeMultiplier',self=V('Tension'),NewVolumeMultiplier=k.ADD(k.MUL(V('Tens'),'0.85'),'0.001'))
  k.SET('Duck',k.F('FInterpTo',{'InterpSpeed':'5.0'},Current=V('Duck'),Target=k.F('SelectFloat',{'A':'0.45','B':'1.0'},bPickA=k.OR(V('In'),k.F('KismetStringLibrary.NotEqual_StrStr',{'B':''},A=V('CurText')))),DeltaTime=dt)); wa=k.N('GameplayStatics.GetActorOfClass',{'ActorClass':D+'BP_Weather.BP_Weather_C'}); k.flow(wa); wc=k.CAST(D+'BP_Weather',(wa,RV)); k.DO('set '+D+'BP_Weather.Duck',self=wc,Duck=V('Duck'))
  # Kade's real body (not the hidden mannequin)
  def rig():
    B=lambda n: k.F('SceneComponent.GetSocketLocation',{'InSocketName':n},self=V('Body')); sub=lambda a,b: k.F('Subtract_VectorVector',A=a,B=b); ad=lambda a,b: k.F('Add_VectorVector',A=a,B=b); fm=lambda a,f: k.F('Multiply_VectorFloat',{'B':f},A=a) if isinstance(f,str) else k.F('Multiply_VectorFloat',A=a,B=f); bv=lambda v: k.N('KismetMathLibrary.BreakVector',InVec=v)
    # the case hangs from the bar inside his closed fingers
    mid=fm(ad(ad(B('middle_01_l'),B('middle_03_l')),ad(B('ring_01_l'),B('ring_03_l'))),'0.25'); axv=k.F('Normal',A=sub(B('index_02_l'),B('pinky_02_l'))); ab=bv(axv)
    yw=k.F('DegAtan2',Y=(ab,'Y'),X=(ab,'X')); pt=k.F('ClampAngle' if False else 'FClamp',{'Min':'-16.0','Max':'16.0'},Value=k.MUL(k.F('DegAsin',A=(ab,'Z')),'0.5'))
    k.DO('SceneComponent.K2_SetWorldLocationAndRotation',self=V('CaseRoot'),NewLocation=mid,NewRotation=k.F('MakeRotator',Yaw=yw,Pitch=pt))
    hf=k.F('Actor.GetActorRightVector',self=pw)
    on=k.OR(k.AND(k.GT(t(),'2.4'),k.LT(t(),'4.75'),k.GT(k.F('Sin',A=k.MUL(t(),'26.0')),'0.0')),k.AND(k.GT(t(),'4.75'),k.GT(k.F('Sin',A=k.MUL(t(),'3.6')),'0.86')))
    for c in ('Bud5','BudLight'): k.DO('SceneComponent.SetVisibility',self=V(c),bNewVisibility=k.AND(on,k.NOT(V('Fin'))))
    # low means low
    cp=k.CAST('CapsuleComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.CapsuleComponent'},self=pw)); dn=k.LT(k.F('CapsuleComponent.GetScaledCapsuleHalfHeight',self=cp),'75.0')
    k.SET('Crouch',k.F('FInterpTo',{'InterpSpeed':'7.0'},Current=V('Crouch'),Target=k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=dn),DeltaTime=dt))
    # right hand goes up to the ear and taps
    k.SET('TapW',k.F('FInterpTo',{'InterpSpeed':'7.0'},Current=V('TapW'),Target=k.F('SelectFloat',{'A':'1.0','B':'0.0'},bPickA=V('TapOn')),DeltaTime=dt))
    er=k.F('SceneComponent.K2_GetComponentLocation',self=V('EarRoot')); tip=B('index_03_r'); out=k.F('Multiply_VectorFloat',{'B':'2.6'},A=hf); err=k.F('InverseTransformDirection',T=k.F('SceneComponent.K2_GetComponentToWorld',self=V('Body')),Direction=sub(ad(er,out),tip))
    st=k.F('FMin',{'B':'0.12'},A=k.MUL(dt,'4.2')); up=k.F('VInterpTo',{'InterpSpeed':'3.4','Target':'0,0,0'},Current=V('Tap'),DeltaTime=dt)
    k.IF(V('TapOn'),lambda:k.SET('Tap',ad(V('Tap'),k.F('Multiply_VectorFloat',A=err,B=st))),lambda:k.SET('Tap',up))
    ai=k.CAST(AB,k.F('SkeletalMeshComponent.GetAnimInstance',self=V('Body'))); k.DO('set '+AB+'.Crouch',self=ai,Crouch=V('Crouch')); k.DO('set '+AB+'.Tap',self=ai,Tap=V('Tap'))
    k.DO('set '+AB+'.TapRot',self=ai,TapRot=k.F('MakeRotator',Pitch=k.MUL(V('TapW'),TR[0]),Yaw=k.MUL(V('TapW'),TR[1]),Roll=k.MUL(V('TapW'),TR[2])))
    # opening shots on the quay
    def cine():
      nx=V('Next'); I=lambda f,a,b: k.F(f,{'B':str(b)},A=a); k.SET('HdS',k.F('VInterpTo',{'InterpSpeed':'3.0'},Current=k.F('SelectVector',B=V('HdS'),A=k.F('SceneComponent.GetSocketLocation',{'InSocketName':'head'},self=V('Body')),bPickA=k.LT(t(),'0.5')),Target=k.F('SceneComponent.GetSocketLocation',{'InSocketName':'head'},self=V('Body')),DeltaTime=dt)); hd=V('HdS'); F_=k.F('Actor.GetActorForwardVector',self=pw); R_=k.F('Actor.GetActorRightVector',self=pw)
      at=lambda b_,f,r,u: ad(b_,ad(ad(fm(F_,str(f)),fm(R_,str(r))),k.VEC('0.0','0.0',str(u))))
      hnd=lambda a: k.VEC(k.MUL(k.F('Sin',A=k.MUL(t(),'1.1')),str(a)),k.MUL(k.F('Sin',A=k.MUL(t(),'1.37')),str(a)),k.MUL(k.F('Sin',A=k.MUL(t(),'1.9')),str(a*.7)))
      def show(c0,c1,l0,fov,a,z,sh=.5):
        u=k.MAP(t(),a,z,0.0,1.0); p=ad(k.F('VLerp',A=c0,B=c1,Alpha=u),hnd(sh)); k.DO('SceneComponent.K2_SetWorldLocationAndRotation',self=V('Cam'),NewLocation=p,NewRotation=k.F('FindLookAtRotation',Start=p,Target=l0)); k.DO('CineCameraComponent.SetFieldOfView',{'InFieldOfView':str(fov)},self=V('Cam'))
        k.DO('set CineCameraComponent.FocusSettings',self=V('Cam'),FocusSettings=(k.N('make CameraFocusSettings',{'FocusMethod':'Manual'},ManualFocusDistance=k.F('VSize',A=sub(l0,p))),'CameraFocusSettings'))
      W_=lambda x,y,z: k.VEC(str(float(x)),str(float(y)),str(float(z)))
      B1,B2,B3,B4,B5=[IS[n]-.1 for n in ('0w','02','03','04','05')]; SH=[(0,3.9,at(hd,250,-96,-104),at(hd,196,-70,-84),at(hd,0,14,-14),40,.7),
        (3.9,B1,at(hd,20,96,6),at(hd,28,84,7),at(hd,5,6,3),26,.3),
        (B1,B2,at(hd,112,34,-3),at(hd,92,22,1),at(hd,2,1,3),25,.35),
        (B2,B3,at(B('hand_l'),96,-84,-10),at(B('hand_l'),82,-70,-4),at(B('hand_l'),2,0,-12),32,.4),
        (B3,B4,at(hd,86,-52,-6),at(hd,96,-40,-4),at(hd,0,0,1),29,.35),
        (B4,B5,at(hd,-120,52,16),at(hd,-40,64,20),W_(3000,470,170),44,.5),
        (B5,44.0,at(hd,104,20,-4),at(hd,90,12,0),at(hd,2,1,2),27,.35)]
      for a_,z_,c0,c1,l0,fv,sh_ in SH: k.IF(k.AND(k.GT(t(),str(a_-.001)),k.LT(t(),str(z_+.001))),lambda:show(c0,c1,l0,fv,a_,min(z_,IEND+.5),sh_))
      k.IF(k.NOT(V('CineSet')),lambda:(k.SET('CineSet','true'),k.DO('PlayerController.SetViewTargetWithBlend',{'BlendTime':'0.0'},self=pc,NewViewTarget=k.F('ActorComponent.GetOwner',self=V('Cam')))))
      def sim():
        k.SET('HairOn','true'); ca=k.CAST('ChildActorComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.ChildActorComponent'},self=pw)); kc=k.CAST(KB,(k.N('ChildActorComponent.ChildActor',self=ca),'ChildActor')); k.DO('GroomComponent.SetEnableSimulation',{'bInEnableSimulation':'true'},self=(k.N(KB+'.Hair',self=kc),'Hair'))
      k.IF(k.AND(k.GT(t(),str(B1)),k.NOT(V('HairOn'))),sim)
      def out_(): k.SET('Cine','false'); k.IF(k.AND(V('SHit'),k.F('Less_IntInt',{'B':'5'},A=V('Next'))),lambda:(k.SET('Next','5'),k.SET('Until','7'),k.SET('FIntro','true'),k.SET('EndAt','0.0'))); k.SET('ObjT',k.ADD(t(),'1.2')); k.DO('AnimInstance.StopSlotAnimation',{'InBlendOutTime':'0.45','SlotNodeName':'DefaultSlot'},self=k.F('SkeletalMeshComponent.GetAnimInstance',self=k.CAST('SkeletalMeshComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.SkeletalMeshComponent'},self=pw)))); (k.DO('PlayerController.ResetIgnoreMoveInput',self=pc),k.DO('Actor.EnableInput',self=pw,PlayerController=pc)); k.DO('PlayerController.ResetIgnoreLookInput',self=pc); CAMON()
      k.IF(k.OR(k.AND(I('Greater_IntInt',nx,6),k.GT(t(),k.SUB(V('EndAt'),'0.45'))),k.AND(k.GT(t(),'0.6'),V('SHit'))),out_)
    k.IF(V('Cine'),cine); k.DO('LightComponent.SetIntensity',self=V('Key'),NewIntensity=k.F('SelectFloat',{'A':'95.0'},B=k.F('SelectFloat',{'B':'0.0'},A=k.F('SelectFloat',{'B':'22.0'},A=k.F('SelectFloat',{'A':'200.0','B':'38.0'},bPickA=k.AND(k.GT(V('FT'),str(FB[4])),k.LT(V('FT'),str(FB[5])))),bPickA=k.AND(k.GT(V('FT'),str(FB[6])),k.LT(V('FT'),str(FB[7])))),bPickA=k.GT(V('FT'),'0.4')),bPickA=V('Cine')))
  def first():
    ca=k.CAST('ChildActorComponent',k.F('Actor.GetComponentByClass',{'ComponentClass':'/Script/Engine.ChildActorComponent'},self=pw)); kc=k.CAST(KB,(k.N('ChildActorComponent.ChildActor',self=ca),'ChildActor')); k.SET('Body',(k.N(KB+'.Body',self=kc),'Body')); k.SET('Face',(k.N(KB+'.Face',self=kc),'Face'))
    k.DO('SceneComponent.K2_AttachToComponent',{'SocketName':'head','LocationRule':'SnapToTarget','RotationRule':'SnapToTarget','ScaleRule':'KeepWorld'},self=V('EarRoot'),Parent=V('Face')); k.DO('SceneComponent.K2_SetRelativeLocation',{'NewLocation':EAR[0]},self=V('EarRoot')); k.DO('SceneComponent.K2_SetRelativeRotation',{'NewRotation':'0,90,-90'},self=V('EarRoot')); k.SET('Rigged','true'); k.IF(V('Cine'),lambda:k.DO('GroomComponent.SetEnableSimulation',{'bInEnableSimulation':'false'},self=(k.N(KB+'.Hair',self=kc),'Hair')))
  k.IF(k.NOT(V('Rigged')),first)
  k.IF(k.F('KismetSystemLibrary.IsValid',Object=V('Body')),rig)
EAR=('4.6,-0.7,7.5',); TR=('0.0','0.0','-172.0')
def ear_mats():
  AT=unreal.AssetToolsHelpers.get_asset_tools(); ML=unreal.MaterialEditingLibrary; f=unreal.load_asset('/Game/Merrow/Materials/M_Merrow_Flat')
  for n,c,r,g in (('MI_Bud',(.30,.29,.27,1),.38,0),('MI_BudLed',(.1,.05,.02,1),.3,60)):
    p='/Game/Merrow/Materials/'+n; i=unreal.load_asset(p) if E.does_asset_exist(p) else AT.create_asset(n,'/Game/Merrow/Materials',unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i,f); ML.set_material_instance_vector_parameter_value(i,'Color',unreal.LinearColor(*c)); ML.set_material_instance_scalar_parameter_value(i,'Rough',r)
    if g: ML.set_material_instance_vector_parameter_value(i,'Glow',unreal.LinearColor(1,.42,.10,1)); ML.set_material_instance_scalar_parameter_value(i,'GlowAmt',float(g))
    ML.update_material_instance(i); E.save_loaded_asset(i)
def run():
  fonts(); ear_mats(); b,k=make(); hud(b); story(b,k); print('QT done')
