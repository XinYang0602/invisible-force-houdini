"""Run in a new hython process to check installation without the demo HIP."""
import hou
from pathlib import Path
root=Path(__file__).resolve().parents[1]
lib=(root/'hda/SilkStudio.hda').as_posix()
hou.hda.installFile(lib)
a=hou.node('/obj').createNode('geo','Standalone').createNode('silk::stream_studio::4.0')
assert len(a.type().definition().parmTemplateGroup().entries())==8
assert not a.spareParms()
def test(ids):
 g=a.node('Fold_and_focus').geometry()
 found=set(g.pointIntAttribValues('stream'))
 assert found==set(ids),found
 if ids:assert set(g.pointIntAttribValues('activecount'))=={len(ids)}
 print(sorted(found),flush=True)
for preset,n in [('single',1),('trio',3),('fan',6)]:
 a.parm(preset).pressButton()
 test(range(1,n+1))
a.setParms(dict(isolate=1,edit=6))
test([6])
a.parm('count').set(2)
a.parm('count').pressButton()
assert a.evalParm('edit')==2
test([2])
a.setParms(dict(isolate=0,power2=0))
test([1])
a.parm('trio').pressButton()
a.setParms(dict(on2=0))
test([1,3])
a.parm('trio').pressButton()
hou.setFrame(2)
g=a.geometry()
assert g and g.prim(0).attribValue('name')=='density' and g.prim(0).activeVoxelCount()>0,a.errors()
print('Standalone VDB',g.prim(0).activeVoxelCount(),flush=True)
