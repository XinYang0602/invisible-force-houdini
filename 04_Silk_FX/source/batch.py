import hou,sys,time
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'SilkFX2.hip').as_posix(),suppress_save_prompt=True)
n=hou.node('/out/Review')
mode=sys.argv[1]
w=int(sys.argv[2])
samples=int(sys.argv[3])
n.setParms(dict(allframesatonce=1,res_overridex=w,res_overridey=w*9//16,resolutionx=w,resolutiony=w*9//16,samplesperpixel=samples,volumequality=1,picture='$HIP/'+mode+'/Frame.$F4.png'))
def render(a,b,step):
 t=time.monotonic()
 n.render(frame_range=(a,b,step))
 print(a,b,round(time.monotonic()-t,2),n.errors(),flush=True)
if mode=='tests':
 render(45,540,82)
else:
 first=int(sys.argv[4]);last=int(sys.argv[5])
 for f in range(first,last+1,24):
  end=min(f+23,last)
  if all((root/mode/f'Frame.{j:04d}.png').is_file() for j in range(f,end+1)):continue
  render(f,end,1)
