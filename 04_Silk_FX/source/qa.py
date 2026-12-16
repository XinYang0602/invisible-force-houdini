from pathlib import Path
import cv2 as cv,numpy as np,sys,shutil,subprocess,json
cv.setNumThreads(2)
cuts={97,193,289,409,505}
summary={}
def inputs():
 for i in range(1,577):
  yield cv.imread('frames/Frame.%04d.png'%i)
def decoded(path):
 video=cv.VideoCapture(path)
 assert video.isOpened() and video.get(cv.CAP_PROP_FPS)==24
 while True:
  ok,frame=video.read()
  if not ok:break
  yield frame
 video.release()
def check(name,frames):
 prev=None
 deltas={}
 samples=[]
 for i,f in enumerate(frames,1):
  assert f is not None and f.shape==(540,960,3),i
  if i in [19,53,93,98,146,192,193,252,288,289,345,408,409,450,504,505,550,573]:
   samples.append(cv.resize(f,(384,216),interpolation=cv.INTER_AREA))
  if prev is not None and i not in cuts:
   deltas[i]=float(cv.absdiff(prev,f).mean())
  prev=f
 assert i==576
 best=sorted(deltas,key=deltas.get,reverse=True)[:6]
 duplicates=[i for i,v in deltas.items() if v<.00001]
 summary[name]=dict(frames=i,largest_deltas={j:round(deltas[j],4) for j in best},duplicates=duplicates)
 print(name,summary[name])
 cv.imwrite('tests/'+name+'.jpg',np.vstack([np.hstack(samples[j:j+3]) for j in range(0,18,3)]))
check('Karma',inputs())
for name in ['Clean','Invisible_Force']:check(name,decoded('film/'+name+'.mp4'))
ff=shutil.which('ffmpeg') or 'ffmpeg'
audio=subprocess.check_output([ff,'-v','error','-i','film/Invisible_Force.mp4','-map','0:a:0','-ac','2','-ar','48000','-f','f32le','-'])
a=np.frombuffer(audio,'f')
assert 23.99<len(a)/96000<24.04 and .1<np.abs(a).max()<1
summary['audio']={'seconds':len(a)/96000,'peak':float(np.max(np.abs(a)))}
Path('tests/checks.json').write_text(json.dumps(summary,indent=2))
