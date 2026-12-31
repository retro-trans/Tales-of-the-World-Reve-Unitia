"""Generate Latin masks for the native RGBA4 sheets and ASCII A8 debug font."""
from functools import lru_cache
from PIL import Image, ImageFont, ImageDraw
from jtex import spread
from ru import raw, unpack, struct, Path, hashlib

face=Path('tools/fonts/Lato/Lato-Bold.ttf')
assert hashlib.sha256(face.read_bytes()).hexdigest()=='8a0aace75d33794eece4b28187bfc1df0bbd2888b5d8a56e01788c8d65d16be1'
license_name='licenses/English-font-OFL.txt'

def tile(x,y,width):
    return ((y//8)*(width//8)+x//8)*64+spread(x%8)+2*spread(y%8)

def glyph(ft,c,limit,height,baseline):
    # Rasterize on an integer baseline before horizontal fitting. Do not
    # stretch narrow letters to fill the previous typeface's extra bearings.
    pad=16
    m=Image.new('L',(64,48))
    ImageDraw.Draw(m).text((pad,pad+baseline),c,fill=255,font=ft,anchor='ls')
    x,y,r,b=m.getbbox()
    pad=min(y,max(pad,b-height))
    ink=m.crop((x,pad,r,pad+height))
    if b-y>height:ink=m.crop((x,y,r,b)).resize((r-x,height),Image.Resampling.LANCZOS)
    width=min(limit,max(round(ft.getlength(c)),ink.width+1))
    available=max(1,width-1) if width>=3 else width
    if ink.width>available:
        ink=ink.resize((available,height),Image.Resampling.LANCZOS)
    out=Image.new('L',(width,height))
    out.paste(ink,((width-ink.width)//2,0))
    return out

@lru_cache(None)
def native(s):
    name='TalesSLG_Font'+s
    b=bytearray(unpack(raw(name+'.bin')))
    t=bytearray(unpack(raw(name+'.jtex')))
    n,w,h,size=struct.unpack_from('<4I',b)
    off,fmt,W,H,pw,ph=struct.unpack_from('<6I',t)
    assert fmt==4 and W==w*16 and H*16==n*h and size==2*n
    fs,base={'':(16,13),'S':(14,12),'SP':(13,12)}[s]
    ft=ImageFont.truetype(face,fs)
    for i,c in enumerate(b[16:16+n*2].decode('utf-16le')):
        if not ('!'<=c<='~' or c=='？'):continue
        pos=16+n*2+2*i
        limit=b[pos+1]
        if not limit:continue
        m=glyph(ft,'?' if c=='？' else c,limit,h,base)
        start=(w-m.width)//2
        b[pos:pos+2]=bytes([start,m.width])
        for y in range(h):
            for x in range(w):
                j=off+2*tile(i%16*w+x,ph-H+i//16*h+y,pw)
                alpha=m.getpixel((x-start,y)) if start<=x<start+m.width else 0
                t[j:j+2]=bytes([240+(alpha+8)//17,255])
    return bytes(b),bytes(t)

def cfnt():
    b=bytearray(unpack(raw('Font.bcfnt')))
    assert b[52:56]==b'TGLP' and b[60:64]==bytes([9,13,11,9])
    assert struct.unpack_from('<I6HI',b,64)==(1024,16,8,3,2,32,32,128)
    assert b[0x4080:0x4084]==b'CWDH' and b[0x41b0:0x41b4]==b'CMAP'
    ft=ImageFont.truetype(face,13)
    for i in range(1,95):
        pos=0x4090+3*i
        step=b[pos+2]
        m=glyph(ft,chr(32+i),min(9,step),13,11)
        b[pos:pos+2]=bytes([(step-m.width)//2,m.width])
        for y in range(13):
            for x in range(9):
                j=128+1024*(i//6)+tile(1+i%3*10+x,1+i%6//3*14+y,32)
                b[j]=m.getpixel((x,y)) if x<m.width else 0
    return bytes(b)

def assets():
    for s in ('','S','SP'):
        for ext,data in zip(('.bin','.jtex'),native(s)):
            yield 'TalesSLG_Font'+s+ext,data
    yield 'Font.bcfnt',cfnt()

def notice():
    return Path('tools/fonts/OFL.txt').read_bytes()

