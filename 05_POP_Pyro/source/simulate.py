import hou,sys,time
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'SilkHybrid.hip').as_posix(),suppress_save_prompt=True)
a=hou.node('/obj/SMOKE/Silk')
s=a.node('Sparse_Pyro')
print('Solver',s.parm('solver').evalAsString(),'story',a.evalParm('story'),flush=True)
assert a.evalParm('story')==1 and s.parm('solver').evalAsString()=='sparse'
cache=root/'sim'
cache.mkdir(exist_ok=True)
t=time.time()
a.allowEditingOfContents()
s.parm('cachemaxsize').set(170)
a.node('POP_Flow').parm('cachemaxsize').set(160)
for f in range(1,int(sys.argv[1])+1):
 hou.setFrame(f)
 g=s.geometry()
 if not g or s.errors():raise Exception((f,s.errors()))
 if f%24==0 or f in (1,2,5,12,343,435):
  print(f,round(time.time()-t,2),[(p.attribValue('name'),p.activeVoxelCount(),p.voxelSize()[0]) for p in g.prims()],s.warnings(),flush=True)
 if f<=249 and (cache/f'Air.{f:04d}.bgeo.sc').exists() and (cache/f'Strand.{f:04d}.bgeo.sc').exists():continue
 g.saveToFile((cache/f'Air.{f:04d}.bgeo.sc').as_posix())
 a.node('Fold_and_focus').geometry().saveToFile((cache/f'Strand.{f:04d}.bgeo.sc').as_posix())

