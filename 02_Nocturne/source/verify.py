import hou,numpy as np
from pathlib import Path
from wisps import silk
root=Path.cwd()
hou.hipFile.load((root/'Nocturne.hip').as_posix(),suppress_save_prompt=True)
asset=hou.node('/obj/SMOKE/Nocturne')
print(asset.type().definition().libraryFilePath(),hou.fps(),hou.playbar.frameRange())
assert asset.type().definition().libraryFilePath()=='Embedded'
assert hou.fps()==30
hou.hipFile.clear(suppress_save_prompt=True)
hou.hda.installFile((root/'hda/Nocturne.hda').as_posix())
a=hou.node('/obj').createNode('geo').createNode('studio::nocturne::1.0')
print(a.type().definition().libraryFilePath(),hou.fps())
for fps in (24,30):
    hou.setFps(fps)
    for f in (1,61,301,600,601):
        hou.setFrame(f)
        ref=silk((f-1)/fps)
        g=a.geometry()
        print(f,hou.time(),g.intrinsicValue('pointcount'),a.errors())
        for key,b in [('P',ref[:,:3]),('density',ref[:,3])]:
            assert np.allclose(np.frombuffer(g.pointFloatAttribValuesAsString(key),'f'),b.flatten(),atol=1e-5)
for k,v in dict(second=0.,period=35.,pull=.4,bend=.9,spread=1.2,opacity=.6,detail=2,seed=3).items():
    a.parm(k).set(v)
    geo=a.geometry()
    assert not a.errors()
    print(k,geo.intrinsicValue('pointcount'))
print('Passed')
