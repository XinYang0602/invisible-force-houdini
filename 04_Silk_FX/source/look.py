import hou,sys,time
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'SilkFX2.hip').as_posix(),suppress_save_prompt=True)
asset=hou.node('/obj/SMOKE/Silk')
n=hou.node('/out/Review')
def run(name,frames):
 n.parm('picture').set('$HIP/tests/'+name+'.$F4.png')
 for f in frames:
  t=time.time()
  hou.setFrame(f)
  print(f,hou.node('/obj/FILM').parmTuple('t').eval(),flush=True)
  n.render(frame_range=(f,f))
  print(name,f,time.time()-t,n.errors(),flush=True)
if sys.argv[1]=='styles':
 for p in ['Obsidian','Liquid_Silk','Aerodynamic']:
  asset.parm(p).pressButton()
  run(p,[343])
else:run(sys.argv[1],list(map(int,sys.argv[2:])))
