"""Decode the shipped font resources independently of the TrueType rasterizer."""
from ru import *
from PIL import Image, ImageDraw
from preview import font,draw
from scene import controls
from zipfile import ZipFile
from ofl import license_name,notice,face
import string

def simulate():
    z=ZipFile(ARCHIVE)
    prefix='luma/titles/000400000012F500/romfs/'
    def read(n):return unpack(z.read(prefix+n))
    assert z.read(license_name)==notice()
    report={'version':VERSION,'zip':hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
            'source':face.name,'sha256':hashlib.sha256(face.read_bytes()).hexdigest()}
    faces={}
    for s in ('','S','SP'):
        name='TalesSLG_Font'+s
        old=unpack(raw(name+'.bin'))
        b=read(name+'.bin')
        i=16+2*u(b)
        assert b[:i]==old[:i] and len(b)==len(old)
        assert all(a<=c for a,c in zip(b[i+1::2],old[i+1::2]))
        f=font(s,(b,read(name+'.jtex')))
        for c,(g,w) in f.items():
            if '!'<=c<='~' or c=='？':
                assert g.getbbox() and g.width==w and g.getextrema()[1]>=85,(name,c)
        faces[s]=f
    # CFNT TGLP stores 3 by 2 cells per sheet. Unswizzle A8 Morton tiles.
    b=read('Font.bcfnt')
    debug={}
    for i in range(95):
        left,width,step=b[0x4090+3*i:0x4093+3*i]
        assert left+width<=step
        mask=Image.new('L',(step,13))
        for y in range(13):
            for x in range(width):
                a=i%3*10+1+x
                v=i%6//3*14+1+y
                morton=sum((((a>>k)&1)+2*((v>>k)&1))<<(2*k) for k in range(3))
                mask.putpixel((left+x,y),b[128+i//6*1024+(v//8*4+a//8)*64+morton])
        assert bool(mask.getbbox())==bool(i)
        debug[chr(32+i)]=(mask,step)
    faces['debug']=debug
    en=json.loads(Path('work/translation/en/ui.en.json').read_text(encoding='utf8'))
    maxima={}
    count=collections.Counter()
    for key,value in en.items():
        t,group,i,col=key.split('/')
        lines=token.sub('',value).split('\n')
        for s in ('','S'):
            for line in lines:
                for c in set(line):
                    g,w=faces[s][c]
                    assert w>0 and (c.isspace() or g.getbbox()),(key,c)
        if t.startswith('sc_'):
            kind,s,limit,rows='dialogue','',310,3
            lines=controls.sub('',value).split('\n')
        elif t=='BattleBookData' and col=='1':kind,s,limit,rows='book','S',265,9
        elif t=='WorldMapInfo' and col=='1':kind,s,limit,rows='map','S',275,4
        elif t=='StatusProfile' and col=='0':kind,s,limit,rows='profile','S',207,3
        else:continue
        width=max(sum(faces[s][c][1] for c in line) for line in lines)
        assert width<=limit and len(lines)<=rows,(key,width)
        count[kind]+=1
        if width>maxima.get(kind,{}).get('pixels',-1):
            maxima[kind]=dict(pixels=width,limit=limit,key=key)
    report.update(fields=len(en),counts=count,widest=maxima)
    assert count==dict(dialogue=12536,book=30,map=42,profile=44)
    img=Image.new('RGB',(400,480),'#162236')
    d=ImageDraw.Draw(img)
    for j,f in enumerate(faces.values()):
        for line,txt in enumerate(['ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz','0123456789  Il1  O0  gypq  WMi  AV']):
            draw(img,f,txt,12,6+j*60+line*18,399)
    d.rectangle((0,248,399,315),fill='#291913')
    draw(img,faces[''],en['sc_MainText0101/0/29/1'],42,253,360)
    d.rectangle((40,323,359,479),fill='#46342b')
    draw(img,faces['S'],en[maxima['book']['key']],54,327,350)
    img.save('work/ui/ofl-simulation.png')
    print(report)
    dump('docs/font-simulation.json',report)
if __name__=='__main__':simulate()
