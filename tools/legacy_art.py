"""Fixed-size RGBA4 labels on legacy menu sheets and an ETC1A4 status button."""
from art_audit import render
from jtex import spread
from ru import *
from PIL import Image, ImageFilter
import subprocess

def generate():
    from preview import artwork_font as font
    face=font('')
    def mask(t,w,h):
        m=Image.new('L',(sum(face[c][1] for c in t),20))
        x=0
        for c in t:
            glyph,dx=face[c]
            m.paste(glyph,(x,0))
            x+=dx
        m=m.crop(m.getbbox())
        scale=min(w/m.width,h/m.height)
        return m.resize((round(m.width*scale),round(m.height*scale)),Image.LANCZOS)
    for name in ['DummyCommonTitle.jtex','DummyStatePara.jtex']:
        b=bytearray(unpack(raw(name)))
        off,fmt,w,h,W,H=struct.unpack_from('<6I',b)
        assert fmt==4 and (w,h)==(W,H)
        im=render(b)
        def write(box,t,button=False):
            l,a,r,d=box
            mw,mh=r-l,d-a
            tile=Image.new('RGBA',(mw,mh))
            if button:
                for y in range(mh):
                    for x in range(mw):tile.putpixel((x,y),im.getpixel((r+1,a+y)))
            m=mask(t,mw-4,mh-4)
            pos=((mw-m.width)//2 if button else 2,(mh-m.height)//2)
            alpha=Image.new('L',(mw,mh))
            alpha.paste(m,pos)
            tile.paste('#783e23',(0,0,mw,mh),alpha.filter(ImageFilter.MaxFilter(3)))
            tile.paste('white',(0,0,mw,mh),alpha)
            im.paste(tile,(l,a))
            for y in range(a,d):
                for x in range(l,r):
                    p=off+2*((y//8*W//8+x//8)*64+spread(x%8)+2*spread(y%8))
                    struct.pack_into('<H',b,p,sum((v>>4)<<shift for v,shift in zip(im.getpixel((x,y)),[12,8,4,0])))
        if name.startswith('DummyState'):
            for i,t in enumerate(['P. Attack','P. Defense','A. Attack','A. Defense','Dexterity','Agility','Move','Resists','Weak to']):
                write((278,130+33*i,414,163+33*i),t)
            write((0,450,77,482),'Weapon')
            write((0,482,80,512),'Gear')
            write((0,107,179,130),'Stats')
        else:
            for x,y,t in [(715,532,'Foe'),(846,747,'Ally'),(852,798,'Foe'),(955,798,'Ally')]:
                write((x,y,x+52,y+34),t,True)
        yield name,bytes(b),render(b)
    name='ButtonHelpDummy.bctex'
    b=unpack(raw(name))
    assert b[:4]==b'CGFX' and u(b,252)==13 and len(b)==11264
    m=mask('Status',61,13)
    alpha=Image.new('L',(64,16))
    alpha.paste(m,((64-m.width)//2,(16-m.height)//2))
    out=subprocess.check_output(['py','-3.11','-B','tools/etc_button.py'],input=b+alpha.tobytes())
    assert len(out)==len(b)+128*64*4 and out[:384]==b[:384]
    yield name,out[:len(b)],Image.frombytes('RGBA',(128,64),out[len(b):])
if __name__=='__main__':
    for name,b,im in generate():
        print(name,len(b))
        im.thumbnail((768,768))
        im.save('work/source/legacy-'+name.split('.')[0]+'.png')
