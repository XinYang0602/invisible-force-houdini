from pathlib import Path
import zipfile,cv2,numpy as np
cap=cv2.VideoCapture('Silk.mp4')
assert cap.get(cv2.CAP_PROP_FPS)==15
frames=[]
while True:
 ok,frame=cap.read()
 if not ok:break
 assert frame.shape==(360,640,3)
 frames.append(frame[60:301,205:430,1])
assert len(frames)==300
diff=np.abs(np.diff(np.array(frames,dtype='f'),axis=0)).mean((1,2))
print(len(frames),diff.min(),np.median(diff),diff.max(),diff.argmax())
assert diff.min()>0
cv2.imwrite('tests/motion.jpg',np.vstack([np.hstack(frames[j:j+100:20]) for j in [0,100,200]]))
files=['Native.hip','hda/NativeIntake.hda','Classroom.html','Silk.mp4','README.md']+['renders/'+s+'.0061.png' for s in ['Beauty','Single','FRONT','SIDE','Preview']]+list(Path('source').glob('*.py'))+list(Path('source').glob('*.vfl'))
with zipfile.ZipFile('../Silk-Native.zip','w',8) as z:
 for p in files:z.write(p)
with zipfile.ZipFile('../Silk-Native.zip') as z:
 assert z.testzip()==None
 print(len(z.namelist()))
