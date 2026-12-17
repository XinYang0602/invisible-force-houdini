"""Assemble the 17 second silent walkthrough from real Karma frames and UI captures."""
from pathlib import Path
import os,shutil,subprocess
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
ff=shutil.which('ffmpeg')
if not ff:
 import imageio_ffmpeg
 ff=imageio_ffmpeg.get_ffmpeg_exe()
fonts=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
def font(s,b=False):return ImageFont.truetype(str(fonts/('segoeuib.ttf' if b else 'segoeui.ttf')),s)
ink='#e7edf2'
blue='#98d9d5'
dim='#a7b5c4'
def card(i,title,sub,lines,pic):
 im=Image.new('RGB',(1280,720),'#080e15')
 d=ImageDraw.Draw(im)
 def txt(x,y,t,s,c=ink,b=False):
  f=font(s,b)
  assert x+d.textlength(t,font=f)<1250
  d.text((x,y),t,font=f,fill=c)
 txt(48,38,'INVISIBLE FORCE     /     06',20,blue,True)
 txt(975,38,'SILK STUDIO     /     V4.0',19,dim)
 d.line((48,93,1232,93),fill='#30414b')
 txt(48,185,'0'+str(i)+'   /   '+sub,19,blue,True)
 txt(45,230,title,49,ink,True)
 for j,line in enumerate(lines.split('|')):txt(48,325+37*j,line,25,dim)
 with Image.open(pic) as frame:
  frame.thumbnail((768,500),Image.Resampling.LANCZOS)
  im.paste(frame,(848-frame.width//2,360-frame.height//2))
 d.line((48,632,1232,632),fill='#30414b')
 txt(48,656,'HOUDINI 22     /     POP   +   SPARSE PYRO',18,dim,True)
 txt(955,656,'HDA   /   PARAMETERS' if i in [4,5] else ('KARMA   /   24 FPS' if i==6 else 'KARMA   /   FRAME 04'),18,blue)
 return im
steps=[
('Whisper','ONE STREAM','Start with a single fold.|Watch the tip narrow as it|reaches the intake.','gallery/single.png'),
('Silk','THREE STREAMS','Two quieter wisps frame|the center. Dark gaps keep|the three paths readable.','gallery/trio.png'),
('Fan','SIX STREAMS','Widen the intake coverage.|Auto balance reduces density|as more streams enter.','gallery/fan.png'),
('Sources','LAYOUT','Choose a preset. Adjust|spacing at the base and|convergence near the hood.','panels/4_01_Sources.png'),
('Per stream','CONTROL','Solo one stream to adjust|its position, width, intensity|and drift timing.','panels/4_02_Per_stream.png')]
cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-an','-c:v','libx264','-threads','4','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(root/'06_Silk_Studio.mp4')]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
 last=None
 for i,(title,sub,lines,file) in enumerate(steps,1):
  im=card(i,title,sub,lines,root/'docs'/file)
  if last is None:last=im
  for k in range(1,7):proc.stdin.write(Image.blend(last,im,k/6).tobytes())
  frame=im.tobytes()
  for k in range(66):proc.stdin.write(frame)
  last=im
 for i in range(1,49):
  im=card(6,'In motion','THREE STREAMS','One POP simulation feeds|three strands into a shared|Sparse Pyro solver.',root/'frames'/f'Trio.{i:04d}.png')
  proc.stdin.write(im.tobytes())
 proc.stdin.close()
 assert proc.wait()==0
