"""Encode Karma PNGs without compositing. Run from Native, e.g. hython source/encode.py Sequence"""
from pathlib import Path
import sys,shutil,subprocess
ff=shutil.which('ffmpeg') or 'ffmpeg'
mode=sys.argv[1]
prefix,fps,step={'Shot':('review/Shot',15,2),'Review':('renders/Review',15,2),'Sequence':('renders/Sequence',30,1)}[mode]
frames=[Path('%s.%04d.png'%(prefix,f)) for f in range(1,601,step)]
for path in frames:
    if not path.is_file():raise FileNotFoundError(path)
dest='Silk.mp4' if mode=='Shot' else mode+'.mp4'
with subprocess.Popen([ff,'-n','-v','error','-f','image2pipe','-framerate',str(fps),'-vcodec','png','-i','-','-c:v','libx264','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart',dest],stdin=subprocess.PIPE) as proc:
    for path in frames:proc.stdin.write(path.read_bytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError('Check FFmpeg and output path')
print('Saved',dest)
