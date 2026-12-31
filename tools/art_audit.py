from ru import *
import numpy as np
from PIL import Image,ImageDraw
from zipfile import ZipFile
def render(b):
    off,fmt,w,h,W,H=struct.unpack_from('<6I',b)
    if fmt==4:
        p=np.frombuffer(b,dtype='<u2',offset=off,count=W*H).reshape(H//8,W//8,2,2,2,2,2,2).transpose(0,2,4,6,1,3,5,7).reshape(H,W)
        return Image.fromarray(np.stack([((p>>s)&15)*17 for s in (12,8,4,0)],axis=2).astype('uint8')[H-h:,:w])
    if fmt==6 and set(b[off:])=={255}:return Image.new('RGBA',(w,h),'white')
    if fmt==3 and w==h==8:return Image.new('RGBA',(w,h),'black')

    assert fmt==2,(fmt,w,h)
    pixels=np.frombuffer(b,dtype='uint8',offset=off,count=W*H*4)
    pixels=pixels.reshape(H//8,W//8,2,2,2,2,2,2,4).transpose(0,2,4,6,1,3,5,7,8).reshape(H,W,4)
    return Image.fromarray(pixels[H-h:,:w,::-1])
if __name__=='__main__':
    z=ZipFile(ARCHIVE)
    base='luma/titles/000400000012F500/romfs/'
    names=sorted((p for p in files if p.endswith('.jtex')),key=lambda p:(bool(re.match('([0-9]|Support|Common_bg|enemy|.*[0-9]\.jtex)',p)),p))
    results={}
    for i,p in enumerate(names):
        if i%20==0:
            sheet=Image.new('RGB',(1040,900),'#696969')
            draw=ImageDraw.Draw(sheet)
        x,y=i%4*260,i%20//4*180
        name=p[:-5]
        patched=base+p in z.namelist()
        b=unpack(z.read(base+p) if patched else raw(p))
        results[name]=[i,patched,*struct.unpack_from('<3I',b,4)]
        draw.text((x,y),str(i)+' '+name,'cyan' if patched else 'white')
        try:im=render(b)
        except AssertionError:print(name,results[name]);continue
        im.thumbnail((258,163))
        sheet.paste(im,(x,y+15),im)
        if i%20==19 or i==len(names)-1:sheet.save('work/source/sheet%d.png'%(i//20))
    if '--write' in sys.argv:dump('docs/art.json',dict(version=VERSION,columns=['index','replaced','format','width','height'],textures=results))

