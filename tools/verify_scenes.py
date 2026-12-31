"""Check all native dialogue columns including punctuation outside the Japanese scan."""
from scene import controls,width
from ru import Path,json,collections,dump,sys,VERSION
source=json.loads(Path('work/source/records.json').read_text(encoding='utf8'))
targets=json.loads(Path('work/translation/en/ui.en.json').read_text(encoding='utf8'))
cols=collections.defaultdict(int)
for key in source:
    table,_,_,col=key.split('/')
    if table.startswith('sc_'):cols[table]=max(cols[table],int(col)-1)
cols['sc_MainText0500']=1  # No populated final column in the sparse record dump.
counts=collections.Counter()
issues=[]
for key,row in source.items():
    table,_,_,col=key.split('/')
    if table not in cols or int(col)!=cols[table]:continue
    s=row['ja']
    if key not in targets:
        if '<@NOTUSED>' in s or '<@DIRECTIONS>' in s:continue
        if controls.sub('',s).strip() not in ('','<CHARIN>','<CHAROUT>'):issues.append((key,repr(controls.sub('',s)[:12])))
        continue
    lines=targets[key].split('\n')
    if len(lines)>3 or max(map(width,lines))>310:issues.append((key,'bounds'))
    counts[table]+=1
print(len(cols),len(counts),sum(counts.values()),len(issues),issues[:10])
for family in ['Main','Like','Ex']:
    print(family,sum(v for k,v in counts.items() if k.startswith('sc_'+family)))
assert len(counts)==len(cols)==190 and not issues
if '--write' in sys.argv:dump('docs/scenes.json',{'version':VERSION,'dialogueFields':counts})

