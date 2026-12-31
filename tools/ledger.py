"""Check a build and catalog work by stable source and target fingerprints."""
from scene import *
from check import verify
def collect():
    source=json.loads(Path('work/source/records.json').read_text(encoding='utf8'))
    en=json.loads(Path('work/translation/en/ui.en.json').read_text(encoding='utf8'))
    cached=Path('work/source/drafts.jsonl')
    draft={}
    if cached.exists():
        for line in cached.read_text(encoding='utf8').splitlines():
            item=json.loads(line)
            if source[item['key']]['sha256']==item['sha256']:draft[item['key']]=item
    report={}
    batches={}
    queue={}
    stats=collections.Counter()
    for k,v in source.items():
        s=v['ja']
        if not jp.search(s) and k not in en:continue
        x,g,i,j=k.split('/')
        if k in en:
            state='readback'
        elif '<@NOTUSED>' in s:state='unused'
        elif '<@DIRECTIONS>' in s:state='stage direction'
        elif x.startswith('sc_') and j=='0':state='asset label'
        elif x.startswith('sc_') and not active(s):state='command argument'
        elif x.startswith('sc_'):state='pending dialogue'
        elif x=='StaffRoll_ContentsLayout':state='credit reading pending'
        elif x=='BattleEvent':state='preserved event labels and references'
        elif x=='Battle_Debug':state='developer menu'
        elif x in ('SkillData','BustupParam_Player') and s=='ダミー':state='dummy'
        else:state='other pending'
        stats[state]+=1
        record={'source':v['sha256'],'state':state}
        if k in en:record['target']=hashlib.sha256(en[k].encode()).hexdigest()
        if state=='pending dialogue':
            batch=batches.setdefault(x,[])
            if len(batch)%80==0:queue[x+'-'+str(len(batch)//80+1)]=[]
            bid=x+'-'+str(len(batch)//80+1)
            batch.append(k)
            record['batch']=bid
            row={'key':k,'ja':s,'controls':controls.findall(s)}
            if k in draft:row['suggestion']=draft[k]['en']
            queue[bid].append(row)
        report[k]=record
    print(stats,len(queue),'batches',list(queue)[:2])
    if queue:print(next(iter(queue.values()))[0])
    assert stats['readback']==len(en)
    if '--write' in sys.argv:
        verify()
        dump('work/source/review-queue.json',queue)
        dump('docs/ledger.json',{'version':VERSION,'zip':hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),'totals':stats,'ids':report})
if __name__=='__main__':collect()
