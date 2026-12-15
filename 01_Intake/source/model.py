import hou, math
from math import sin,cos,pi
geo=hou.pwd().geometry()
cd=geo.addAttrib(hou.attribType.Prim,'Cd',(1.,1.,1.))
def face(points,c):
    f=geo.createPolygon()
    for v in points:f.addVertex(v)
    f.setAttribValue(cd,tuple(float(i)/255 for i in c))
def pt(x,y,z):
    p=geo.createPoint();p.setPosition((x,y,z));return p
def box(x,y,z,w,h,d,c):
    v=[pt(x+a*w/2,y+b*h/2,z+k*d/2) for b in (-1,1) for a,k in [(-1,-1),(-1,1),(1,1),(1,-1)]]
    for i in range(4):
        j=(i+1)%4;face([v[i],v[j],v[j+4],v[i+4]],c)
    face(v[4:],c);face(v[3::-1],c)
def spin(profile,c):
    last=None
    for r,y in profile:
        ring=[pt(-.23+r*cos(i*pi/48),y,.10+r*sin(i*pi/48)) for i in range(96)]
        if last:
            for i in range(96):face([last[i-1],ring[i-1],ring[i],last[i]],c)
        last=ring
steel=(146,164,181);glass=(33,44,56);black=(17,24,32);ice=(118,238,255);light=(243,253,255)
box(0,3.56,-.24,1.28,1.1,.91,steel)
box(0,2.96,0,3.44,.26,1.87,steel)
box(0,2.97,.943,3.41,.205,.025,glass)
box(0,2.822,0,3.39,.026,1.83,black)
for i in range(5):box(.92+i*.119,2.965,.96,.053,.015,.01,ice if i<3 else steel)
for i in range(-18,19):box(i*.063,2.796,0,.026,.026,1.04,steel)
for s in [-1,1]:
    box(0,2.792,s*.72,2.93,.04,.048,light)
    box(s*1.44,2.79,0,.046,.045,1.15,ice)
box(0,-.116,0,3.74,.178,2.13,glass)
box(0,-.015,0,3.78,.03,2.16,steel)
spin([(.01,.004),(.78,.004),(.78,.047),(.01,.047)],black)
spin([(.773,.024),(.773,.037)],(255,154,74))
spin([(.001,.05),(.464,.05),(.55,.073),(.632,.13),(.711,.23),(.786,.409),(.79,.438),(.753,.438),(.71,.31),(.63,.202),(.52,.132),(.001,.132)],(68,79,92))
spin([(.79,.41),(.795,.439),(.787,.45),(.754,.45),(.751,.428)],steel)
box(.62,.329,.10,.39,.077,.132,steel)
box(1.107,.36,.10,.76,.102,.163,glass)
box(1.49,.36,.10,.023,.098,.16,steel)
