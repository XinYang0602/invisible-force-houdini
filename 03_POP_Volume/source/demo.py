import hou
from pathlib import Path
root=Path.cwd()
hou.hipFile.load((root/'Native.hip').as_posix(),suppress_save_prompt=True)
asset=hou.node('/obj/SMOKE/Silk')
preview=hou.node('/out/Preview')
hou.setFrame(61)
for name in ['FRONT','SIDE','HERO']:
    preview.setParms(dict(camera='/obj/'+name,picture='$HIP/renders/'+name+'.$F4.png'))
    if name=='HERO':
        asset.parm('second').set(0)
        preview.parm('picture').set('$HIP/renders/Single.$F4.png')
    asset.parm('renderPreview').pressButton()
    assert Path(preview.evalParm('picture')).exists()
asset.parm('second').revertToDefaults()
seq=hou.node('/out/Sequence')
seq.setParms(dict(f1=61,f2=62,res_overridex=640,res_overridey=360,resolutionx=640,resolutiony=360,samplesperpixel=3,picture='$HIP/renders/Check.$F4.png'))
assert seq.evalParm('f1')==61 and seq.evalParm('f2')==62
seq.render()
for f in (61,62):assert (root/('renders/Check.%04d.png'%f)).exists()
print('Passed')


