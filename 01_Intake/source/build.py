import hou,math,numpy as np,json
from pathlib import Path
root=Path.cwd()
src=root/'source'
obj=hou.node('/obj')
hou.setFps(24)
hou.playbar.setFrameRange(1,144)
hou.playbar.setPlaybackRange(1,144)
def node(parent,kind,name,prev=None):
    n=parent.createNode(kind,name)
    if prev:n.setInput(0,prev)
    return n
def end(parent,prev,name):
    n=node(parent,'null',name,prev)
    n.setDisplayFlag(True);n.setRenderFlag(True);parent.layoutChildren()
    return n
m=node(obj,'geo','HOOD_and_PAN')
model=node(m,'python','Build_appliance')
model.parm('python').set((src/'model.py').read_text(encoding='utf-8-sig'))
mesh=end(m,model,'OUT_product')
s=node(obj,'geo','STEAM')
seed=node(s,'python','Particle_IDs')
seed.parm('python').set('import hou\nhou.pwd().geometry().createPoints([(0.,0.,0.)]*165000)')
v=node(s,'attribwrangle','Suction',seed)
for name,label,val in [('travel','Travel time (s)',2.35),('swirl','Turbulence',.88)]:
    v.addSpareParmTuple(hou.FloatParmTemplate(name,label,1,default_value=(val,),min=.1,max=4))
v.parm('snippet').set((src/'flow.vfl').read_text(encoding='utf-8-sig'))
out=end(s,v,'OUT_particles')
s.setColor(hou.Color((.15,.66,.72)))
views=[('FRONT',0,0),('SIDE',90,0),('HERO',32,-6)]
for name,a,b in views:
    cam=node(obj,'cam',name)
    A,B=map(math.radians,(a,b))
    cam.parmTuple('t').set((8*math.sin(A)*math.cos(B),1.62+8*math.sin(B),8*math.cos(A)*math.cos(B)))
    cam.parmTuple('r').set((-b,a,0))
    cam.setParms(dict(projection='ortho',orthowidth=4.95,resx=1080,resy=1080))
    cam.setDisplayFlag(False)
obj.layoutChildren()
hou.setFrame(82)
s.setSelected(True,clear_all_selected=True)
for n in [model,seed,v,out]:
    n.cook(force=True)
    print(n.name(),n.errors(),n.warnings(),flush=True)
    assert not n.errors()
hou.hipFile.save(str(root/'Intake.hip'))
hou.hipFile.load(str(root/'Intake.hip'),suppress_save_prompt=True)
g=hou.node('/obj/HOOD_and_PAN/OUT_product').geometry()
assert len(g.prims())>1000
json.dump([([[*p.position()] for p in f.points()],f.attribValue('Cd')) for f in g.prims()],open('cache/mesh.json','w'))
out=hou.node('/obj/STEAM/OUT_particles')
for i in range(1,145):
    hou.setFrame(i)
    g=out.geometry()
    data=np.column_stack([np.frombuffer(g.pointFloatAttribValuesAsString(key),'f').reshape(-1,n) for key,n in [('P',3),('Alpha',1)]])
    assert len(data)>0 and np.isfinite(data).all()
    if i%24==0 or i==1:print(i,len(data),data.min(0),data.max(0),flush=True)
    np.save('cache/%03d'%i,data.astype('f2'))

