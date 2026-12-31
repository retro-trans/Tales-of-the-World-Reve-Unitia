from ru import *
from PIL import Image,ImageDraw
def atlas(name,b=None):
    if b is None:b=unpack(raw(name+'.jtex'))
    offset,fmt,w,h,W,H=struct.unpack_from('<6I',b)
    assert fmt==4
    def spread(x):return (x&1)|((x&2)<<1)|((x&4)<<2)
    def index(x,y):return offset+2*((y//8*W//8+x//8)*64+spread(x%8)+2*spread(y%8))
    return Image.frombytes('L',(w,h),bytes((b[index(x,H-h+y)]&15)*17 for y in range(h) for x in range(w)))

def font(suffix,data=None):
    from ofl import native
    name='TalesSLG_Font'+suffix
    b,t=native(suffix) if data is None else data
    sheet=atlas(name,t)
    n,w,h,_=struct.unpack_from('<4I',b)
    chars=b[16:16+n*2].decode('utf-16le')
    metrics=b[16+n*2:]
    out={}
    for i,c in enumerate(chars):
        left,width=metrics[2*i:2*i+2]
        # Blank padding slots must not override the first real space.
        if c in out:continue
        x=i%16*w
        y=i//16*h
        out[c]=(sheet.crop((x+left,y,x+left+width,y+h)),width if width else w//2-2)
    return out
def artwork_font(suffix):
    # Compact word gaps in fixed-size graphics. Runtime text uses the first space.
    face=font(suffix)
    if suffix=='S':face[' ']=(Image.new('L',(0,15)),4)
    return face

def draw(screen,face,s,x,y,limit):
    origin=x
    color='white'
    for t in re.findall(r'鸚[^鵡]*鵡|<@[^>]*>(?:\[[^]]*\])?|.',s,re.S):
        if t.startswith('<@'):continue
        if t.startswith('鸚'):
            color={'鸚c3鵡':'#00ff00','鸚c4鵡':'#80e2ff'}.get(t,'white')
        elif t=='\n':x=origin;y+=18
        else:
            mask,advance=face[t]
            if mask.width:
                screen.paste(color if x+advance<=limit else '#ff5050',(x,y,x+mask.width,y+mask.height),mask)
            x+=advance
def render(write):
    en=json.loads(Path('work/translation/en/ui.en.json').read_text(encoding='utf8'))
    large,small=font(''),font('S')
    for g,i in [(0,29),(0,28),(8,7),(8,25),(8,6)]:
        key=f'sc_MainText0101/{g}/{i}/1'
        print(key,en[key])
        screen=Image.new('RGB',(400,480),'#000000')
        d=ImageDraw.Draw(screen)
        d.rectangle((0,0,399,239),'#33475b')
        d.rounded_rectangle((0,170,399,239),6,'#281a13','#ccbb88')
        draw(screen,large,en[key],42,179,360)
        d.rectangle((40,240,359,479),'#10172b')
        for j,cmd in enumerate(['Move','Attack','Artes','Items','Wait','Talk']):
            draw(screen,small,cmd,56,260+j*24,130)
        draw(screen,small,en['StorySelectInfo/1/0/0'],54,415,345)
        if write:screen.save(f'work/ui/sim-{g}-{i}.png')
if __name__=='__main__':render('--write' in sys.argv)


