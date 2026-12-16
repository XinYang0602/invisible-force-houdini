"""Grade a native Karma sequence, then encode clean and titled masters.
Run after score.py. Use 'python source/finish.py hd' on a completed Sequence ROP render."""
from pathlib import Path
import cv2 as cv,numpy as np,sys,subprocess,shutil
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(3)
ff=shutil.which('ffmpeg') or 'ffmpeg'
hd='hd' in sys.argv
w,h=(1920,1080) if hd else (960,540)
def path(i):return Path(('renders/Sequence.' if hd else 'frames/Frame.')+f'{i:04d}.png')
def ramp(v):
 v=np.clip(v,0,1)
 return v*v*(3-2*v)
def grade(bgr):
 # Lift the silver midtones but keep the black point and the metal highlights.
 a=bgr.astype('f')/255
 k=w/960
 soft=cv.GaussianBlur(a,(0,0),1.8*k)
 broad=cv.GaussianBlur(a,(0,0),8*k)
 a+=np.clip(.61*(a-soft)+.26*(soft-broad),-.027,.051)
 a=np.maximum(a,0)
 a+=.69*a*(1-a)**3
 a+=.042*cv.GaussianBlur(np.maximum(a-.27,0),(0,0),10*k)
 return np.uint8(np.clip(a*255+.5,0,255))
def tracking(text,y,size,gap,fill):
 f=ImageFont.truetype('C:/Windows/Fonts/segoeuil.ttf',int(size*3*w/960))
 letters=[f.getlength(c) for c in text]
 x=(w*3-sum(letters)-(len(text)-1)*gap*3*w/960)/2
 for c,length in zip(text,letters):
  draw.text((x,h*3*y),c,font=f,fill=fill,anchor='lm')
  x+=length+gap*3*w/960
plate=Image.new('L',(3*w,3*h))
draw=ImageDraw.Draw(plate)
tracking('INVISIBLE FORCE',.807,24,8,233)
overlay=np.asarray(plate.resize((w,h),Image.Resampling.LANCZOS),dtype='f')[:,:,None]/255
def title(frame,t):
 opacity=ramp((t-21.08)/.85)
 if opacity>0:
  frame=frame+(np.array([252,244,235],dtype='f')-frame)*overlay*opacity
 return (frame*(1-ramp((t-23.56)/.46))).astype('uint8')
def pipe(name,audio):
 args=[ff,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-']
 if audio:args+=['-i','film/Air.wav','-c:a','aac','-b:a','192k']
 args+=['-c:v','libx264','-threads','4','-preset','fast','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart','film/'+name+('_HD' if hd else '')+'.mp4']
 return subprocess.Popen(args,stdin=subprocess.PIPE)
if __name__=='__main__':
 for i in range(1,577):assert path(i).exists(),path(i)
 clean=pipe('Clean',False)
 main=pipe('Invisible_Force',True)
 prev=None
 for i in range(1,577):
  a=cv.imread(str(path(i)))
  assert a.shape==(h,w,3)
  clean.stdin.write(a.tobytes())
  # A short shutter blend at 24 fps, never across an edit.
  f=grade(a)
  if i not in (1,97,193,289,409,505):
   output=cv.addWeighted(f,.79,prev,.21,0)
  else:output=f
  prev=f
  output=title(output,(i-1)/24)
  if i in (70,153,233,343,440,551):cv.imwrite('film/Shot_%03d.png'%i,output)
  main.stdin.write(output.tobytes())
 for p in [main,clean]:
  p.stdin.close()
  assert p.wait()==0
