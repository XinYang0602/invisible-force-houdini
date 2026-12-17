import hou,numpy as np
from pathlib import Path
r=Path.cwd()
hou.hda.installFile((r/'hda/SilkHybrid.hda').as_posix())
a=hou.node('/obj').createNode('geo').createNode('silk::intake_hybrid::3.0')
def density(a):
 g=a.geometry()
 assert not a.errors() and len(g.prims())==1 and g.prim(0).attribValue('name')=='density',a.errors()
 return g.prim(0).activeVoxelCount()
def positions(n):
 return np.frombuffer(n.geometry().pointFloatAttribValuesAsString('P'),'f').reshape(-1,3).copy()
s=a.node('Sparse_Pyro')
assert s.parm('solver').evalAsString()=='sparse'
print(a.type().definition().libraryFilePath(),a.evalParm('story'))
for f in [1,12,24]:
 hou.setFrame(f)
 print('live',f,density(a),[(v.attribValue('name'),v.activeVoxelCount()) for v in s.geometry().prims()],flush=True)
motion=positions(a.node('Follow_solved_air'))-positions(a.node('Fold_and_focus'))
print('max and RMS response',abs(motion).max(),np.sqrt((motion**2).mean()))
assert np.isfinite(motion).all() and abs(motion).max()>.001
a.parm('mix').set(0.)
print('POP only',density(a))
assert a.node('Before_after').evalParm('input')==0
a.parm('restart').pressButton()
assert hou.frame()==1
hou.hipFile.load((r/'SilkHybrid.hip').as_posix(),suppress_save_prompt=True)
a=hou.node('/obj/SMOKE/Silk')
assert a.type().definition().libraryFilePath()=='Embedded'
print(a.evalParm('mix'),a.evalParm('veil'),a.evalParm('couple'),hou.fps(),hou.playbar.frameRange())
hou.setFrame(40)
print('Embedded',density(a),a.errors())
assert hou.node('/out/Sequence').evalParm('camera')=='/obj/FILM'
print('OK')
