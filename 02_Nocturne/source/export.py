import json,sys,subprocess
from datetime import datetime
from pathlib import Path
from studio import View,Image
from wisps import silk
ff='ffmpeg'
mode=sys.argv[1]
folder=Path('renders')/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
folder.mkdir(parents=True)
settings=folder/'settings.json'
subprocess.run([r'F:\houdini\bin\hython.exe','source/snapshot.py',str(settings),mode],check=True)
data=json.loads(settings.read_text())
fps=data['fps']
frames=data['frames']
if mode=='test':frames=frames[:12]
cam=View(1920,1080,21,-3,310.5)
if mode!='still':
    path=folder/'Hero.mp4'
    proc=subprocess.Popen([ff,'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(fps),'-i','-','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
for i,(frame,parms) in enumerate(frames):
    p=silk((frame-1)/fps,**parms)
    if parms['second']==0:p[:,3]*=.5
    im=cam.draw(p)
    if mode=='still':
        path=folder/('Frame_%04d.png'%frame)
        Image.fromarray(im).save(path)
    else:
        proc.stdin.write(im.tobytes())
        if i%15==0:print(i+1,'/',len(frames),flush=True)
if mode!='still':
    proc.stdin.close()
    if proc.wait():raise RuntimeError('Encoding failed')
print('Saved',path.resolve())
