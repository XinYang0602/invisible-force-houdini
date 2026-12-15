import cv2, numpy as np
for name in ['Nocturne','Three_views']:
    cap=cv2.VideoCapture('film/'+name+'.mp4')
    assert cap.get(cv2.CAP_PROP_FPS)==30
    samples=[]
    while True:
        ok,img=cap.read()
        if not ok:break
        assert img.shape==(1080,1920,3)
        samples.append(cv2.resize(img,(480,270),interpolation=cv2.INTER_AREA)[:,:,1])
    assert len(samples)==600
    a=np.asarray(samples,dtype='f')
    motion=np.abs(a-np.roll(a,1,axis=0)).mean((1,2))
    print(name,len(samples),'seam',motion[0],'min median max',np.min(motion),np.median(motion),np.max(motion))
    assert motion.min()>0 and motion[0]<2.5*np.median(motion)
