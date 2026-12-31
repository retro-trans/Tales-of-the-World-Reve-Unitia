"""English arte names and effects. Preserve animation keys and empty cells."""
from pathlib import Path
from ru import token

def classify(source,desc):
    # Longest suffix first. Classification is part of the source explanation.
    source=source.strip().replace('\n','')
    for ending,kind in [('秘奥義','Mystic'),('奥義','Arcane'),('秘技','Master'),
                        ('特技','Base'),('武身技','Martial'),('魔技','Spirit'),
                        ('陣術','Field'),('術','Spell')]:
        if source.endswith(ending):
            return '['+kind+'] '+desc
    return desc

def apply(edits,read):
    from localize import fit,small
    source=read('ArtsData')
    lines=Path('tools/artes.txt').read_text(encoding='ascii').splitlines()
    assert len(lines)==415
    for i,row in enumerate(lines):
        idx,name,desc=row.split('|')
        assert int(idx)==i and name and name==name.strip()
        assert sum(small[c] for c in name)<=155,(idx,name)
        desc=classify(source[f'ArtsData/{i}/0/2'],desc)
        for j,text in ((0,name),(2,fit(desc,225,3).replace('\n',' \n'))):
            key=f'ArtsData/{i}/0/{j}'
            assert bool(text)==bool(source[key]) and token.findall(text)==token.findall(source[key]),key
            if text:
                assert key not in edits
                edits[key]=text

if __name__=='__main__':
    from localize import *
    source=tables('ArtsData',dat('ArtsData'))[0]
    lines=Path('tools/artes.txt').read_text(encoding='ascii').splitlines()
    print(len(lines),lines[0],lines[-1])
    for i,line in enumerate(lines):
        idx,n,d=line.split('|')
        assert int(idx)==i and n and d==d.strip() and bool(d)==bool(source[f'ArtsData/{i}/0/2']),line
        if sum(small[c] for c in n)>155:print(idx,n,sum(small[c] for c in n))
        try:fit(classify(source[f'ArtsData/{i}/0/2'],d),230,3)
        except ValueError as e:print(idx,e)
    if len(lines)==415:
        edits={}
        apply(edits,lambda _:source)
        assert tables('ArtsData',tables('ArtsData',dat('ArtsData'),edits)[1])[0]=={**source,**edits}
        print(len(edits),'fields round-trip OK')

