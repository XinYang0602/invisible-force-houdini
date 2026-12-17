em=make(sub,'attribwrangle','Smoke_injection',shape,snippet=src('source.vfl'))
fields=make(sub,'volumerasterizeattributes','Source_fields',em,attributes='density temperature v',normalize=0)
fields.parm('voxelsize').setExpression('ch("../grid")')
pyro=make(sub,'pyrosolver','Sparse_Pyro',fields,solver='sparse',cachemaxsize=650,conv_vdb=1,resize_padding=.075,resize_field='density',clampsize=1,maxsizex=2.9,maxsizey=3.45,maxsizez=2.3,ty=1.57,
 enable_buoyancy=1,buoyancylift=.39,tempcooling=.81,enable_turbulence=1,turbulence_influencefield='density',turbulence_usecontrol=0,turbulence_pulselength=.67,turbulence_swirlsize=.17,
 enable_disturbance=1,disturbance=.045,disturbance_blocksize=.056,disturbance_pulselength=.43,
 source_activate3=0,source_voperator1='add',source_vscale1=4.,source_vnormalize1=1,source_voperator4='guide',source_accguidestr4=10.,source_decguidestr4=3.,
 export_enable2=0,export_enable3=0,export_enable5=0,substeps=2,minimumsubsteps=1,dissipation_clampbelow=.003)
for p,name in [('divsize','grid'),('dissipation','decay'),('turbulence','swirl')]:
 pyro.parm(p).setExpression('ch("../'+name+'")')
smoke=make(sub,'blast','Keep_density',pyro,group='@name=density',negate=1)
wake=make(sub,'volumewrangle','Fade_at_slot',smoke,snippet=src('wake.vfl'))
bend=make(sub,'attribwrangle','Follow_solved_air',shape,snippet=src('bend.vfl'))
bend.setInput(1,pyro)
vol.setInput(0,bend)
blend=make(sub,'vdbcombine','Core_and_wake',vol,operation='add',resample='btoa',deactivate=1,bgtolerance=.0003)
blend.setInput(1,wake)
blend.parm('amult').setExpression('1-0.24*ch("../mix")')
blend.parm('bmult').setExpression('ch("../mix")*ch("../veil")')
original=make(sub,'volumerasterizeattributes','POP_reference',shape,attributes='density',normalize=0)
original.parm('voxelsize').setExpression('ch("../voxel")')
choice=make(sub,'switch','Before_after',original)
choice.setInput(1,blend)
choice.parm('input').setExpression('ch("../mix")>0')
final=make(sub,'null','OUT_VOLUME',choice)
for n in [em,fields,pyro,smoke,wake]:n.setColor(hou.Color((.64,.36,.15)))
for n in [shape,bend,vol,blend]:n.setColor(hou.Color((.13,.47,.60)))
