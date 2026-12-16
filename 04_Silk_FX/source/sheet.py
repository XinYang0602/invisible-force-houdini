from pathlib import Path
from PIL import Image,ImageOps
import sys
files=sorted(Path('.').glob(sys.argv[1]))
w=512
h=w*9//16
if len(sys.argv)>3:files=files[::int(sys.argv[3])]
out=Image.new('RGB',(w*2,h*((len(files)+1)//2)))
for i,path in enumerate(files):out.paste(Image.open(path).convert('RGB').resize((w,h),Image.Resampling.LANCZOS),((i%2)*w,(i//2)*h))
out.save('tests/'+sys.argv[2]+'.jpg',quality=94)
