"""An original, quiet stereo air texture. No samples."""
import numpy as np
from scipy import signal
import wave
from pathlib import Path
rng=np.random.default_rng(230)
rate=48000
t=np.arange(rate*24)/rate
tau=2*np.pi
def smooth(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
def pulse(center,width):
 return np.exp(-.5*((t-center)/width)**2)
def noise(lo,hi):
 x=signal.sosfilt(signal.butter(3,[lo,hi],btype='bandpass',output='sos',fs=rate),rng.normal(size=len(t)))
 return x/x.std()
def sine(f,phase=0):
 return np.sin(tau*(t*f+.13*np.sin(t*.88+phase))+phase)
sub=.12*sine(55)+.042*sine(110)+.025*sine(164.81,2)
move=smooth((t-1)/7)*(1-smooth((t-18.6)/2.6))
breath=(.21*pulse(2.3,1.3)+.49*pulse(6,1.9)+.64*pulse(10.85,1.45)+.65*pulse(15,2.4)+pulse(19.65,.97))
bell=np.zeros_like(t)
for start,note,gain in [(1.1,329.63,.35),(4.2,493.88,.23),(8,246.94,.47),(12.35,220,.38),(17.05,329.63,.29),(21.,440,.65)]:
 u=np.maximum(t-start,0)
 bell+=gain*(1-np.exp(-u*4))*np.exp(-u*.77)*(.21*sine(note)+.075*sine(note*2.003)+.025*sine(note*3.01))
common=noise(90,290)
channels=[]
for sign in [-1,1]:
 pan=1+sign*.24*np.sin(t*.68)
 air=(.038*common+.028*noise(220,660)+.009*noise(600,2700)+.003*noise(2700,6800))*breath*pan
 air+=.016*noise(560,1020)*pulse(19.7,.9)
 tone=sub*(move*.67+.27*breath)+.023*sine(220+sign*.32)*pulse(14,4)+bell
 mix=air+tone+.1*sine(73.42)*pulse(21.25,.48)
 channels.append(mix*smooth(t/.75)*(1-smooth((t-22.1)/1.78)))
x=np.stack(channels,axis=1)
x*=.53/np.max(abs(x))
print('peak, rms',abs(x).max(),np.sqrt(np.mean(x*x)))
with wave.open('film/Air.wav','wb') as file:
 file.setparams((2,2,rate,len(t),'NONE','NONE'))
 file.writeframes((x*32767).astype('<i2').tobytes())
