"""Read-only ZIP, table, font and ID checks. Run from the project root."""
from ru import *
from zipfile import ZipFile
def verify():
    from scene import controls
    translations=json.loads(Path('work/translation/en/ui.en.json').read_text(encoding='utf8'))
    z=ZipFile(ARCHIVE)
    assert z.testzip() is None
    prefix='luma/titles/000400000012F500/romfs/'
    expected=set()
    seen=set()
    todo=[]
    active=[]
    totals=collections.Counter()
    for x in names:
        name=prefix+'IdxRes_'+x+'.dat'
        b=dat(x)
        source,baseline=tables(x,b)
        assert b==baseline
        if name in z.namelist():
            patched=unpack(z.read(name))
            output,again=tables(x,patched)
            assert again==patched
            expected.add(name)
        else:output=source
        assert source.keys()==output.keys()
        for k,s in source.items():
            en=output[k]
            if k in translations:
                assert s!=en and en==translations[k] and token.findall(s)==token.findall(en),k
                assert not jp.search(controls.sub('',en)),k
                if k.startswith('sc_'):
                    expected_tags=controls.findall(s)
                    aliases={'<@RENAME>[ゼロス]':'<@RENAME>[Zelos]','<@RENAME>[ラーフ]':'<@RENAME>[Rahu]','<@RENAME>[二人]':'<@RENAME>[Both]'}
                    assert [aliases.get(t,t) for t in expected_tags]==controls.findall(en),k
                assert jp.search(s) or x.startswith('sc_'),k
                seen.add(k)
            else:
                assert en==s,k
                if jp.search(s):
                    todo.append(k)
                    group=next((g for g in ('sc_Ex','sc_Main','sc_Like') if x.startswith(g)),x)
                    totals[group]+=1
                    if '<@NOTUSED>' not in s:active.append(k)
            if len(sys.argv)>1 and (sys.argv[1] in k or sys.argv[1] in s or sys.argv[1].lower() in en.lower()):
                print(k,repr(s),'=>',repr(en))
    assert seen==set(translations)
    import ofl
    for name,data in ofl.assets():
        assert unpack(z.read(prefix+name))==data and len(data)==len(unpack(raw(name)))
        expected.add(prefix+name)
    assert z.read(ofl.license_name)==ofl.notice()
    expected.add(ofl.license_name)
    from labels import generate
    for name,buf,_ in generate():
        assert unpack(z.read(prefix+name))==buf,name
        assert len(buf)==len(unpack(raw(name)))
        expected.add(prefix+name)
    from filmcheck import replacements
    for name,buf in replacements():
        assert z.read(prefix+name)==buf,name
        expected.add(prefix+name)
    import fixed_text
    for name,blob in fixed_text.generate():
        path=prefix[:-6]+name
        assert z.read(path)==blob
        expected.add(path)
    assert expected==set(z.namelist()) and len(expected)==len(z.namelist())
    print(len(expected),'files;',len(seen),'changed;',len(todo),'remaining candidates;',len(todo)-len(active),'tagged NOTUSED')
    print(totals)
if __name__=='__main__':verify()

