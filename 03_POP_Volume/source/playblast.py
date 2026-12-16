import hou,time
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'Native.hip').as_posix(),suppress_save_prompt=True)
preview=hou.node('/out/Preview')
preview.setParms({'picture':'$HIP/review/Shot.$F4.png','samplesperpixel':3,'volumequality':1,'res_overridex':640,'res_overridey':360,'resolutionx':640,'resolutiony':360,'allframesatonce':1})
t=time.time()
for f in range(1,601,60):
 if all((root/("review/Shot.%04d.png"%j)).exists() for j in range(f,f+60,2)):continue
 preview.render(frame_range=(f,f+58,2))
 print(f,time.time()-t,preview.errors(),flush=True)

