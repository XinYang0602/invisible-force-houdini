import hou
from pathlib import Path
root=Path(__file__).resolve().parents[1]
hou.hipFile.load((root/'SilkStudio.hip').as_posix(),ignore_load_warnings=True)
a=hou.node('/obj/SMOKE/Silk')
print(a.type().name(),len(a.spareParms()),a.parms()[0])
def test(ids):
 g=a.node('Fold_and_focus').geometry()
 actual=set(g.pointIntAttribValues('stream'))
 print(actual,g.boundingBox(),flush=True)
 assert actual==set(ids)
for name,n in [('single',1),('fan',6),('trio',3)]:
 a.parm(name).pressButton()
 test(range(1,n+1))
a.setParms(dict(edit=3,isolate=True))
test([3])
a.setParms(dict(isolate=False,on2=False))
test([1,3])
a.parm('trio').pressButton()
for name in ['trio','single','fan']:
 a.parm(name).pressButton()
 a.parm('restart').pressButton()
 hou.setFrame(4)
 g=a.geometry()
 assert g and g.prim(0).attribValue('name')=='density',a.errors()
 out=root/'docs/gallery'
 out.mkdir(parents=True,exist_ok=True)
 r=hou.node('/out/Preview')
 r.parm('picture').set((out/(name+'.png')).as_posix())
 r.render(frame_range=(4,4))
 print(name,r.errors(),flush=True)
