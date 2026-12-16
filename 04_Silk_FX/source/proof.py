import hou
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'SilkFX2.hip').as_posix(),suppress_save_prompt=True)
a=hou.node('/obj/SMOKE/Silk')
assert a.evalParm('story')==1.
def check(f,name):
 hou.setFrame(f)
 n=hou.node('/out/'+name)
 a.parm('render'+name).pressButton()
 assert Path(n.evalParm('picture')).stat().st_size>1000
 print(f,name,n.errors(),flush=True)
check(343,'Beauty')
for style in ('Obsidian','Liquid_Silk','Aerodynamic'):
 a.parm(style).pressButton()
 hou.node('/out/Preview').parm('picture').set('$HIP/renders/'+style+'.$F4.png')
 check(343,'Preview')
a.parm('Obsidian').pressButton()
for camera in ('FRONT','SIDE'):
 a.parm('view').set(camera)
 a.parm('view').pressButton()
 assert hou.node('/out/Preview').evalParm('camera')=='/obj/'+camera
 hou.node('/out/Preview').parm('picture').set('$HIP/renders/'+camera+'.$F4.png')
 check(343,'Preview')
