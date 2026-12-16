import hou,sys,time
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'Native.hip').as_posix(),suppress_save_prompt=True)
n=hou.node('/out/'+sys.argv[1])
print('Embedded',hou.node('/obj/SMOKE/Silk').type().definition().libraryFilePath(),flush=True)
if len(sys.argv)>4:n.parm('allframesatonce').set(int(sys.argv[4]))
if len(sys.argv)>5:n.parm('camera').set('/obj/'+sys.argv[5]);n.parm('picture').set('$HIP/renders/'+sys.argv[5]+'.$F4.png')
t=time.time()
n.render(frame_range=(int(sys.argv[2]),int(sys.argv[3])),verbose=True)
print(time.time()-t,n.errors(),n.warnings())
