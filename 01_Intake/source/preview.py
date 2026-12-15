import cv2 as cv,numpy as np,json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(4)
mesh=json.load(open('cache/mesh.json'))
cyan=(112,230,228)
def label(img,x,y,txt,size,color=(203,216,224),font='consola'):
    ImageDraw.Draw(img).text((x,y),txt,font=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',size),fill=color)
class View:
    def __init__(self,w,h,a,b,scale):
        self.w,self.h=w,h
        w,h,scale=w*2,h*2,scale*2
        a,b=np.radians([a,b])
        c,s=np.cos(a),np.sin(a)
        f,g=np.cos(b),np.sin(b)
        self.M=np.array([[c,0,-s],[g*s,-f,g*c],[f*s,g,f*c]],'f').T*scale
        self.o=np.array([w*.5,h*.5,0],'f')-1.61*self.M[1]
        Y,X=np.mgrid[:h,:w]
        glow=np.exp(-((X-w*.5)**2+(Y-h*.52)**2)/(scale*1.55)**2)
        img=np.array([8,14,21])+glow[:,:,None]*[18,30,36]
        depth=np.full((h,w),-1.e5)
        for pts,col in mesh:
            pts=np.array(pts)
            V=pts@self.M+self.o
            n=np.cross(V[1]-V[0],V[2]-V[0])
            if abs(n[2])<1.e-6:continue
            n/=np.linalg.norm(n)
            x,y,W,H=cv.boundingRect(V[:,:2].astype('f'))
            x1,y1=min(w,x+W+1),min(h,y+H+1)
            x,y=max(0,x),max(y,0)
            if x>=x1 or y>=y1:continue
            ix=np.s_[y:y1,x:x1]
            mask=np.zeros((y1-y,x1-x),'uint8')
            cv.fillConvexPoly(mask,np.rint(V[:,:2]-[x,y]).astype('int32'),1)
            yy,xx=np.nonzero(mask)
            yy+=y;xx+=x
            z=V[0,2]-((xx-V[0,0])*n[0]+(yy-V[0,1])*n[1])/n[2]
            take=z>depth[yy,xx]
            yy,xx,z=yy[take],xx[take],z[take]
            depth[yy,xx]=z
            u=(xx-w*.5)/scale
            t=u+.25*yy/scale
            shade=.35+.48*abs(n[2])+.28*abs(n[1])+.17*n[0]
            refl=.4*np.exp(-((t+.72)/.49)**2)+.28*np.exp(-((t-1.45)/.24)**2)-.23*np.exp(-((t-.39)/.55)**2)
            if max(col)>.9:shade,refl=1,0
            img[yy,xx]=np.array(col)*255*np.expand_dims(shade+refl,-1)
        self.bg=img.clip(0,255).astype('uint8')
        for y in np.linspace(.45,2.79,13):
            for sign in [-1,1]:
                x=int(w*.5+sign*scale*1.92)
                j=round(h*.5+(1.61-y)*scale)
                cv.line(self.bg,(x,j),(x+sign*(13 if abs(y-1.62)<.02 else 5),j),(61,86,96))
        w,h,scale=self.w,self.h,scale/2
        self.bg=cv.resize(self.bg,(w,h),interpolation=cv.INTER_AREA)
        self.M/=2
        self.o/=2
        depth=depth[::2,::2]/2
        self.scale=scale
        self.depth=depth
        self.ix=np.s_[int(h*.5-1.36*scale):int(h*.5+1.33*scale),int(w*.5-1.70*scale):int(w*.5+1.70*scale)]
        self.tint=np.linspace([139,233,255],[255,238,210],self.bg[self.ix].shape[0],dtype='f')[:,None,:]
    def draw(self,p):
        img=self.bg.copy()
        v=p[:,:3]@self.M+self.o
        x,y=np.rint(v[:,:2]).astype('i').T
        ok=v[:,2]>self.depth[y,x]
        d=np.bincount((x+y*self.w)[ok],p[ok,3],minlength=self.w*self.h).reshape(self.h,self.w)[self.ix].astype('f')
        d*=self.scale**2/27500
        fine=cv.GaussianBlur(d,(0,0),self.scale*.018)
        soft=cv.GaussianBlur(d,(0,0),self.scale*.044)
        a=1-np.exp(-(.73*fine+.27*soft))
        a*=self.depth[self.ix]<-10000
        bg=img[self.ix]
        bg[:]=bg+(self.tint-bg)*a[:,:,None]*.92
        return img
views=[View(1152,944,32,-6,228),View(716,464,0,0,111),View(716,464,90,0,111)]
hero=View(1080,1080,32,-6,221)
canvas=Image.new('RGB',(1920,1080),(5,10,16))
label(canvas,34,20,'INTAKE',50,(236,243,247),'bahnschrift')
label(canvas,238,40,'/   RANGE HOOD     +     PARTICLE STUDY',21,cyan)
label(canvas,1610,40,'HOUDINI 22    /    01',21)
for view,(x,y),name in zip(views,[(18,102),(1186,102),(1186,582)],['01   THREE-QUARTER','02   FRONT','03   SIDE']):
    im=Image.fromarray(view.bg)
    label(im,24,21,name,18,cyan)
    view.bg=np.array(im)
def frame(i):
    p=np.load('cache/%03d.npy'%i).astype('f')
    out=canvas.copy()
    for view,pos in zip(views,[(18,102),(1186,102),(1186,582)]):out.paste(Image.fromarray(view.draw(p)),pos)
    label(out,46,991,'F %03d   /   144      24 FPS'%i,18)
    ImageDraw.Draw(out).rectangle((18,1060,18+int(1884*i/144),1062),fill=cyan)
    return out
if 'test' in sys.argv:
    frame(85).resize((1152,648)).save('cache/check.png')
else:
    ff='ffmpeg'
    proc=subprocess.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','preview/Intake.mp4'],stdin=subprocess.PIPE)
    clean=subprocess.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','preview/Hero.mp4'],stdin=subprocess.PIPE)
    for i in range(1,145):
        clean.stdin.write(hero.draw(np.load('cache/%03d.npy'%i).astype('f')).tobytes())
        im=frame(i)
        if i==85:im.save('preview/Still.png')
        proc.stdin.write(im.tobytes())
    clean.stdin.close()
    proc.stdin.close()
    assert clean.wait()==0
    assert proc.wait()==0



