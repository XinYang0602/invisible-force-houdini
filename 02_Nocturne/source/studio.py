import cv2 as cv,numpy as np,json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(4)
mesh=json.load(open('source/mesh.json'))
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
        img=np.array([1,2,4])+glow[:,:,None]*[7,9,12]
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
            ht=pts[:,1].mean()
            strip=lambda center,width: np.exp(-((u-center)/width)**2)
            L=4+22*strip(-1.12,.38)+14*strip(1.3,.54)+7*strip(.2,.74)
            if ht>2.7:
                L*=.53+1.08*abs(n[2])
                L+=strip(-.92,.19)*28+strip(1.28,.085)*24
                if ht>3.11:L*=.37
                if .79>max(col)>.6:L*=1.65
                if ht<2.82:L*=.46
                if max(col)>.9:L=23+180*strip(-.38,.72)+97*strip(.79,.32)
            else:
                L*=.44+.93*abs(n[2])
                if ht<.074:L*=.35
                if ht>.4:L=18+131*strip(-.7,.29)+84*strip(.375,.12)
                if ht>.1 and ht<.4:L+=38*strip(-.86,.085)+13*strip(.29,.07)
            img[yy,xx]=np.asarray(L)[...,None]*[.88,.94,1.0]
        self.bg=cv.resize(img.astype('f'),(self.w,self.h),interpolation=cv.INTER_AREA)
        self.M/=2
        self.o/=2
        self.scale=scale/2
        self.depth=depth[::2,::2]/2
        self.grain=np.random.default_rng(34).normal(0,.66,(self.h,self.w,1)).astype('f')
    def draw(self,p):
        img=self.bg.copy()
        v=p[:,:3]@self.M+self.o
        x,y=v[:,:2].T
        l=int(self.w/2-self.scale*1.1)
        r=self.w-l
        y0=int(self.h/2-self.scale*1.35)
        y1=self.h-y0
        x,y=x-l,y-y0
        keep=(x>=0)&(x<r-l-1)&(y>=0)&(y<y1-y0-1)
        count=len(p)
        if not keep.all():x,y,p=x[keep],y[keep],p[keep]
        ix,iy=x.astype('i'),y.astype('i')
        dx,dy=x-ix,y-iy
        width=r-l
        n=(y1-y0)*width
        idx=ix+width*iy
        d=sum(np.bincount(idx+j,weights=p[:,3]*weight,minlength=n) for j,weight in [(0,(1-dx)*(1-dy)),(1,dx*(1-dy)),(width,dy*(1-dx)),(width+1,dy*dx)]).reshape(y1-y0,width).astype('f')
        s=self.scale
        d*=s*s/count*1.26
        blur=lambda x:cv.GaussianBlur(d,(0,0),max(.58,x*s))
        fine=blur(.003)
        soft=blur(.011)
        haze=blur(.038)
        a=1-np.exp(-(.48*fine+.30*soft+.22*haze))
        a*=self.depth[y0:y1,l:r]<-10000
        tint=np.linspace([182,210,235],[235,222,202],y1-y0,dtype='f')[:,None,:]
        region=img[y0:y1,l:r]
        region+=(tint-region)*a[:,:,None]
        return np.clip(img+self.grain,0,255).astype('uint8')
if __name__=='__main__':
    from wisps import silk
    v=View(1280,720,21,-3,207)
    samples=[cv.resize(v.draw(silk(t)),(640,360),interpolation=cv.INTER_AREA) for t in [0,2,4,6,8,10]]
    Image.fromarray(np.vstack([np.hstack(samples[i:i+2]) for i in [0,2,4]])).save('tests/'+sys.argv[1]+'.jpg',quality=95)


