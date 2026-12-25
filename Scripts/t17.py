exec(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/t5lib.py').read(),globals())
import time
fr=[0,time.time(),'']
def lgf(s):
  fr[0]+=1; n=time.time()
  if n-fr[1]>1: s.P(round(unreal.GameplayStatics.get_time_seconds(s.w())-s.t0,1),'FT',round(sto(s).get_editor_property('FT'),1),'fps',round(fr[0]/(n-fr[1]),1),fr[2]); fr[0]=0; fr[1]=n
def go2(s): sset(s,DS=3); s.hold.append(lgf)
def c(x): return lambda s:(s.cmd(x),fr.__setitem__(2,x))
def hideA(n,v): return lambda s:(sto(s).get_editor_property(n).set_actor_hidden_in_game(v),fr.__setitem__(2,n+' hidden '+str(v)))
Run([(1,skip),(1.2,lambda s:brain(s).set_editor_property('Off',True)),(1.5,tp(4970,430,-45,114)),(2,go2),(8,E_),(8.4,e_),
 (33,c('base')),(36,c('r.HairStrands.Visibility.MSAA.SamplePerPixel 1')),(39,c('r.HairStrands.Voxelization.Virtual.VoxelWorldSize 0.8')),(42,c('r.HairStrands.SkyLighting.SampleCount 2')),(45,c('r.HairStrands.SkyLighting.IntegrationType 0')),(48,c('r.HairStrands.Voxelization.VirtualVoxel.ForceMipLevel 0')),(51,c('r.HairStrands.ScatterSceneLighting 0')),(54,c('r.Lumen.DiffuseIndirect.Allow 0')),(57,c('r.Lumen.DiffuseIndirect.Allow 1')),(57.1,c('r.HairStrands.DeepShadow.SuperSampling 0')),(60,c('sg.ShadowQuality 1'))],'t17',63)
