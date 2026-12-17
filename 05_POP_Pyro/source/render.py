import hou,time,sys
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'SilkHybrid.hip').as_posix(),suppress_save_prompt=True)
a=hou.node('/obj/SMOKE/Silk')
a.allowEditingOfContents()
for old,new in [('Sparse_Pyro','Air'),('Fold_and_focus','Strand')]:
 src=a.node(old)
 links=list(src.outputConnections())
 data=a.createNode('file','Read_'+new)
 data.parm('file').set('$HIP/sim/'+new+'.$F4.bgeo.sc')
 for link in links:link.outputNode().setInput(link.inputIndex(),data)
n=hou.node('/out/Review')
folder=sys.argv[1]
first,last,step=map(int,sys.argv[2:5])
if len(sys.argv)>5:
 for key,val in zip(['veil','couple','mix'],map(float,sys.argv[5:8])):a.parm(key).set(val)
n.setParms(dict(allframesatonce=1,picture='$HIP/'+folder+'/Frame.$F4.png'))
if folder=='renders':n=hou.node('/out/Beauty');n.parm('picture').set('$HIP/renders/Hybrid.$F4.png')
def batch(x,y):
 t=time.time()
 hou.setFrame(x)
 v=a.geometry()
 assert v and not a.errors(),a.errors()
 print(x,y,a.evalParm('veil'),a.evalParm('couple'),a.evalParm('mix'),v.prim(0).activeVoxelCount(),flush=True)
 n.render(frame_range=(x,y,step))
 print('Done',x,y,round(time.time()-t,1),n.errors(),flush=True)
if folder!='frames':batch(first,last)
else:
 for x in range(first,last+1,8):
  y=min(x+7,last)
  if all((root/f'frames/Frame.{j:04d}.png').exists() and (root/f'frames/Frame.{j:04d}.png').stat().st_size>1000 for j in range(x,y+1)):continue
  batch(x,y)

