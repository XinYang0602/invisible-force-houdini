from studio import *
from wisps import silk
ff='ffmpeg'
def encoder(name):
    return subprocess.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart','film/'+name+'.mp4'],stdin=subprocess.PIPE)
hero=View(1920,1080,21,-3,310.5)
front=View(822,520,0,0,144)
side=View(822,520,90,0,144)
main=encoder('Nocturne')
tri=encoder('Three_views')
base=Image.new('RGB',(1920,1080),(3,5,8))
for i in range(600):
    p=silk(i/30)
    im=hero.draw(p)
    main.stdin.write(im.tobytes())
    board=base.copy()
    board.paste(Image.fromarray(im[:,425:1495]),(0,0))
    board.paste(Image.fromarray(front.draw(p)),(1080,12))
    board.paste(Image.fromarray(side.draw(p)),(1080,548))
    for x,y,name in [(36,1008,'01    /    THREE-QUARTER'),(1106,484,'02    /    FRONT'),(1106,1020,'03    /    SIDE')]:
        label(board,x,y,name,17,(170,177,189))
    tri.stdin.write(board.tobytes())
    if i==60:
        Image.fromarray(im).save('film/Still.png')
        board.save('film/Views.png')
    if i%60==0:print(i,flush=True)
for proc in (main,tri):
    proc.stdin.close()
    assert proc.wait()==0
