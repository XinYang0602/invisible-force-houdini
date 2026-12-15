import numpy as np
from numpy import sin,cos,pi,exp

def smooth(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)

def silk(time,period=20.,bend=.83,pull=.68,spread=1.,second=.47,opacity=1.,detail=1,seed=0):
    # Age is sampled continuously along each sheet. The phase travels with it.
    h=np.linspace(0,1,860*detail,dtype='f')[:,None]
    w=np.linspace(-1,1,86*detail,dtype='f')[None,:]
    phase=2*pi*(time/period)+seed*.79
    paths=[]
    for i in range(2):
        if i and second==0:continue
        t=phase-i*1.46+1.83
        u=h*(1.43-.43*h)
        a=2*t-8.3*u
        b=3*t-13.6*u+i*3
        c=5*t-21*u+i
        throat=smooth((h-.56)/.44)
        wave=np.maximum(sin(pi*h),0)**.84
        env=(.11+wave)*(1-pull*throat)
        drift=.27*sin(a+.73*sin(b))+.104*cos(b+.4*sin(c))+.041*sin(c)
        x=(-.32+i*.31)*(1-smooth(h))+(i-.5)*.102*smooth(h)+bend*env*drift
        z=(.12-i*.16)*(1-h)+bend*env*(.19*cos(a)+.07*sin(b))
        angle=1.13*sin(b)+.83*sin(a)+.7*cos(c)+i*2
        size=spread*(.032+.168*wave**1.5)*(1-.81*throat)
        fold=w*2.3+angle+.64*sin(c+w*1.6)
        X=x+size*(w*cos(angle)+.4*sin(fold)+.18*cos(2*fold+b))
        Z=z+size*(w*sin(angle)+.39*cos(fold)+.12*sin(2*fold+b))
        Y=.415+2.39*h+size*(.44*sin(fold+b)+.17*sin(c+3*w))*wave
        # Fine filaments, gradual gaps between successive puffs.
        fibers=.44+.36*cos(w*12+sin(a+w*4))+.16*cos(w*29+b)
        mass=(.16+.84*(.5+.5*cos(b+.67*sin(a)))**1.25)
        alpha=opacity*mass*exp(-3.6*w*w)*(.4+fibers)*smooth(h/.09)*(1-smooth((h-.952)/.048))
        alpha*=(second if i else 1)*(.19+.81*smooth((.65+.8*cos(t*2-8.7*u+i*.58))))*(1-.57*throat)*(.84+1.12*wave)
        X+=size*.069*sin(7*t-31*u+w*5+sin(c+w*3))
        paths.append(np.stack((X,Y,Z,alpha),axis=-1).reshape(-1,4))
    return np.concatenate(paths).astype('f')


