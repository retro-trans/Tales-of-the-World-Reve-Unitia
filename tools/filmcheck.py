"""Check locally captioned movies against the pinned cartridge and time sheets."""
from ru import *
from subtitle import info,audio,folder,cues
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def examine(write=False):
    manifest={}
    for name in sorted(files['Movie']['contents']):
        path=folder/name
        assert raw('Movie/'+path.name)==path.read_bytes()
        target=folder/'subtitled'/path.name
        row={'bytes':path.stat().st_size,'source':digest(path)}
        if name.startswith('TOTW_RU_'):
            assert info(path)==info(target)
            assert audio(path)==audio(target)
            cue=cues(path.stem)
            row.update({'frames':info(path)[0],'audio':audio(path).decode(),'output':digest(target),'patchedBytes':target.stat().st_size,'cues':digest(cue),'dialogueCues':cue.read_text(encoding='utf-8-sig').count('-->')})
            if name.endswith('_OP.moflex'):row['titleCards']=1
        else:row['retention']='opening sequence, no dialogue cues installed'
        print(path.name,row.get('frames'),row.get('dialogueCues'),row.get('patchedBytes'))
        manifest[path.name]=row
    assert len(manifest)==6 and sum('output' in r for r in manifest.values())==5
    if write:dump('docs/movies.json',manifest)
def replacements():
    manifest=json.loads(Path('docs/movies.json').read_text(encoding='utf8'))
    for name,row in manifest.items():
        if 'output' not in row:continue
        target=folder/'subtitled'/name
        assert row['output']==digest(target) and row['source']==hashlib.sha256(raw('Movie/'+name)).hexdigest()
        assert row['cues']==digest(cues(target.stem)),name
        yield 'Movie/'+name,target.read_bytes()
if __name__=='__main__':
    if '--extract' in sys.argv:
        for name in files['Movie']['contents']:
            print(name,len(raw('Movie/'+name)))
            if '--write' in sys.argv:
                folder.mkdir(exist_ok=True,parents=True)
                (folder/name).write_bytes(raw('Movie/'+name))
    else:examine('--write' in sys.argv)

