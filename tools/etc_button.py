"""Repack affected ETC1 blocks and their three smaller mip levels. Update label alpha."""
import sys,etcpak,texture2ddecoder
from PIL import Image
data=bytearray(sys.stdin.buffer.read())
mask=Image.frombytes('L',(64,16),bytes(data[11264:]))
del data[11264:]
def blocks(level):
    w,h=128>>level,64>>level
    offset=384+sum(8192>>(2*j) for j in range(level))
    for y in range(0,h,8):
        for x in range(0,w,8):
            for i in range(4):
                yield offset,x+4*(i%2),y+4*(i//2)
                offset+=16
def decode(level):
    im=Image.new('RGBA',(128>>level,64>>level))
    for p,x,y in blocks(level):
        colors=texture2ddecoder.decode_etc1(bytes(data[p+8:p+16][::-1]),4,4)
        block=Image.frombytes('RGBA',(4,4),colors,'raw','BGRA')
        a=int.from_bytes(data[p:p+8],'little')
        block.putalpha(Image.frombytes('L',(4,4),bytes(17*((a>>(4*(4*i+j)))&15) for j in range(4) for i in range(4))))
        im.paste(block,(x,y))
    return im
im=decode(0)
for y in range(5,32):
    for x in range(32,104):im.putpixel((x,y),im.getpixel((108,y)))
im.paste('#26112b',(39,9,103,25),mask)
for n in range(4):
    w,h=128>>n,64>>n
    frame=im.resize((w,h),Image.Resampling.LANCZOS)
    rgb=etcpak.compress_etc1_rgb(frame.tobytes(),w,h)
    for p,x,y in blocks(n):
        if x*2**n>=104 or (x+4)*2**n<=32 or y*2**n>=32 or (y+4)*2**n<=5:continue
        j=8*(y//4*(w//4)+x//4)
        data[p+8:p+16]=rgb[j:j+8][::-1]
        if n==0 and 32<=x<104:
            a=sum((frame.getpixel((x+i,y+k))[3]//17)<<(4*(4*i+k)) for i in range(4) for k in range(4))
            data[p:p+8]=a.to_bytes(8,'little')
sys.stdout.buffer.write(data+decode(0).tobytes())


