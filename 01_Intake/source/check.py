import cv2 as cv,numpy as np
for name,width in [('Hero',1080),('Intake',1920)]:
    cap=cv.VideoCapture('preview/'+name+'.mp4')
    assert cap.get(cv.CAP_PROP_FPS)==24
    frames=[]
    while True:
        ok,f=cap.read()
        if not ok:break
        assert f.shape==(1080,width,3)
        frames.append(cv.resize(f,(width//4,270),interpolation=cv.INTER_AREA))
    assert len(frames)==144
    diff=np.abs(np.diff(np.array(frames,dtype='int16'),axis=0)).mean(axis=(1,2,3))
    print(name,len(frames),diff.min(),diff.max())
    assert diff.min()>0
    if name=='Hero':cv.imwrite('cache/grid.jpg',np.vstack([np.hstack([frames[j] for j in row]) for row in [[0,16,32,47],[60,80,108,143]]]))
