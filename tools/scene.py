"""Inspect and verify dialogue in scene order. Preserve commands and their arguments."""
from ru import *
controls=re.compile(r'鸚[^鵡]*鵡|<@[^>]+>(?:\[[^]]*\])?')
b=unpack(raw('TalesSLG_Font.bin'))
advance=dict(zip(b[16:16+2*u(b)].decode('utf-16le'),b[17+2*u(b)::2]))
advance[' ']=6
def width(s):
    return sum(advance[c] for c in controls.sub('',s))
def wrap(s,limit=310):
    # Hold arguments with embedded spaces together.
    result=[]
    for para in s.split('~'):
        words=re.sub(controls,lambda m:m[0].replace(' ','\x01'),para).split(' ')
        line=''
        for w in words:
            w=w.replace('\x01',' ')
            candidate=(line+' '+w if line else w)
            if line and width(candidate)>limit:
                result.append(line)
                line=w
            else:line=candidate
        result.append(line)
    return '\n'.join(result)
def active(s):
    return '<@DIRECTIONS>' not in s and '<@NOTUSED>' not in s and bool(jp.search(controls.sub('',s)))
def table(file):
    aliases={'main':'MainText','ex':'ExText','like':'LikeText_'}
    kind,number=re.fullmatch('(main|ex|like)([0-9]+)',file.stem).groups()
    x='sc_'+aliases[kind]+number
    return x,str(max(int(k.split('/')[-1]) for k in tables(x,dat(x))[0])-1)
def expand(edits,read,verbose=False):
    for file in sorted(Path('tools').glob('*.txt')):
        if not re.fullmatch('(main|ex|like)[0-9]+',file.stem) or file.stem in ('main0101','main0102'):continue
        x,j=table(file)
        scene=read(x)
        issues=[]
        for line in file.read_text(encoding='utf-8-sig').splitlines():
            if not line.strip():continue
            row,en=line.split(' ',1)
            k=x+'/'+row+'/'+j
            tags=controls.findall(scene[k])
            assert len(tags)==en.count('@'),(k,tags,en)
            it=iter(tags)
            final=wrap(re.sub('@',lambda _:next(it),en))
            assert controls.findall(final)==tags and k not in edits and final!=scene[k],k
            if len(final.splitlines())>3 or max(map(width,final.splitlines()))>310:
                issues.append((row,controls.sub('',final).replace('\n','/')))
            edits[k]=final
        missing=[k for k,s in scene.items() if k.endswith('/'+j) and active(s) and k not in edits]
        if verbose:print(file.stem,len(scene)//(int(j)+2),'rows',len(issues),'layout issues',issues,'missing',missing[:5])
        assert not (issues or missing) or verbose,(issues,missing)
def inspect(file,start=0,end=100000):
    x,j=table(Path(file))
    a=tables(x,dat(x))[0]
    rows=[(k,s) for k,s in a.items() if k.endswith('/'+j)]
    print(x,len(rows))
    for k,s in rows[start:end]:
        if '<@NOTUSED>' in s or '<@DIRECTIONS>' in s:continue
        txt=controls.sub('@',s).replace('\n','')
        if txt.strip('@'):print('/'.join(k.split('/')[1:3]),txt)
if __name__=='__main__':
    if len(sys.argv)>1:inspect(sys.argv[1],*map(int,sys.argv[2:]))
    else:expand({},lambda x:tables(x,dat(x))[0],True)

