import hou,sys,math
from pathlib import Path
root=Path.cwd()
def src(name):return (root/'source'/name).read_text(encoding='utf-8-sig')
def make(parent,kind,name,prev=None,**p):
 n=parent.createNode(kind,name)
 if prev:n.setInput(0,prev)
 n.setParms(p)
 return n
def show(n):
 n.setDisplayFlag(True);n.setRenderFlag(True)
def check(n):
 g=n.geometry()
 print(n.path(),n.errors(),n.warnings(),flush=True)
 assert g is not None
 print(g.intrinsicValue('pointcount'),g.boundingBox(),flush=True)
 return g
obj=hou.node('/obj')
hou.setFps(30)
hou.playbar.setFrameRange(1,600);hou.playbar.setPlaybackRange(1,600)
sm=make(obj,'geo','SMOKE')
sub=make(sm,'subnet','Silk')
controls=[('speed','Particle travel',.156,.03,.45),('period','Drift period (s)',20.,6,60),('width','Ribbon width',1.,.2,2),('focus','Intake focus',.68,0,1),('bend','Drift amplitude',.83,0,1.5),('second','Second wisp',.47,0,1),('gain','Density',13.,0,45),('voxel','Voxel size',.007,.003,.02)]
group=hou.ParmTemplateGroup()
for key,label,v,lo,hi in controls:
 group.append(hou.FloatParmTemplate(key,label,1,default_value=(v,),min=lo,max=hi,min_is_strict=True,max_is_strict=True))
sub.setParmTemplateGroup(group)
seed=make(sub,'attribwrangle','Prefill',snippet=src('seed.vfl'))
seed.parm('class').set(0)
dop=make(sub,'dopnet','POP_Flow',seed,cachemaxsize=512)
po=make(dop,'popobject','Silk_Particles',initial_geo='../../Prefill')
pw=make(dop,'popwrangle','Advect',snippet=src('pop.vfl'))
solver=make(dop,'popsolver','POP_Solver',po,docollision=0)
solver.setInput(2,pw)
out=make(dop,'output','Simulation',solver);out.setDisplayFlag(True)
dop.layoutChildren()
shape=make(sub,'attribwrangle','Fold_and_focus',dop,snippet=src('shape.vfl'))
vol=make(sub,'volumerasterizeattributes','Density_VDB',shape,attributes='density',normalize=0)
vol.parm('voxelsize').setExpression('ch("../voxel")')
final=make(sub,'null','OUT_VOLUME',vol)
show(final);show(sub);sub.layoutChildren();sm.layoutChildren()
hou.setFrame(4)
for n in [seed,dop,shape,vol]:g=check(n)
print([(p.type(),p.attribValue('name'),p.boundingBox()) for p in g.prims()])
assert len(g.prims())==1
mat=make(hou.node('/mat'),'principledshader::2.0','Graphite',metallic=.82,rough=.28,basecolor_usePointColor=0)
mat.parmTuple('basecolor').set((.095,.104,.12))
body=make(obj,'geo','APPLIANCE',shop_materialpath=mat.path())
model=make(body,'python','Hood_pan',python=src('model.py'))
show(model);check(model)
def orient(n,pos,target):
 n.parmTuple('t').set(pos)
 n.parmTuple('r').set(hou.hmath.buildRotateLookAt(hou.Vector3(pos),hou.Vector3(target),hou.Vector3(0,1,0)).extractRotates())
for name,pos in [('HERO',(2.86,1.19,7.47)),('FRONT',(0,1.61,8)),('SIDE',(8,1.61,0))]:
 cam=make(obj,'cam',name,projection='ortho',orthowidth=6.18,resx=1920,resy=1080)
 orient(cam,pos,(0,1.61,0));cam.setDisplayFlag(False)
def light(name,pos,power,size,col,target=(0,1.55,0)):
 n=make(obj,'hlight',name,light_type='grid',light_intensity=power,areasize1=size[0],areasize2=size[1])
 n.parmTuple('light_color').set(col)
 orient(n,pos,target);n.setDisplayFlag(False)
bgmat=make(hou.node('/mat'),'principledshader::2.0','Velvet',rough=1.,reflect=0)
bgmat.parmTuple('basecolor').set((.002,.003,.005))
bg=make(obj,'geo','DARK_STAGE',shop_materialpath=bgmat.path())
show(make(bg,'box','Back',tz=-5,ty=2,sizex=24,sizey=16,sizez=.02))
showbg=make(bg,'box','Side',tx=-7,ty=2,sizex=.02,sizey=16,sizez=20)
join=make(bg,'merge','Walls',bg.node('Back'))
join.setInput(1,showbg);show(join);bg.layoutChildren()
light('Silver',(-2.4,2.56,-1.45),6,(.55,3.5),(.74,.85,1))
light('Rim',(2.3,2.8,-2.8),.64,(.32,2.4),(1,.81,.68))
light('Softbox',(-1.8,3.6,3),1.3,(.7,3.8),(.84,.93,1))
light('Intake',(0,2.74,.55),.29,(1.6,.08),(.8,.91,1),(0,.4,0))
light('Edge',(.78,1.52,-2.4),2.25,(1.6,2.2),(.68,.83,1))
obj.layoutChildren()
def rop(name,w,samples):
 n=make(hou.node('/out'),'karma',name,camera='/obj/HERO',picture='$HIP/renders/'+name+'.$F4.png',engine='cpu',denoiser="oidn",samplesperpixel=samples,enablemblur=0,volumequality=2,volumesteprate=.75,diffuselimit=0,reflectionlimit=1,resolutionx=w,resolutiony=int(w*9/16),override_camerares=1,res_fraction='specific',res_overridex=w,res_overridey=int(w*9/16))
 return n
preview=rop('Preview',768,6)
beauty=rop('Beauty',1920,16)
sequence=rop('Sequence',1920,16)
review=rop('Review',640,3)
review.setParms(dict(volumequality=1))
for n,step in [(sequence,1),(review,2)]:
 for k in ['f1','f2','f3']:n.parm(k).deleteAllKeyframes()
 n.setParms(dict(trange=1,f1=1,f2=600,f3=step))
for n in (preview,beauty,sequence,review):
 n.setColor(hou.Color((.18,.44,.58)))
hou.node('/out').layoutChildren()
reset="import hou\nhou.setFrame(1)\nkwargs['node'].node('POP_Flow').parm('resimulate').pressButton()"
group.append(hou.ButtonParmTemplate('restart','Reset POP and rewind',script_callback=reset,script_callback_language=hou.scriptLanguage.Python))
for key,label in [('Preview','Render Preview  /  768 x 432'),('Beauty','Render Still  /  1920 x 1080')]:
 script="import hou\nn=hou.node('/out/"+key+"')\nif n is None:\n    hou.ui.displayMessage('Use the supplied Native.hip for studio render controls.')\nelse:\n    n.render(frame_range=(hou.intFrame(),hou.intFrame()))\n    print('Saved',n.evalParm('picture')) if not hou.isUIAvailable() else hou.ui.displayMessage('Saved '+n.evalParm('picture'))"
 group.append(hou.ButtonParmTemplate('render'+key,label,script_callback=script,script_callback_language=hou.scriptLanguage.Python))

asset=sub.createDigitalAsset(name='silk::native_intake::1.0',hda_file_name=(root/'hda/NativeIntake.hda').as_posix(),description='Silk | Native Intake',min_num_inputs=0,max_num_inputs=0)
asset.setName('Silk')
definition=asset.type().definition()
definition.setParmTemplateGroup(group)
asset.matchCurrentDefinition()
show(asset)
definition.copyToHDAFile('Embedded')
hou.hda.installFile('Embedded')
for d in hou.hda.definitionsInFile('Embedded'):
 if d.nodeTypeName()==asset.type().name():d.setIsPreferred(True)
sm.setSelected(True,clear_all_selected=True)
hou.setFrame(61)
check(asset)
print(asset.parm('gain').eval())
hou.hipFile.save((root/'Native.hip').as_posix())
if '--still' in sys.argv:beauty.render(frame_range=(61,61))
print('Rendered',preview.errors(),preview.warnings())






