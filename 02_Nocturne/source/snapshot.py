import hou,sys,json
from pathlib import Path
hou.hipFile.load(str(Path('Nocturne.hip').resolve()),suppress_save_prompt=True)
node=hou.node('/obj/SMOKE/Nocturne')
if node is None:raise RuntimeError('Missing /obj/SMOKE/Nocturne')
start,end=map(int,hou.playbar.playbackRange())
frames=[int(hou.frame())] if sys.argv[2]=='still' else range(start,end+1)
keys='period bend pull spread second opacity detail seed'.split()
data={'fps':hou.fps(),'frames':[[f,{k:node.parm(k).evalAtFrame(f) for k in keys}] for f in frames]}
print('Saved range',start,end,'fps',hou.fps(),'first settings',data['frames'][0])
Path(sys.argv[1]).write_text(json.dumps(data))
