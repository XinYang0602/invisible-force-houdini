import hou,numpy as np
from pathlib import Path
root=Path.cwd()
hou.hda.installFile((root/'hda/SilkFX2.hda').as_posix())
a=hou.node('/obj').createNode('geo').createNode('silk::intake::2.0')
def volume(n):
 g=n.geometry()
 assert not n.errors() and len(g.prims())==1 and g.prim(0).type()==hou.primType.VDB and g.prim(0).attribValue('name')=='density'
 return n.node('Fold_and_focus').geometry().intrinsicValue('pointcount')
print(a.type().definition().libraryFilePath(),volume(a))
a.parm('story').set(0)
for style in ['Aerodynamic','Liquid_Silk','Obsidian']:
 a.parm(style).pressButton()
 print(style,a.evalParm('width'),volume(a))
a.setParms(dict(second=0,fibers=0,mist=0))
assert 60000<volume(a)<69000
hou.hipFile.load((root/'SilkFX2.hip').as_posix(),suppress_save_prompt=True)
a=hou.node('/obj/SMOKE/Silk')
assert a.type().definition().libraryFilePath()=='Embedded'
print(hou.fps(),hou.playbar.frameRange(),a.parm('view').evalAsString())
for n in ('Preview','Beauty','Review','Sequence'):
 r=hou.node('/out/'+n)
 print(n,[r.evalParm(k) for k in ['f1','f2','f3','camera','res_overridex','res_overridey','picture']])
assert hou.node('/obj/APPLIANCE').evalParm('display')
a.parm('showhood').set(0)
assert not hou.node('/obj/APPLIANCE').evalParm('display')
a.parm('showhood').set(1)
for p in ['keypower','edgepower','warmth','wall']:
 a.parm(p).set(.7)
for n in ('Edge','Silver','Rim'):
 print(n,hou.node('/obj/'+n).evalParm('light_intensity'))
for n in ('hero','second','fibers','mist','width','focus','period','gain','scale','curl','radius','voxel','story'):
 assert a.parm(n)
for key in ('restart','renderPreview','renderBeauty','view','goout'):
 compile(a.parm(key).parmTemplate().scriptCallback(),key,'exec')
def pos(f):
 hou.setFrame(f)
 g=a.node('POP_Flow').geometry()
 return np.frombuffer(g.pointFloatAttribValuesAsString('P'),'f').reshape(-1,3).copy()
p=pos(1)
assert len(p)==154112
print('Measured travel',np.median((pos(25)[:,1]-p[:,1])%1))
for f in (45,127,209,316,440,521,576):
 hou.setFrame(f)
 print(f,volume(a),hou.node('/obj/FILM').evalParm('orthowidth'),flush=True)
a.parm('speed').set(.28)
a.parm('restart').pressButton()
assert hou.frame()==1
p=pos(1)
delta=np.median((pos(25)[:,1]-p[:,1])%1)
print('Adjusted',delta)
assert .24<delta<.33
print('OK')
