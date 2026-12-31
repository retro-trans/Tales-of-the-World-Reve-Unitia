import re,unicodedata
from items import wrap
titles='Wolf Hunt|Killer Bee Hunt|Polwigle Hunt|Frogger Hunt|Wood Golem Hunt|Fangs and Stingers|Forest Vules|Find the Weakness|Baby Froggers Are Polwigles?!|Great Wood Golem Hunt|Wolf Pack|Keep Your Distance|Double Lariat!!|Vules of the Crags|Frogger Outbreak|Strike as They Cast!|Break the Golem Wall|Petitpri Strike Back|Beware of Poison|Haunted House|Ready for Anything?|Temple Knights|The Tower of Druaga|Polwigle Chorus|Frogger Chorus|Frozen Gorge Vules|Wolf Horde|Fire and Ice|Gathering of Giants|Beasts of Light and Dark|Hearts United|Kindred Chords|The Meaning of Birth|Unwavering Conviction|Strength to Protect|Choices Shape the Future|Justice at Any Cost|Raging Dragon|Twin Dragons|Ancient Beast|Beasts of Light and Dark EX|Blazing Giant|Guardian of the Deep|Ancient Beasts|Desert Hunter|Stay on Guard!|Black and White|Two Raging Dragons|Break the Golem Wall EX|Dwellers of the Sands|King of Beasts|Storyweavers 1|Storyweavers 2|Storyweavers 3|Storyweavers 4'.split('|')
def arena(edits,terms,read):
    rewards=dict(zip('属性耐性宝石セット|リミットシンボル|なし|ボトルセット|マントセット|回復セット|ハーブセット|ラブグミ＆ドクログミ|スキル書セット ガード編'.split('|'),'Elemental Gem Set|Limit Symbol|None|Bottle Set|Cape Set|Recovery Set|Herb Set|Love Gel and Skull Gel|Guard Books'.split('|')))
    for k,s in read('ArenaMissionInfo').items():
        _,g,i,j=k.split('/')
        g=int(g)
        if j=='0':edits[k]=titles[g]
        elif j=='1':
            base,_,count=s.partition('×')
            if base not in rewards and base.startswith('スキル書セット '):
                en=('Stat Books ' if 'ステータス' in base else 'Ability Books ')+unicodedata.normalize('NFKC',base[-1])
            else:en=rewards.get(base) or terms[base]['en']
            edits[k]=en+(' x'+str(int(count)) if count else '')
        else:
            if 30<=g<=36:
                en='Tales of '+['Innocence R','Symphonia','the Abyss','Xillia','Graces','Xillia 2','Vesperia'][g-30]+' cast'
            else:en=', '.join(terms[name.strip()]['en'] for name in s.split('：')[1].split('、'))
            edits[k]=wrap('Vule foes - '+en)
