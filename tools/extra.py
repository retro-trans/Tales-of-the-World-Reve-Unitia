import unicodedata,re
from items import skills,items,effects,wrap
def expand(edits,terms,read):
    def put(k,s,en,gloss=False):
        edits[k]=en
        if gloss:terms[s]=dict(en=en,source=k)
    inventory=list(items())
    for k,s in read('ItemData').items():
        _,g,i,j=k.split('/')
        put(k,s,wrap(inventory[int(g)][int(j)]).replace('\n',' \n'),j=='0')
    for k,s in read('SkillData').items():
        _,g,i,j=k.split('/')
        g=int(g)
        if g>=38 or s=='ZOC':continue
        if j=='2':
            en=wrap(effects[g])
            values=re.findall(r'Lv[123]:([^】]+)',unicodedata.normalize('NFKC',s))
            if values:
                assert len(values)==3
                en+='\n'+' '.join('L%d '%i+v.replace('回','x').replace('倍','x') for i,v in enumerate(values,1))
        else:en=skills[g] if g!=37 else 'Zone of Control'
        put(k,s,en,j=='0')
    for x in ['CharaArtsData','BustupParam_Player','EquipData']:
        for k,s in read(x).items():
            if s in terms:put(k,s,terms[s]['en'])
            elif x=='EquipData':raise ValueError(k)
    print(list(edits.items())[-3:],edits['SkillData/1/0/2'])
    from pathlib import Path
    for chapter in ('0101','0102'):
        x='sc_MainText'+chapter
        scene=read(x)
        controls=re.compile('鸚[^鵡]*鵡|<@[^>]+>(?:\\[[^]]*\\])?')
        for line in Path(f'tools/main{chapter}.txt').read_text(encoding='utf8').splitlines():
            row,en=line.split(' ',1)
            k=x+'/'+row+'/1'
            tags=controls.findall(scene[k])
            assert len(tags)==en.count('@'),(k,tags)
            it=iter(tags)
            final=re.sub('@',lambda _:next(it),en.replace('~','\n'))
            assert controls.findall(final)==tags and k not in edits
            put(k,scene[k],final)
        for k,s in scene.items():
            if k.endswith('/1') and jp_active(s) and k not in edits:raise ValueError(k)

def jp_active(s):
    return not s.startswith('<@NOTUSED>') and re.search('[ぁ-ヿ一-龯]',s)


