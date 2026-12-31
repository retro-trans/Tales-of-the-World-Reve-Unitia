from scene import *
import unicodedata
font=unpack(raw('TalesSLG_FontS.bin'))
small=dict(zip(font[16:16+2*u(font)].decode('utf16'),font[17+2*u(font)::2]))
small[' ']=5
def book_lines(line):
    from ofl import native
    data=native('S')[0]
    n=u(data)
    widths=dict(zip(data[16:16+n*2].decode('utf-16le'),data[17+n*2::2]))
    widths[' ']=data[17+n*2]
    rows=[]
    for paragraph in line.split('~'):
        current=''
        for word in paragraph.split():
            candidate=(current+' '+word).strip()
            if len(candidate)>44 or sum(widths[c] for c in candidate)>265:
                assert current
                rows.append(current)
                current=word
            else:current=candidate
        rows.append(current)
    assert len(rows)<=9 and all(len(r)<=44 and sum(widths[c] for c in r)<=265 for r in rows)
    return rows

def fit(text,limit=290,lines=4):
    out=[]
    for para in text.split('~'):
        current=''
        for word in para.split():
            proposed=(current+' '+word).strip()
            if sum(small[c] for c in proposed)>limit:
                out.append(current)
                current=word
            else:current=proposed
        out.append(current)
    if len(out)>lines or any(sum(small[c] for c in line)>limit for line in out):raise ValueError(out)
    return '\n'.join(out)
def localize(edits,terms,read):
    expand(edits,read)
    profiles=Path('tools/profiles.txt').read_text(encoding='utf-8-sig').splitlines()
    assert len(profiles)==176
    for n,line in enumerate(profiles):
        import textwrap
        if n%4==0:
            rows=textwrap.wrap(line,24)
            assert len(rows)<=3 and all(sum(small[c] for c in row)<=207 for row in rows),(n,rows)
            edits[f'StatusProfile/{n//4}/0/0']='\n'.join(rows)
        else:
            edits[f'StatusProfile/{n//4}/{n%4-1}/3']=fit(line,200,5)
    terms['エステリーゼ']=dict(en='Estellise',source='LikeText_67',context='full name')
    for src,en,ref in [('ミルミル','Mil-Mil','LikeText_37'),('コハ','Koha','LikeText_89'),('セネセネ','Senny','LikeText_101-152'),('クレすん','Cressy','LikeText_101-152'),('ヴェイくん','Veigy','0305/0/33'),('エッちゃん','Stellie','LikeText_70/1/13'),('エッちゃ～ん','Stellie','LikeText_70'),('エッちゃーん','Stellie','LikeText_70'),('ソフィたん','Soph','0401/0/100'),('ハトスケ','Nacho','0401/0/136'),('ユーくん','Yu-Yu','0407/11/4'),('レッちゃん','Lettie','LikeText_60/0/9')]:
        terms[src]=dict(en=en,source=ref,context="Norma's nickname")
    for name,eng,ref in [('夢守','Dream Keeper','0103/5/42'),('目覚めの世界','Waking World','0103/5/31'),('眠りの壁','Wall of Sleep','0103/5/77'),('育み手','caretaker','0201/0/38'),('継ぎの仔','successor','0204/10/68'),('メランコリウム','Melancholium','0204/10/92'),('ラーフ','Rahu','WorldMapInfo/16'),('夢紬','Dream Weaver','WorldMapInfo/30')]:
        terms[name]=dict(en=eng,source=ref,context='story')
    for name,eng in zip('テルぽん ベルベル ロイどん ガーさん ナッちゃん ビアっち フレっち レヴっち'.split(),'Ternie Bel-Bel Lloydie Guy-Guy Natty Ruby Flynnster Ravey'.split()):
        terms[name]=dict(en=eng,context="Norma's nickname",source='0202/2,0204/10')
    for name,table,count in [('maps','WorldMapInfo',42),('book','BattleBookData',30)]:
        lines=Path('tools/'+name+'.txt').read_text(encoding='utf8').splitlines()
        assert len(lines)==count
        for i,line in enumerate(lines):
            key=f'{table}/{i}/0/'
            if name=='book':
                title,line=line.split('|')
                assert len(title)<=14,title
                edits[key+'0']=title
                rows=book_lines(line)
                edits[key+'1']='\n'.join(rows)
                continue
            import textwrap
            rows=textwrap.wrap(line,27)
            assert len(rows)<=4 and all(sum(small[c] for c in row)<=275 for row in rows)
            edits[key+'1']='\n'.join(rows)
    for k,s in read('StatusProfile').items():
        _,g,i,j=k.split('/')
        if j=='1' and s:edits[k]="My notes!" if g!='42' else "About Tern"
        if j=='2' and s:edits[k]="Tern's Notes "+str(int(i)+1)
    # Keep event suffixes as authored, including the numeric identifiers.
    for table in ['BossData','BossArtsData']:
        for k,s in read(table).items():
            if not k.endswith('/0/0') or k in edits or not jp.search(s):continue
            label=unicodedata.normalize('NFKC',s)
            for src,en in [('ラーフ・ネクリア','Rahu Necria'),('ラーフの落とし子','Rahu Spawn'),('ラーフ','Rahu'),('ナハト','Nacht'),('白','White'),('黒','Black'),('不完全','Incomplete'),('巨大','Giant '),('クリスタル','Crystal'),('デカオタ',' Giant Polwigle'),('宝箱','Chest'),('落とし子','Spawn'),('火の','Fire '),('水の','Water '),('風の','Wind '),('地の','Earth '),('火','Fire'),('橋','Bridge'),('砲台','Cannon'),('増援','Reinforcement'),('雷','Lightning'),('イベント',' Event'),('大','Large')]:
                label=label.replace(src,en)
            assert not jp.search(label),(k,label)
            edits[k]=label
if __name__=='__main__':
    en={k:v for k,v in json.loads(Path('work/translation/en/ui.en.json').read_text(encoding='utf8')).items() if not k.startswith('sc_')}
    localize(en,{},lambda x:tables(x,dat(x))[0])
    print(len(en),en['WorldMapInfo/1/0/1'],en['BattleBookData/12/0/1'],sep='\n')

