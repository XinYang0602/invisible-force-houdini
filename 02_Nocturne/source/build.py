import hou, math, numpy as np
from pathlib import Path
from wisps import silk
root=Path.cwd()
src=root/'source'
obj=hou.node('/obj')
hou.setFps(30)
hou.playbar.setFrameRange(1,600)
hou.playbar.setPlaybackRange(1,600)
model=obj.createNode('geo','APPLIANCE').createNode('python','Hood_and_pan')
model.parm('python').set((src/'model.py').read_text(encoding='utf-8-sig'))
model.setDisplayFlag(True)
model.setRenderFlag(True)
assert len(model.geometry().prims())>1000
steam=obj.createNode('geo','SMOKE')
sub=steam.createNode('subnet','Nocturne')
engine=sub.createNode('python','Generate_wisps')
engine.setDisplayFlag(True)
engine.setRenderFlag(True)
sub.layoutChildren()
typ='studio::nocturne::1.0'
file=(root/'hda/Nocturne.hda').as_posix()
asset=sub.createDigitalAsset(name=typ,hda_file_name=file,description='Nocturne | Silk Smoke',min_num_inputs=0,max_num_inputs=0)
asset.setName('Nocturne')
asset.allowEditingOfContents()
params=[('period','Loop length (seconds)',20.,4,60),('bend','Drift',.83,0,2),('pull','Intake focus',.68,0,1),('spread','Ribbon width',1.,.1,2.5),('second','Second wisp',.47,0,1),('opacity','Density gain',1.,0,3),('detail','Sampling',1,1,2),('seed','Phase offset',0,0,12)]
group=hou.ParmTemplateGroup()
for name,label,val,lo,hi in params:
    cls=hou.IntParmTemplate if type(val)==int else hou.FloatParmTemplate
    group.append(cls(name,label,1,default_value=(val,),min=lo,max=hi,min_is_strict=True,max_is_strict=True))
definition=asset.type().definition()
definition.setParmTemplateGroup(group)
code=(src/'wisps.py').read_text(encoding='utf-8-sig')+"""
import hou
node=hou.pwd()
geo=node.geometry()
args={name:node.parent().evalParm(name) for name in ('period','bend','pull','spread','second','opacity','detail','seed')}
p=silk(hou.time(),**args)
geo.createPoints([(0.,0.,0.)]*len(p))
geo.setPointFloatAttribValuesFromString('P',p[:,:3].copy().tobytes())
for key,val in [('density',p[:,3]),('Alpha',np.clip(p[:,3],0,1))]:
    geo.addAttrib(hou.attribType.Point,key,0.)
    geo.setPointFloatAttribValuesFromString(key,val.astype('f').tobytes())
geo.addAttrib(hou.attribType.Point,'Cd',(.69,.82,.95))
geo.addAttrib(hou.attribType.Point,'pscale',.005)
"""
asset.node('Generate_wisps').parm('python').set(code)
definition.updateFromNode(asset)
asset.matchCurrentDefinition()
asset.setDisplayFlag(True)
asset.setRenderFlag(True)
asset.setColor(hou.Color((.2,.47,.63)))
asset.setComment('Animated smoke  /  20 s loop at 30 fps')
asset.setGenericFlag(hou.nodeFlag.DisplayComment,True)
steam.layoutChildren()
for name,a,b in [('FRONT',0,0),('SIDE',90,0),('HERO',21,-3)]:
    cam=obj.createNode('cam',name)
    A,B=map(math.radians,(a,b))
    cam.parmTuple('t').set((8*math.sin(A)*math.cos(B),1.61+8*math.sin(B),8*math.cos(A)*math.cos(B)))
    cam.parmTuple('r').set((-b,a,0))
    cam.setParms(dict(projection='ortho',orthowidth=1920/310.5,resx=1920,resy=1080))
    cam.setDisplayFlag(False)
obj.layoutChildren()
def validate(asset):
    for frame in [1,61,301,600,601]:
        hou.setFrame(frame)
        g=asset.geometry()
        print(frame,asset.errors(),asset.node('Generate_wisps').errors(),flush=True)
        ref=silk((frame-1)/hou.fps())
        for key,a in [('P',ref[:,:3]),('density',ref[:,3])]:
            assert np.allclose(np.frombuffer(g.pointFloatAttribValuesAsString(key),'f'),a.flatten(),atol=1e-5)
    asset.parm('second').set(0.)
    assert asset.geometry().intrinsicValue('pointcount')==73960
    asset.parm('second').revertToDefaults()
    hou.setFrame(61)
validate(asset)
definition.copyToHDAFile('Embedded')
hou.hda.installFile('Embedded')
for d in hou.hda.definitionsInFile('Embedded'):
    if d.nodeTypeName()==typ:d.setIsPreferred(True)
steam.setSelected(True,clear_all_selected=True)
hou.hipFile.save((root/'Nocturne.hip').as_posix())
hou.hipFile.clear(suppress_save_prompt=True)
hou.hda.installFile(file)
validate(hou.node('/obj').createNode('geo').createNode(typ))
print('Fresh instance passed')

