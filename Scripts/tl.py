# one timeline, worked out from how long each spoken line really is
import json
DU=json.load(open('C:/Users/LEGION/Documents/Unreal Projects/Nightjar/Saved/Merrow/v6.json'))
IS={}; _t=5.2
for _n in ('00','0w','01','02','03','04','05'): IS[_n]=round(_t,2); _t+=DU[_n]+.4+.02
IEND=_t
C={'f4':1.0}; 
for _a,_b,_g in (('f4','o1',.45),('o1','f5',.35),('f5','o2',.35),('o2','f6',.4),('f6','r1',3.3),('r1','e1',.65)): C[_b]=round(C[_a]+DU[_a]+_g,2)
FE=round(C['e1']+DU['e1']+.15,2)
FB=[.4,C['o1']-.2,C['f5']-.2,C['o2']-.2,C['f6']-.3,C['r1']-2.2,C['r1']-.2,C['e1']-.4,FE+1.6]; FB=[round(x,2) for x in FB]
