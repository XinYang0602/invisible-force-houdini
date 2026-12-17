from pathlib import Path
import numpy as np, cv2 as cv, subprocess as sp, shutil
from PIL import Image, ImageDraw, ImageFont
ff=shutil.which('ffmpeg')
assert ff, 'Install FFmpeg on PATH'
Path('tmp/pdfs').mkdir(parents=True,exist_ok=True)
args=[ff,'-y','-loglevel','error','-i','film/Hybrid.mp4']
if True:
  frame=np.full((540,960,3),(7,10,14),dtype='uint8')
  im=Image.fromarray(frame); d=ImageDraw.Draw(im)
  for x,s in [(25,'01   POP'),(505,'02   POP + SPARSE PYRO')]:
   d.text((x,19),s,font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',20),fill=(204,225,240))
  frame=np.array(im)[:,:,::-1].copy()
  p=sp.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','960x540','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','tmp/pdfs/compare.mp4'],stdin=sp.PIPE)
  for f in [*range(97,193),*range(289,385)]:
   for j,base in enumerate(['../SilkFX2','.']):
    a=cv.imread(base+'/frames/Frame.%04d.png'%f)
    frame[58:,j*480:(j+1)*480]=a[58:,240:720]
   frame[58:,479:481]=[30,26,23]
   p.stdin.write(frame.tobytes())
  p.stdin.close();assert p.wait()==0
  args+=['-i','tmp/pdfs/compare.mp4','-filter_complex','[0:v]setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]','-map','[v]','-map','0:a:0','-c:a','aac','-b:a','112k','-af','apad=whole_dur=32','-t','32','-r','24']

sp.run(args+['-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','film/05_POP_Pyro.mp4'],check=True)
