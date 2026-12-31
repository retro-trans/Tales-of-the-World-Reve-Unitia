from ru import *
from PIL import Image
def spread(x):return (x&1)|((x&2)<<1)|((x&4)<<2)
def decode(name):
    b=unpack(raw(name+'.jtex'))
    offset,fmt,w,h,W,H=struct.unpack_from('<6I',b)
    assert fmt==2
    def index(x,y):return offset+4*((y//8*W//8+x//8)*64+spread(x%8)+2*spread(y%8))
    image=Image.frombytes('RGBA',(w,h),b''.join(b[p:p+4][::-1] for y in range(H-h,H) for x in range(w) for p in [index(x,y)]))
    return image,b,index,H-h
if __name__=='__main__':
    for name in sys.argv[1:]:
        decode(name)[0].save('work/source/'+name+'.png')
