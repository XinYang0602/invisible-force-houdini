import hou,sys,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for folder in ['hda','renders']:(root/folder).mkdir(exist_ok=True)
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
hou.setFps(24)
hou.playbar.setFrameRange(1,576);hou.playbar.setPlaybackRange(1,576)
sm=make(obj,'geo','SMOKE')
sub=make(sm,'subnet','Silk')
controls=[('hero','Hero strand',1.,0,2),('second','Echo pair',.24,0,1),('fibers','Fine filaments',.18,0,1),('mist','Air veil',.034,0,.25),
 ('width','Sheet width',.81,.2,2),('focus','Capture focus',.9,0,1),('bend','Drift amplitude',.8,0,1.5),('offset','Phase offset',0.,-3,3),
 ('speed','Particle travel',.146,.03,.45),('period','Drift period (s)',25.,6,60),('curl','Curl strength',.58,0,2),('scale','Eddy scale',4.,1,9),('story','24 s reveal and fade',0.,0,1),
 ('gain','Density',11.,0,45),('radius','Softness',.011,.007,.022),('voxel','Voxel size',.0055,.003,.02)]
controls.extend([('mix','Pyro mix    /    0 = POP only',.76,0,1),('veil','Wake density',1.30,0,30),('couple','Flow response (s)',.044,0,.28),('lift','Upward speed',.29,.04,.8),('swirl','Turbulence',.23,0,1.),('decay','Dissipation',.66,.12,.98),('grid','Pyro voxel size',.016,.009,.03)])
group=hou.ParmTemplateGroup()
for key,label,v,lo,hi in controls:
 group.append(hou.FloatParmTemplate(key,label,1,default_value=(v,),min=lo,max=hi,min_is_strict=True,max_is_strict=True))
styles={'Obsidian':(.81,.8,.24,.18,.034,.58,11.),'Liquid_Silk':(1.28,.95,.37,.07,.08,.42,11.),'Aerodynamic':(.44,.54,.65,.55,.012,.19,8.)}
for name,v in styles.items():
 code="kwargs['node'].setParms("+repr(dict(zip(['width','bend','second','fibers','mist','curl','gain'],v)))+")"
 group.append(hou.ButtonParmTemplate(name,name.replace('_',' '),script_callback=code,script_callback_language=hou.scriptLanguage.Python))
def addcontrol(t,idx=None):
 if idx:t.setConditional(hou.parmCondType.HideWhen,'{ edit != %d }'%idx)
 group.append(t)
def real(k,l,v,lo,hi,idx=None):
 addcontrol(hou.FloatParmTemplate(k,l,1,default_value=(v,),min=lo,max=hi,min_is_strict=True,max_is_strict=True),idx)
keys=[]
for k,l,v in [('count','Stream count',3),('edit','Edit stream',2)]:
 sync="""a=kwargs['node']
if a.evalParm('edit')>a.evalParm('count'):a.parm('edit').set(a.evalParm('count'))"""
 addcontrol(hou.IntParmTemplate(k,l,1,default_value=(v,),min=1,max=6,min_is_strict=True,max_is_strict=True,script_callback=sync,script_callback_language=hou.scriptLanguage.Python))
real('spacing','Source spacing',.55,0,1.2)
real('gather','Convergence',.97,0,1)
addcontrol(hou.ToggleParmTemplate('balance','Auto balance',default_value=True))
addcontrol(hou.ToggleParmTemplate('isolate','Solo edited stream'))
for i in range(1,7):
 k=str(i)
 addcontrol(hou.ToggleParmTemplate('on'+k,'Enable stream '+k,default_value=True),i)
 keys.append('on'+k)
 for a,l,v,lo,hi in [('sx','Horizontal offset',0.,-.4,.4),('sz','Depth offset',0.,-.42,.42),('power','Intensity',1. if i==2 else .72,0,2),('span','Width multiplier',1.,.3,1.6),('phase','Phase (rad)',[0.,1.37,-.86,2.2,-2.,.59][i-1],-3.15,3.15),('tempo','Drift rate',1.+.07*(i-2),.3,2.)]:
  real(a+k,l,v,lo,hi,i)
  keys.append(a+k)
sub.setParmTemplateGroup(group)
def channels(key,fn='chf'):
 return 'array('+','.join(fn+'("../'+key+str(i)+'")' for i in range(1,7))+')'
def expand(file):
 code=src(file)
 for k in ('on','sx','sz','power','span','phase','tempo'):code=code.replace('$'+k,channels(k,'chi' if k=='on' else 'chf'))
 return code
seed=make(sub,'attribwrangle','Prefill',snippet=src('seed.vfl'))
seed.parm('class').set(0)
dop=make(sub,'dopnet','POP_Flow',seed,cachemaxsize=512)
po=make(dop,'popobject','Silk_Particles',initial_geo='../../Prefill')
pw=make(dop,'popwrangle','Advect',snippet=src('pop.vfl'))
solver=make(dop,'popsolver','POP_Solver',po,docollision=0)
solver.setInput(2,pw)
out=make(dop,'output','Simulation',solver);out.setDisplayFlag(True)
dop.layoutChildren()
streams=make(sub,'attribwrangle','Split_streams',dop,snippet=expand('streams.vfl'))
shape=make(sub,'attribwrangle','Fold_and_focus',streams,snippet=expand('shape.vfl'))
vol=make(sub,'volumerasterizeattributes','Density_VDB',shape,attributes='density',normalize=0)
vol.parm('voxelsize').setExpression('ch("../voxel")')
exec(src('network.py'))
show(final);show(sub);sub.layoutChildren();sm.layoutChildren()
hou.setFrame(2)
for n in [fields,pyro,wake,bend,final]:g=check(n)
print([(p.type(),p.attribValue('name'),p.boundingBox()) for p in g.prims()])
assert len(g.prims())==1
mat=make(hou.node('/mat'),'principledshader::2.0','Graphite',metallic=.78,rough=.41,basecolor_usePointColor=0)
mat.parmTuple('basecolor').set((.095,.104,.12))
for name,rough,metal,col in [('Underwing',.53,.88,(.016,.020,.025)),('Glass',.135,.73,(.023,.029,.039)),('Titanium',.23,.84,(.39,.35,.29)),('Slats',.48,.62,(.025,.03,.035)),('Pearl',.31,.22,(.61,.75,.8))]:
 m=make(hou.node('/mat'),'principledshader::2.0',name,metallic=metal,rough=rough,basecolor_usePointColor=0)
 m.parmTuple('basecolor').set(col)
 if name=='Pearl':
  m.setParms(dict(emitint=.53,emitillum=0))
  m.parmTuple('emitcolor').set((.74,.88,1))
hou.node('/mat').layoutChildren()
body=make(obj,'geo','APPLIANCE',)
model=make(body,'python','Satin_edges',python=src('model.py'))
show(model);check(model)
def orient(n,pos,target):
 n.parmTuple('t').set(pos)
 n.parmTuple('r').set(hou.hmath.buildRotateLookAt(hou.Vector3(pos),hou.Vector3(target),hou.Vector3(0,1,0)).extractRotates())
for name,pos in [('HERO',(2.86,1.19,7.47)),('FRONT',(0,1.61,8)),('SIDE',(8,1.61,0))]:
 cam=make(obj,'cam',name,projection='ortho',orthowidth=6.18,resx=1920,resy=1080)
 orient(cam,pos,(0,1.61,0));cam.setDisplayFlag(False)
# Six shots. Orthographic moves keep the machined edges parallel.
film=make(obj,'cam','FILM',projection='ortho',resx=1920,resy=1080)
film.setDisplayFlag(False)
shots=[
(0,4,(-.175,.66,1.76,7,0),(-.12,.89,2.11,11,0)),
(4,8,(-.14,1.48,1.73,-31,-1),(-.03,1.63,2.13,-24,-2)),
(8,12,(-.11,1.965,3.45,-8,4),(-.04,2.03,3.85,-3,4)),
(12,17,(-.05,1.74,5.94,23,8),(0,1.76,5.74,18,8)),
(17,21,(0,2.28,2.40,-27,12),(0,2.47,1.96,-20,14)),
(21,24,(0,2.67,4.44,14,10),(0,2.58,4.78,12,10))]
for k,key in enumerate(['tx','ty','orthowidth','ry','rx']):
 expr='0'
 for start,end,A,B in reversed(shots):
  val=f'({A[k]}+({B[k]-A[k]})*($T-{start})/{end-start})'
  expr=f'if($T<{end},{val},{expr})'
 film.parm(key).setExpression(expr)
# Translate along the camera axis to maintain the framing of each target.
film.parm('tz').setExpression('8*cos(ch("ry"))*cos(ch("rx"))')
for axis,offset in [('tx','8*sin(ch("ry"))*cos(ch("rx"))'),('ty','-8*sin(ch("rx"))')]:
 p=film.parm(axis);p.setExpression('('+p.expression()+')+'+offset)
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
light('Silver',(-2.4,2.56,-1.45),4.6,(.55,3.5),(.74,.85,1))
light('Rim',(2.3,2.8,-2.8),.32,(.32,2.4),(1,.81,.68))
light('Softbox',(-1.8,3.6,3),1.3,(.7,3.8),(.84,.93,1))
light('Intake',(0,2.74,.55),.17,(1.6,.08),(.8,.91,1),(0,.4,0))
light('Edge',(.78,1.52,-2.4),2.4,(1.6,2.2),(.64,.81,1))
obj.layoutChildren()
def rop(name,w,samples):
 n=make(hou.node('/out'),'karma',name,camera='/obj/HERO',picture='$HIP/renders/'+name+'.$F4.png',engine='cpu',denoiser="oidn",samplesperpixel=samples,enablemblur=0,volumequality=2,volumesteprate=.75,diffuselimit=0,reflectionlimit=1,resolutionx=w,resolutiony=int(w*9/16),override_camerares=1,res_fraction='specific',res_overridex=w,res_overridey=int(w*9/16))
 return n
preview=rop('Preview',768,6)
beauty=rop('Beauty',1920,16)
sequence=rop('Sequence',1920,16)
review=rop('Review',960,4)
review.setParms(dict(volumequality=1))
for n,step in [(sequence,1),(review,1)]:
 for k in ['f1','f2','f3']:n.parm(k).deleteAllKeyframes()
 n.setParms(dict(trange=1,f1=1,f2=576,f3=step))
for n in (preview,beauty,sequence,review):
 n.setColor(hou.Color((.18,.44,.58)))
hou.node('/out').layoutChildren()
reset="import hou\nhou.setFrame(1)\nkwargs['node'].node('POP_Flow').parm('resimulate').pressButton()\nkwargs['node'].node('Sparse_Pyro').parm('resimulate').pressButton()"
group.append(hou.ButtonParmTemplate('restart','Reset POP + Pyro',script_callback=reset,script_callback_language=hou.scriptLanguage.Python))
for key,label in [('Preview','Render Preview  /  768 x 432'),('Beauty','Render Still  /  1920 x 1080')]:
 script="import hou\nn=hou.node('/out/"+key+"')\nif n is None or kwargs['node'].path()!='/obj/SMOKE/Silk' or hou.node('/obj/HERO') is None:\n    hou.ui.displayMessage('Use the supplied SilkStudio.hip for studio render controls.')\nelse:\n    n.render(frame_range=(hou.intFrame(),hou.intFrame()))\n    print('Saved',n.evalParm('picture')) if not hou.isUIAvailable() else hou.ui.displayMessage('Saved '+n.evalParm('picture'))"
 group.append(hou.ButtonParmTemplate('render'+key,label,script_callback=script,script_callback_language=hou.scriptLanguage.Python))

# Keep camera and lighting controls on the studio instance. The VDB works alone.
tabs=hou.ParmTemplateGroup()
def page(key,title,names,extra=()):
 items=[group.find(k) for k in names]+list(extra)
 assert all(items)
 tabs.append(hou.FolderParmTemplate(key,title,parm_templates=items,folder_type=hou.folderType.Tabs))
def button(key,label,code):
 return hou.ButtonParmTemplate(key,label,script_callback=code,script_callback_language=hou.scriptLanguage.Python)
def slider(key,label,d,maximum):
 return hou.FloatParmTemplate(key,label,1,default_value=(d,),min=0,max=maximum,min_is_strict=True,max_is_strict=True)
presets=[]
for k,l,n,w,g in [('single','One   /   Whisper',1,.55,1.),('trio','Three   /   Silk',3,.55,.97),('fan','Six   /   Fan',6,.36,.84)]:
 vals=dict(count=n,spacing=w,gather=g,edit=min(2,n),isolate=False,balance=True)
 vals.update({key:True if key.startswith('on') else group.find(key).defaultValue()[0] for key in keys})
 presets.append(button(k,l,"kwargs['node'].setParms("+repr(vals)+")"))
page('layout','Sources',['count','spacing','gather','balance'],presets)
page('details','Per stream',['edit','isolate']+keys)
page('art','Strands',['Obsidian','Liquid_Silk','Aerodynamic','hero','second','fibers','mist','width','bend','offset'])
page('moves','Motion',['story','speed','period','focus','curl','scale','restart'])
page('simulation','Pyro',['mix','veil','couple','lift','swirl','decay','grid'])
page('volume','VDB',['gain','radius','voxel'])
page('studio','Studio',[],[
 slider('keypower','Silver softbox',1.,3.),slider('edgepower','Backlight',1.,3.),slider('warmth','Warm rim',1.,3.),
 slider('wall','Background',1.,8.),
 hou.FloatParmTemplate('tint','Backlight tint',3,default_value=(.64,.81,1.),look=hou.parmLook.ColorSquare,naming_scheme=hou.parmNamingScheme.RGBA),
 hou.ToggleParmTemplate('showhood','Show product',default_value=True)])
camchange="""import hou
node=kwargs['node']
if node.path()=='/obj/SMOKE/Silk':
 for name in ('Preview','Beauty','Review','Sequence'):
  rop=hou.node('/out/'+name)
  if rop:rop.parm('camera').set('/obj/'+node.parm('view').evalAsString())"""
openout="""import hou
p=hou.ui.paneTabOfType(hou.paneTabType.NetworkEditor)
n=hou.node('/out/Sequence')
if n and p:
 p.setPwd(n.parent())
 n.setCurrent(True,clear_all_selected=True)
 p.frameSelection()"""
page('output','Render',[],[
 hou.MenuParmTemplate('view','Render camera',('HERO','FILM','FRONT','SIDE'),('Hero','Film edit','Front','Side'),script_callback=camchange,script_callback_language=hou.scriptLanguage.Python),
 group.find('renderPreview'),group.find('renderBeauty'),button('goout','Open Sequence settings',openout)])
group=tabs
asset=sub.createDigitalAsset(name='silk::stream_studio::4.0',hda_file_name=(root/'hda/SilkStudio.hda').as_posix(),description='Silk Studio | Invisible Force',min_num_inputs=0,max_num_inputs=0)
asset.setName('Silk')
definition=asset.type().definition()
definition.setParmTemplateGroup(group)
asset.matchCurrentDefinition()
kind=asset.type().name()
asset.destroy()
asset=sm.createNode(kind,'Silk')
show(asset)
for name,control in [('Silver','keypower'),('Rim','warmth'),('Edge','edgepower')]:
 p=obj.node(name).parm('light_intensity')
 p.setExpression(str(p.eval())+'*ch("/obj/SMOKE/Silk/'+control+'")')
for i,k in enumerate('rgb'):
 obj.node('Edge').parmTuple('light_color')[i].setExpression('ch("/obj/SMOKE/Silk/tint'+k+'")')
 p=bgmat.parmTuple('basecolor')[i]
 p.setExpression(str(p.eval())+'*ch("/obj/SMOKE/Silk/wall")')
body.parm('display').setExpression('ch("/obj/SMOKE/Silk/showhood")')
body.parm('tdisplay').set(1)
asset.setColor(hou.Color((.22,.46,.55)))
asset.setGenericFlag(hou.nodeFlag.DisplayComment,True)
asset.setComment('Silk Studio    /    POP + Sparse Pyro')
definition.copyToHDAFile('Embedded')
hou.hda.installFile('Embedded')
for d in hou.hda.definitionsInFile('Embedded'):
 if d.nodeTypeName()==asset.type().name():d.setIsPreferred(True)
sm.setSelected(True,clear_all_selected=True)
hou.setFrame(1)
print('Embedded',asset.type().definition().libraryFilePath())
print(asset.parm('gain').eval())
hou.hipFile.save((root/'SilkStudio.hip').as_posix())
if '--still' in sys.argv:beauty.render(frame_range=(316,316))
print('Rendered',preview.errors(),preview.warnings())

