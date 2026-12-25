import unreal
T=unreal.BlueprintToolset; L=unreal.BlueprintEditorLibrary; E=unreal.EditorAssetLibrary; RV='ReturnValue'; M='KismetMathLibrary.'
SS=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); FL=unreal.SubobjectDataBlueprintFunctionLibrary
class Kit:
  def __init__(s,b):
    s.b=b; s.g=L.find_event_graph(b); s.x=0; s.cur=[]
    s.brr=[str(r.get_editor_property('reference')) for r in T.find_node_references(s.g,'Branch',[]) if 'ranch' in str(r.get_editor_property('reference')) or 'IfThenElse' in str(r)][0]
  def info(s,n):
    for i in T.get_connected_subgraph(n):
      if i.get_editor_property('node')==n: return i
  def pin(s,n,name,out=False):
    ps=s.info(n).get_editor_property('output_pins' if out else 'input_pins')
    for q in ps:
      m=str(q.get_editor_property('name')).replace(' ','')
      if m.lower()==name.lower() or (out and name=='AsX' and m[:2]=='As'): return q.get_editor_property('pin_id')
    raise Exception('no pin '+name+' on '+n.get_name()+' has '+str([str(q.get_editor_property('name')) for q in ps]))
  def P(s): s.x+=230; return unreal.IntPoint(s.x%9000,(s.x//9000)*900+(0 if s.x%460 else 260))
  def link(s,src,n,k): T.connect_pins(s.pin(src[0],src[1],True),s.pin(n,k))
  def N(s,ref,vals={},**links):
    try: n=T.create_node(s.g,ref,s.P())
    except Exception as e: raise Exception(ref+' :: '+str(e)[:170])
    for k,v in links.items(): s.link(v,n,k)
    for k,v in vals.items():
      try: T.set_pin_value(s.pin(n,k),v)
      except Exception as e: raise Exception(ref+' pin '+k+' = '+str(v)+' :: '+str(e)[:120])
    return n
  def F(s,f,vals={},**l):
    if f=='Multiply_VectorFloat' and 'B' in vals: vals=dict(vals); l['B']=s.F('KismetSystemLibrary.MakeLiteralDouble',{'Value':vals.pop('B')})
    return (s.N(f if '.' in f else M+f,vals,**l),RV)
  def N0(s): # this actor
    r=[str(x.get_editor_property('reference')) for x in T.find_node_references(s.g,'self',[])]; c=[x for x in r if 'self' in x.lower() and ('get' in x.lower() or 'reference' in x.lower() or x.lower()=='self')]; n=T.create_node(s.g,(c or r)[0],s.P()); return (n,str(s.info(n).get_editor_property('output_pins')[0].get_editor_property('name')))
  def V(s,n): return (s.N('self.'+n),n)
  def flow(s,n):
    for a,o in s.cur: T.connect_pins(s.pin(a,o,True),s.pin(n,'execute'))
    s.cur=[(n,'then')]; return n
  def DO(s,ref,vals={},**l): return s.flow(s.N(ref,vals,**l))
  def SET(s,n,v): return s.flow(s.N('set self.'+n,{n:v}) if isinstance(v,str) else s.N('set self.'+n,**{n:v}))
  def IF(s,c,fn,els=None):
    n=T.create_node(s.g,s.brr,s.P()); s.link(c,n,'Condition')
    for a,o in s.cur: T.connect_pins(s.pin(a,o,True),s.pin(n,'execute'))
    o=[str(q.get_editor_property('name')) for q in s.info(n).get_editor_property('output_pins')]
    s.cur=[(n,o[0])]; fn(); end=s.cur; s.cur=[(n,o[1])]
    if els: els()
    s.cur=end+s.cur
  def CAST(s,cls,src):
    n=T.create_node(s.g,'cast '+cls,s.P()); s.link(src,n,'Object'); s.flow(n); return (n,'AsX')
  def AND(s,*c):
    r=c[0]
    for k in c[1:]: r=s.F('BooleanAND',A=r,B=k)
    return r
  def OR(s,a,b): return s.F('BooleanOR',A=a,B=b)
  def NOT(s,c): return s.F('Not_PreBool',A=c)
  def OP(s,f,a,b): return s.F(f,{'B':b},A=a) if isinstance(b,str) else s.F(f,A=a,B=b)
  def GT(s,a,b): return s.OP('Greater_DoubleDouble',a,b)
  def LT(s,a,b): return s.OP('Less_DoubleDouble',a,b)
  def ADD(s,a,b): return s.OP('Add_DoubleDouble',a,b)
  def SUB(s,a,b): return s.OP('Subtract_DoubleDouble',a,b)
  def MUL(s,a,b): return s.OP('Multiply_DoubleDouble',a,b)
  def MAP(s,v,a,b,c,d): return s.F('MapRangeClamped',{'InRangeA':str(a),'InRangeB':str(b),'OutRangeA':str(c),'OutRangeB':str(d)},Value=v)
  def VEC(s,x='0.0',y='0.0',z='0.0'):
    vals={k:v for k,v in (('X',x),('Y',y),('Z',z)) if isinstance(v,str)}; l={k:v for k,v in (('X',x),('Y',y),('Z',z)) if not isinstance(v,str)}
    return s.F('MakeVector',vals,**l)
  def comp(s,cls,n,parent=None):
    hs=SS.k2_gather_subobject_data_for_blueprint(s.b); ph=hs[0]
    for h in hs:
      if parent and str(FL.get_variable_name(SS.k2_find_subobject_data_from_handle(h)))==parent: ph=h
    h,why=SS.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=ph,new_class=cls,blueprint_context=s.b)); SS.rename_subobject(h,unreal.Text(n)); return FL.get_object(SS.k2_find_subobject_data_from_handle(h))
