"""Ending credits. See credits_sources.json for provisional readings.

Evidence links for the romanized staff credits are in credits_sources.json.
The table's artist and role IDs index 130 x 12 tiles in Upper_StaffRoll and
Lower_StaffRoll. Headers use 256 x 22 and 238 x 22 respectively. The common
238 px width protects both. Keep the rightmost sprite strip and series logos
outside translated rectangles. The final company line uses a 188 px crop.
"""
from ru import *
from world import full

CAST = """Takeshi Kusao|Taeko Kawata|Toshiyuki Morikawa|Tomokazu Seki|Hikaru Midorikawa|Akira Ishida|Omi Minami|Toshihiko Seki|Akiko Hiramatsu|Katsuyuki Konishi|Nana Mizuki|Masaya Onosaka|Hoko Kuwashima|Nobuyuki Hiyama|Akiko Yajima|Kenichi Suzumura|Kaori Mizuhashi|Chihiro Suzuki|Yukana|Yasunori Matsumoto|Takehito Koyasu|Michiko Neya|Motoki Takagi|Mai Kadowaki|Hiro Shimono|Rie Kugimiya|Akiko Kimura|Yuji Ueda|Marina Inoue|Masaya Matsukaze|Kosuke Toriumi|Mai Nakahara|Lika Morinaga|Aya Hisakawa|Eiji Takemoto|Mamoru Miyano|Takahiro Sakurai|Kana Hanazawa|Shiho Kawaragi|Tsubasa Yonaga|Miyuki Sawashiro|Takashi Kondo|Toru Okawa|Atsumi Tanezaki|Toshiki Masuda""".split('|')
CHARACTERS = [0,31,44,32,1,34,3,33,2,4,5,6,7,9,36,37,10,11,12,13,14,15,38,16,8,35,17,18,25,39,19,20,22,21,23,24,26,27,28,29,30,40,41,42,43]
assert sorted(CHARACTERS)==list(range(len(CAST)))
ROLES = """Sound Direction|Audio Production|Casting Management|Opening Theme|Ending Theme|Sound Effects|Art Management|Writing Support|Story Management|Script|Production|Producer|Storyboards|Animation|Management|Planning Director|Programming|Graphic Design|Event Scripting|Special Thanks|Scenario|Supervision|Animation Mgmt.|Sound Effects|Graphic Design|Supervisors|Tactics Union Staff|Project Support|Technical Support|Network Support|Graphic Design|Trailer Production|Quality Assurance|Sales|Promotion|Tales Channel +|Production||Network Strategy|Promotion|Production|Recording Engineer|Contractor|Mixing Engineer|Director / Boards|Chief Animation Dir.|Animation Director|Color Design|Art Director|Photography|Production Asst.|Animation Producer|Animation Studio|Voice Effects|Direction Support|Production Support""".split('|')
HEADINGS = """Character Design|Cast|Sound|Tactics Union Story Support|Animation|Jupiter Corporation|Bandai Namco Studios Staff|Bandai Namco Games Staff|Special Thanks|Partners|Director|Production Producer|Producer|Supervising Producer|Executive Producers||Character Art|||Chief Producer|General Producers""".split('|')
LINES = {
    2:'Mutsumi Inomata',3:'Kosuke Fujishima',4:'Daigo Okumura (BNS)',
    **dict(zip([*range(7,50),51,52],CAST)),
    56:'X-1 Ltd.',57:'Kazuya Torishima',59:'ONKIO HAUS Inc.',
    60:'Tomoki Ota',61:'Shigeo Sakurai',62:'Hitomi Hagiya',63:'Kumiko Yusa',
    65:'Aoni Production',66:'Yasuaki Sumi',68:'"Shining Darkness"',
    70:'Music & Arr. / Go Shiina (BNS)',71:'Lyrics & Vocals / Nami Nakagawa',
    72:'Performed by Manabe Strings',73:'Koichi Tanimoto',74:'Ayumi Sasaki',
    75:'SLOTH MUSIC Inc.',76:'Kazuto Baba',77:'Ayumi Sasaki',
    80:'Shangri-La Inc.',81:'Toru Okitsu',83:'Shangri-La Inc.',84:'Tsutomu Satomi',86:'Chiharu Hagiwara (BNS)',
    88:'"A Familiar Dream"',90:'Music & Arr. / Go Shiina (BNS)',91:'Lyrics & Vocals / Nami Nakagawa',
    92:'Performed by Koichi Tanimoto',93:'Tadasuke',94:'Yu Manabe',101:'RRJ Inc.',
    109:'Yasuhiro Nakanishi',113:'Miu Kawasaki',114:'Naoki Yamane',119:'Tomoya Takahashi',
    121:'Tokuyuki Matsutake',123:'Kotaro Nakamori',125:'Satoshi Takezawa',127:'Yuji Kaneko',
    129:'Kentaro Kashiwagi (Asura Film)',131:'Kota Motohashi',132:'Yusuke Tsubuki',134:'Futoshi Matsumoto',136:'Asura Film x frame',
    140:'Hirofumi Murakami',142:'Takaaki Hoshiai',144:'Takashi Yokohagi',
    161:'Makoto Nakayama',165:'Takaaki Okuda',166:'Yuko Sekine',167:'Maya Yamada (BNG)',
    169:'Takaaki Okuda',170:'Yuko Sekine',171:'Mari Miyata',172:'Yuichi Sato',173:'Kohei Rokugawa',
    174:'Manami Tanaka',175:'Hideki Hattori',176:'Mika Murakita',178:'Manami Tanaka',
    182:'Mariko Mizutani',184:'Masaya Kobayashi',185:'Naomiki Yanagisawa',186:'Ryuji Odate',187:'Takaharu Suzuki',188:'Tetsukazu Nakanishi',
    189:'Kanako Kakino',190:'Yoshinobu Shimada',191:'Tadashi Sato',203:'Katsushi Obi',205:'Naoki Kawata',206:'Kosuke Itomi',
    210:'Akihide Ono',211:'Masashi Aoyama',212:'Makoto Kochiya',216:'Toru Konno',217:'Kenta Seino',218:'Yasuko Sato',
    219:'Megumi Kitayama',220:'Satomi Oku',221:'Maho Kuwata',222:'Yuya Tomiyama',225:'Kazuhiro Takabayashi',
    226:'Naoki Kumada',227:'Wakako Hazama',228:'Maki Asai',229:'Atsuya Yamamoto',236:'Shohei Mogami',238:'Kazunori Goka',240:'Hayato Kutaragi',
    243:'Kaname Iuchi',244:'Asana Inoki',245:'Miki Tomisawa',246:'Minoru Iwamoto',248:'Kazumasa Koseki',
    250:'Kakuma Abe',253:'Minako Nakanishi',254:'Jun Toyoda',
    256:'Everyone on the team',258:'Everyone who has supported',259:'the Tales of series',
    262:'Pole To Win Inc.',263:'PHOENISYS Inc.',264:'ASATSU-DK Inc.',265:'Cresco Motion Design',
    271:'Akane Ishikawa (BNS)',274:'Maya Yamada',277:'Hideo Baba (BNS)',
    283:'Makoto Asanuma',284:'Toshihiro Nada',285:'Tomoaki Imanishi',286:'Yozo Sakagami',287:'Makoto Yoshizumi',
    290:'Satoshi Oshita',291:'Shin Unozawa',292:'Hajime Nakatani (BNS)',
}
RIGHT={243:'Tetsutaro Hiraoka',244:'Makie Takahashi',245:'Naoko Asano',246:'Satoru Yamada',
       247:'Ryuichi Osada',248:'Takashi Satsukawa',250:'Toru Okatsu'}
TABLE='StaffRoll_ContentsLayout'
def apply(edits,read):
    source=read(TABLE)
    assert len(source)==588
    extra=json.loads(Path('tools/credits_sources.json').read_text(encoding='utf8'))['additionalReadings']
    for key,name in extra.items():
        edits[TABLE+'/'+key]=name
    for j,values in enumerate((LINES,RIGHT)):
        for i,s in values.items():
            k=f'{TABLE}/0/{i}/{j}'
            assert jp.search(source[k]) and k not in edits and s and s.isascii(),k
            edits[k]=s

def generate():
    from jtex import decode
    from preview import artwork_font as font
    from PIL import Image,ImageFilter
    for title in (False,True):
        name='StaffRoll_'+('title' if title else 'subtitle')
        im,b,index,offset=decode(name)
        face=font('' if title else 'S')
        out=bytearray(b)
        words=HEADINGS+['Bandai Namco Games Inc.'] if title else [full[i] for i in CHARACTERS]+ROLES
        assert len(words)==(22 if title else 101)
        for i,text in enumerate(words):
            if not text:continue
            x,y,w,h=(0,i*22,238,22) if title else (i//42*130,i%42*12,130,12)
            if title and i==21:w=188
            box=(x,y,x+w,y+h)
            prev=im.crop(box).getbbox()
            assert prev,(name,i,text)
            # Use the rebuilt English glyphs. Leave margins for the dark keyline.
            mask=Image.new('L',(sum(face[c][1] for c in text),20))
            dx=0
            for c in text:
                glyph,advance=face[c]
                mask.paste(glyph,(dx,0))
                dx+=advance
            mask=mask.crop(mask.getbbox())
            border=2 if title else 1
            scale=min((w-2*border)/mask.width,(h-2*border)/mask.height,1.0)
            assert scale>=.6,(name,i,text,scale)
            if scale<1:mask=mask.resize((round(scale*mask.width),round(scale*mask.height)),Image.LANCZOS)
            alpha=Image.new('L',(w,h))
            alpha.paste(mask,(border,(h-mask.height)//2))
            tile=Image.new('RGBA',(w,h),(18,66,59,0) if title else (0,78,61,0))
            tile.putalpha(alpha.filter(ImageFilter.MaxFilter(1+2*border)))
            tile.paste('#c1fffa' if title else '#8effeb',(0,0,w,h),alpha)
            im.paste(tile,(x,y))
            for dy in range(h):
                for dx in range(w):
                    p=index(x+dx,y+dy+offset)
                    out[p:p+4]=bytes(tile.getpixel((dx,dy)))[::-1]
        # Additional credit sprites are outside the ordinary role grid.
        small=font('S')
        if title:
            captions=[
                ((0,374,256,396),['DynaFont is a registered trademark','of DynaComware Taiwan Inc.']),
                ((0,396,256,418),['This game uses fonts by Morisawa.']),
                ((0,490,256,512),['Tales of the World: Radiant Mythology 3'])]
        else:
            captions=[((390,0,512,15),['Name (game font)']),((260,204,390,218),['The entire team'])]
        for (l,a,r,d),lines in captions:
            tile=Image.new('RGBA',(r-l,d-a))
            height=(d-a)//len(lines)
            for n,s in enumerate(lines):
                m=Image.new('L',(sum(small[c][1] for c in s),15))
                x=0
                for c in s:
                    glyph,step=small[c]
                    m.paste(glyph,(x,0))
                    x+=step
                m=m.crop(m.getbbox())
                m=m.resize((min(m.width,r-l-2),min(m.height,height-1)),Image.LANCZOS)
                tile.paste('white',(1,height*n+(height-m.height)//2,1+m.width,height*n+(height-m.height)//2+m.height),m)
            im.paste(tile,(l,a))
            for y in range(a,d):
                for x in range(l,r):
                    pos=index(x,y+offset)
                    out[pos:pos+4]=bytes(im.getpixel((x,y)))[::-1]

        yield name+'.jtex',bytes(out),im

if __name__=='__main__':
    from scene import width
    data=dat(TABLE);source=tables(TABLE,data)[0]
    e={}
    apply(e,lambda _:source)
    assert tables(TABLE,tables(TABLE,data,e)[1])[0]=={**source,**e}
    print(len(e),'fields read back;',sum(k not in e and bool(jp.search(s)) for k,s in source.items()),'Japanese fields left')
    print('longest',max((width(s),s) for s in e.values()))
    print('two-column maximum',max((width(s),s) for k,s in e.items() if 243<=int(k.split('/')[2])<=254))
    for n,b,im in generate():
        assert unpack(pack(b))==b
        print(n,len(b))
        if '--preview' in sys.argv:im.save('work/source/check-'+n.replace('.jtex','.png'))


