import os
os.environ["PATH"]=os.pathsep.join(p for p in os.environ["PATH"].split(os.pathsep) if "systemprofile" not in p.lower())
import hou, numpy as np
from pathlib import Path
root=Path.cwd()
hou.hda.installFile((root/'hda/NativeIntake.hda').as_posix())
inst=hou.node('/obj').createNode('geo').createNode('silk::native_intake::1.0')
def test(a):
    g=a.geometry()
    assert len(g.prims())==1 and g.prim(0).type()==hou.primType.VDB and g.prim(0).attribValue('name')=='density'
    assert not a.errors(),a.errors()
    return a.node('Fold_and_focus').geometry().intrinsicValue('pointcount')
print('Library',inst.type().definition().libraryFilePath(),test(inst))
inst.parm('second').set(0.)
assert 29000<test(inst)<31000
print('Single wisp',test(inst))
hou.hipFile.load((root/'Native.hip').as_posix(),suppress_save_prompt=True)
a=hou.node('/obj/SMOKE/Silk')
print(a.type().definition().libraryFilePath(),hou.fps(),hou.playbar.playbackRange())
assert a.type().definition().libraryFilePath()=='Embedded'
for name in ['renderPreview','renderBeauty']:
    cb=a.parm(name).parmTemplate().scriptCallback()
    assert cb
    compile(cb,'callback','exec')
for name in ['Preview','Beauty','Sequence','Review']:
    n=hou.node('/out/'+name)
    print(name,n.evalParm('picture'),n.evalParm('trange'),n.evalParm('f1'),n.evalParm('f2'),n.evalParm('res_overridex'))
def pos(frame):
    hou.setFrame(frame)
    g=a.node('POP_Flow').geometry()
    p=np.frombuffer(g.pointFloatAttribValuesAsString('P'),'f').reshape(-1,3)
    assert len(p)==61440
    print(frame,p[0],g.point(0).attribValue('v'),flush=True)
    return p
p=pos(1); q=pos(31)
delta=(q[:,1]-p[:,1])%1
print('Travel per second',np.median(delta),flush=True)
assert .13<np.median(delta)<.18
for f in [61,300,600]:
    pos(f)
    print('Density source points',test(a))
a.parm('speed').set(.28)
a.parm('restart').pressButton()
assert hou.frame()==1
p=pos(1)
r=pos(31)
print('Adjusted travel',np.median((r[:,1]-p[:,1])%1))
assert np.median((r[:,1]-p[:,1])%1)>.22 and np.median((r[:,1]-p[:,1])%1)<.32
print('OK')



