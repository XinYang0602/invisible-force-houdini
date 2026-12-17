"""Render the three-stream motion study in eight-frame chunks."""
import hou,time
from pathlib import Path
root=Path(__file__).resolve().parents[1]
hou.hipFile.load((root/'SilkStudio.hip').as_posix(),ignore_load_warnings=True)
a=hou.node('/obj/SMOKE/Silk')
a.parm('trio').pressButton()
a.parm('restart').pressButton()
r=hou.node('/out/Review')
folder=root/'frames'
folder.mkdir(exist_ok=True)
r.setParms(dict(allframesatonce=1,picture='$HIP/frames/Trio.$F4.png',res_overridex=768,res_overridey=432,resolutionx=768,resolutiony=432))
for i in range(1,49,8):
 paths=[folder/f'Trio.{f:04d}.png' for f in range(i,i+8)]
 if all(p.exists() and p.stat().st_size>1024 for p in paths):continue
 start=time.time()
 hou.setFrame(i)
 assert a.geometry() and not a.errors(),a.errors()
 r.render(frame_range=(i,i+7,1))
 assert all(p.exists() and p.stat().st_size>1024 for p in paths),r.errors()
 print(i,i+7,round(time.time()-start,1),flush=True)
