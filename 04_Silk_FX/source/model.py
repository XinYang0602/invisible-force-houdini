import hou, math
from math import sin,cos,pi
g=hou.pwd().geometry()
shop=g.addAttrib(hou.attribType.Prim,'shop_materialpath','')
def face(v,mat):
 p=g.createPolygon()
 for q in v:p.addVertex(q)
 p.setAttribValue(shop,'/mat/'+mat)
def slab(x,y,z,w,h,d,R,B,mat='Graphite',steps=8):
 prev=None
 for angle in [-90,-60,-30,0,0,30,60,90]:
  sign=-1 if prev is None or angle<0 or (angle==0 and lower) else 1
  Y=y+sign*(h/2-B)+B*sin(angle*pi/180)
  r=R-B+B*cos(angle*pi/180)
  ring=[]
  for k,(sx,sz) in enumerate([(1,1),(1,-1),(-1,-1),(-1,1)]):
   for j in range(steps+1):
    a=(k+j/steps)*pi/2
    p=g.createPoint()
    p.setPosition((x+sx*(w*.5-R)+r*sin(a),Y,z+sz*(d*.5-R)+r*cos(a)))
    ring.append(p)
  if prev:
   for j in range(len(ring)):face([prev[j-1],prev[j],ring[j],ring[j-1]],mat)
  else:face(ring[::-1],mat)
  prev=ring
  lower=angle<0
 face(ring,mat)
slab(0,3.69,-.27,1.22,1.32,.79,.052,.009)
slab(0,2.997,0,3.54,.218,1.74,.111,.022)
slab(0,2.977,.003,3.552,.154,1.75,.116,.008,'Glass')
slab(0,2.898,0,3.545,.005,1.749,.115,.0016,'Titanium')
slab(0,2.855,0,3.53,.068,1.72,.109,.012,'Underwing')
for sign in [-1,1]:
 slab(0,2.805,.466*sign,3.432,.036,.709,.085,.007,'Underwing')
 slab(0,2.785,.126*sign,3.16,.006,.019,.008,.002,'Titanium')
 slab(0,2.784,.701*sign,2.95,.007,.014,.006,.002,'Pearl')
 slab(sign*1.637,2.803,0,.145,.035,.34,.037,.006,'Underwing')
for k in range(-49,50):
 slab(k*.031,2.836,0,.008,.025,.221,.003,.001,'Slats',2)
for k in range(4):
 slab(.855+.076*k,2.975,.879,.039,.008,.006,.002,.001,'Pearl' if k<3 else 'Titanium',2)

