from pathlib import Path
import struct, hashlib, json, sys
from pyctr.type.romfs import RomFSReader
from pyctr.fileio import SubsectionIO
VERSION='0.8.0'
ARCHIVE=Path(f'work/output/Reve-Unitia-EN-{VERSION}.zip')
rom, = Path('.').glob('*.3ds')
f=rom.open('rb')
r=RomFSReader(SubsectionIO(f,0x4000+3992*512,1792808*512))
files=r._tree_root['contents']
def raw(x):
    with r.open(x) as stream: return stream.read()
def unpack(b):
    assert b[0]==17
    size=int.from_bytes(b[1:4],'little')
    o=bytearray()
    i=4
    while len(o)<size:
        mask=b[i]
        i+=1
        for bit in range(7,-1,-1):
            if len(o)>=size:break
            if mask>>bit&1:
                h=b[i]>>4
                k={0:3,1:4}.get(h,2)
                v=int.from_bytes(b[i:i+k],'big')
                i+=k
                n=(v>>12)+1 if h>=2 else ((v>>12)&(255 if h==0 else 65535))+(17 if h==0 else 273)
                d=(v&4095)+1
                for _ in range(n):o.append(o[-d])
            else:
                o.append(b[i])
                i+=1
    assert len(o)==size
    return bytes(o)
def dat(x):return unpack(raw('IdxRes_'+x+'.dat'))
def u(b,i=0):return struct.unpack_from('<I',b,i)[0]

import re, collections
def tables(x, b, edits=None):
    p=struct.unpack_from('<%dI'%(u(b)//4),b)
    assert p[-1]==len(b) and sorted(p)==list(p)
    fields=struct.unpack_from('<%dH'%((p[1]-p[0])//2),b,p[0])
    k=fields[0]
    assert len(fields)==k+1 and (len(p)-2)%(k+1)==0
    n=(len(p)-2)//(k+1)
    parts=[bytearray(b[l:h]) for l,h in zip(p,p[1:])]
    rows={}
    for g in range(n):
        count=None
        for j,t in enumerate(fields[1:]):
            z=1+n+j*n+g
            strings=parts[z].decode('utf-16le').split('\0')
            assert strings.pop()==''
            if count==None:count=len(strings)
            assert count==len(strings) and len(parts[g+1])%count==0
            stride=len(parts[g+1])//count
            base=(p[z]-p[z-g])//2
            newbase=sum(map(len,parts[z-g:z]))//2
            parts[z]=bytearray()
            for i,s in enumerate(strings):
                pos=i*stride+t
                assert u(parts[g+1],pos)==base,(g,j,i,stride,t,base,u(parts[g+1],pos))
                key=f'{x}/{g}/{i}/{j}'
                rows[key]=s
                base+=len(s)+1
                struct.pack_into('<I',parts[g+1],pos,newbase+len(parts[z])//2)
                parts[z]+=((edits or {}).get(key,s)+'\0').encode('utf-16le')
    import itertools
    return rows,struct.pack('<%dI'%len(p),*itertools.accumulate(map(len,parts),initial=p[0]))+b''.join(parts)
names=[x[7:-4] for x in files if x.endswith('.dat')]
jp=re.compile('[ぁ-ヿ一-龯０-９Ａ-Ｚａ-ｚｦ-ﾟ]')

def pack(b):
    o=bytearray([17])+len(b).to_bytes(3,'little')
    i=0
    while i<len(b):
        flag=len(o)
        o.append(0)
        for bit in range(7,-1,-1):
            if i==len(b):break
            start=max(0,i-4096)
            # Overlapping matches are legal. Only the start must precede i.
            n=2
            limit=min(272,len(b)-i)
            probe=3
            while probe<=limit:
                match=b.rfind(b[i:i+probe],start,i+probe-1)
                if match<0:
                    limit=probe-1
                    probe=(limit+n+1)//2
                else:
                    dist=i-match-1
                    n=probe
                    probe=min(limit,2*n)
                if n>=limit:break
            if n==2:
                o.append(b[i])
                i+=1
            else:
                o[flag]|=1<<bit
                o+=((((n-1) if n<17 else (n-17))<<12)|dist).to_bytes(2 if n<17 else 3,'big')
                i+=n
    return bytes(o)

def dump(path,obj):
    Path(path).write_text(json.dumps(obj,ensure_ascii=False,indent=1),encoding='utf8')
token=re.compile(r'鸚[^鵡]*鵡|%[0-9.]*l?[ds]|<@[^>]+>')
def build(save):
    import zipfile
    assert hashlib.sha256(rom.read_bytes()).hexdigest()=='0bfa7df944038a8b360d72c8e0078f5da79732365032b1335ea95e00d17c86eb'
    edits={}
    terms={}
    for line in Path('tools/ui.txt').read_text(encoding='utf8').splitlines():
        x,words=line.split('=',1)
        rows,_=tables(x,dat(x))
        assert sum(bool(jp.search(s)) for s in rows.values())==1+words.count("|"),x
        for (key,s),en in zip(((key,s) for key,s in rows.items() if jp.search(s)),words.replace('~','\n').split('|')):
            assert token.findall(s)==token.findall(en) and en,key
            edits[key]=en
            if x in ('CharacterData','ActionMenuInfo') or (x=='BaseMapInfo' and len(s)<10):terms[s]=dict(en=en,source=key)
    from extra import expand
    expand(edits,terms,lambda x:tables(x,dat(x))[0])
    from world import world
    world(edits,terms,lambda x:tables(x,dat(x))[0])
    from arena import arena
    arena(edits,terms,lambda x:tables(x,dat(x))[0])
    from localize import localize
    localize(edits,terms,lambda x:tables(x,dat(x))[0])
    from artes import apply
    apply(edits,lambda x:tables(x,dat(x))[0])
    import credits
    credits.apply(edits,lambda x:tables(x,dat(x))[0])
    for x in ('SkillData','BustupParam_Player'):
        for k,s in tables(x,dat(x))[0].items():
            if s=='ダミー':edits[k]='Dummy'
    from scene import controls
    for k,en in edits.items():
        assert not jp.search(controls.sub('',en)),(k,en)
    # RENAME takes a literal displayed alias. Leave branch keys and actor IDs intact.
    for key,value in list(edits.items()):
        if '<@RENAME>[' in value:
            for a,b in [('ゼロス','Zelos'),('ラーフ','Rahu'),('二人','Both')]:
                edits[key]=edits[key].replace('<@RENAME>['+a+']','<@RENAME>['+b+']')
    for k,s in tables('ArtsData',dat('ArtsData'))[0].items():
        if k.endswith('/0/0') and s and s not in terms:
            terms[s]=dict(en=edits[k],source=k,context='arte')
    print(len(edits),list(edits.items())[:5])
    import ofl
    fonts=[]
    for suffix in ('','S'):
        b=ofl.native(suffix)[0]
        chars=b[16:16+u(b)*2].decode('utf16')
        widths=b[16+u(b)*2:]
        fonts.append(dict(zip(chars,widths[1::2])))
        fonts[-1][' ']=b[17+2*u(b)]
    for en in edits.values():
        assert all(set(token.sub('',en).replace('\n',''))<=font.keys() for font in fonts),en
    stage=Path('work/source/stage')
    folder=Path('luma/titles/000400000012F500/romfs')
    def compressed(filename,data):
        existing=stage/folder/filename
        if existing.exists():
            old=existing.read_bytes()
            if unpack(old)==data:return old
        return pack(data)
    inventory={}
    source={}
    coverage={}
    patch={}
    for x in names:
        b=dat(x)
        rows,out=tables(x,b)
        assert b==out
        keys=[k for k,s in rows.items() if jp.search(s)]
        source.update({k:dict(ja=s,sha256=hashlib.sha256(s.encode()).hexdigest(),tokens=token.findall(s)) for k,s in rows.items() if s})
        done=[k for k in rows if k in edits]
        assert all(token.findall(rows[k])==token.findall(edits[k]) for k in done)
        coverage[x]=dict(candidates=len(keys),inserted=len(done),remaining=sum(k not in edits for k in keys),next=next((k for k in keys if k not in edits),None))
        if done:
            new=tables(x,b,edits)[1]
            blob=compressed('IdxRes_'+x+'.dat',new)
            assert unpack(blob)==new
            assert tables(x,new)[0]=={k:edits.get(k,s) for k,s in rows.items()}
            patch[folder/('IdxRes_'+x+'.dat')]=blob
    for filename,b in ofl.assets():
        patch[folder/filename]=compressed(filename,b)
    patch[Path(ofl.license_name)]=ofl.notice()
    from labels import generate
    for filename,b,_ in generate():
        blob=compressed(filename,b)
        assert unpack(blob)==b
        patch[folder/filename]=blob
    from filmcheck import replacements
    for filename,blob in replacements():
        patch[folder/filename]=blob
    import fixed_text
    for filename,blob in fixed_text.generate():patch[folder.parent/filename]=blob
    print(len(patch),'assets',sum(len(b) for b in patch.values()),'bytes')
    if not save:return
    for directory in (ARCHIVE.parent,Path('work/glossary'),Path('work/ui'),Path('work/translation/en'),stage):
        directory.mkdir(parents=True,exist_ok=True)
    def visit(tree,path=''):
        for name,e in tree.items():
            if e['type']=='dir':visit(e['contents'],path+name+'/')
            else:inventory[path+name]=e['size']
    visit(files)
    dump('work/source/inventory.json',inventory)
    dump('work/source/records.json',source)
    dump('work/glossary/terms.json',terms)
    dump('work/translation/en/ui.en.json',edits)
    dump('docs/coverage.json',coverage)
    dump('work/ui/widths.json',{k:[max(sum(font[c]+1 for c in line) for line in token.sub('',en).split('\n')) for font in fonts] for k,en in edits.items()})
    outpath=ARCHIVE.with_suffix('.tmp')
    with zipfile.ZipFile(outpath,'w') as z:
        for name,blob in patch.items():z.writestr(zipfile.ZipInfo(name.as_posix()),blob)
    with zipfile.ZipFile(outpath) as z:
        assert not z.testzip()
        for name,blob in patch.items():
            assert z.read(name.as_posix())==blob
        z.extractall(stage)
    assert {p for p in (stage/folder.parent).rglob('*') if p.is_file()}=={stage/k for k in patch if folder.parent in k.parents}
    outpath.replace(ARCHIVE)
if __name__=='__main__':build('--write' in sys.argv)









