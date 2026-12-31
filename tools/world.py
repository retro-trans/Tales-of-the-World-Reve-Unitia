import re,unicodedata
from items import wrap
places='Slumbering Woods|Path of Hearts|Rufres Town|Rufres Outskirts|River of Confusion|Hill of Obsession|Lonely Peak|Bridge of Dreams|Rufres Main Gate|Pool of Anguish|Groaning Marsh|Cave of Doubt|Castle of Regret|Ruins of Envy|Cliff of Parting|Desert of Hatred|Wastes of Despair|Frozen Gorge of Grief|Melancholium Hall|Sanctum of Ruin|Sanctum of Ruin|Plain of Sorrow|Meadow of Pride|Isthmus of Solitude|Bridge of Dreams|Melancholium Hall|Shore of Madness|Castle of Regret|Ruins of Envy|Wastes of Despair|Temple of Chains|Sanctum of Ruin|Sanctum of Ruin|Grove of Fear|Pit of Deceit|Ridge of Wrath|Tree of Confusion|Ice Cave of Lies|Crucible of Tears|Crags of Calamity|Rufres Town|Plain of Sorrow'.split('|')
full='Cress Albane|Leon Magnus|Harold Berselius|Meredy|Lloyd Irving|Colette Brunel|Zelos Wilder|Presea Combatir|Emil Castagnier|Veigue Lungberg|Norma Beatty|Luke fon Fabre|Tear Grants|Guy Cecil|Jade Curtiss|Natalia L.K. Lanvaldear|Rubia Natwick|Luca Milda|Spada Belforma|Yuri Lowell|Estelle|Judith|Rita|Raven|Flynn Scifo|Kohaku Hearts|Asbel Lhant|Sophie|Cheria Barnes|Jude Mathis|Milla Maxwell|Suzu Fujibayashi|Stahn Aileron|Loni Dunamis|Reid Hershel|Marta Lualdi|Annie Barrs|Senel Coolidge|Caius Qualls|Hisui Hearts|Ludger Will Kresnik|Julius Will Kresnik|Tern|Nacht|Dhaos'.split('|')
weapons="Eternal Sword|Chaltier|Genius Harold's Staff|Eternia Melody|Material Blade|Angel Halo|Ether Sword|Gaia Cleaver|Long Sword|Falsivel|Strike Straw|Fonic Blade|Fonic Mace|Jewel of Gardios|Gungnir|Celestial Star|Flower of Life|Broadsword|Red Feather Sword|Second Star|Queen's Rod|Dark Crystal|Aspion|Variable Edge|White Knight Sword|Piria|Steel Sword|Wristlet|Throwing Knife|Tyrant Knuckles|Fair Sword|Blood Cherry|Dymlos|Halberd|Last Fencer|Iron Spinner|Bernadette|Iron Wrist|Beast Soul|Gale Arc|Clan Dual, Clan Weight, Clan Auto|Castor".split('|')
games='Phantasia|Destiny|Destiny 2|Eternia|Symphonia|Symphonia|Symphonia|Symphonia|Dawn of the New World|Rebirth|Legendia|the Abyss|the Abyss|the Abyss|the Abyss|the Abyss|the Tempest|Innocence|Innocence|Vesperia|Vesperia|Vesperia|Vesperia|Vesperia|Vesperia|Hearts|Graces|Graces|Graces|Xillia|Xillia|Phantasia|Destiny|Destiny 2|Eternia|Dawn of the New World|Rebirth|Legendia|the Tempest|Hearts|Xillia 2|Xillia 2|Original|Original|Phantasia'.split('|')
mobs='Polwigle|Redwigle|Bluewigle|PGM Polwigle|Petitpri|Hilaris|Muscipula|Heterodoxa|Negative Plant|Frogger|Red Frogger|Gel Frogger|Bat|Flame Bat|Ice Bat|Poison Bat|Killer Bee|Death Bee|Death Bee Knights|Wolf|Garm Wolf|Ice Wolf|Night Raid|Basilisk|Salamander|Ice Lizard|Mandragora|Dryad|Temple Fighter|Temple Guard|Zombie|Ghoul|Wight|Returner|Poltergeist|Rappon|Shadowgeist|Sting Roper|Red Roper|Green Roper|Medusa Roper'.split('|')
bosses='Stone Golem|Lava Golem|Wood Golem|Sandworm|Yeti|Xaphan|Behemoth|Jabberwock|Ancient Liger|Decarabias|Ankyulapulp|Cave Rex|Tyrant Scorpion|Uniceros|Fear Bronco'.split('|')
def world(edits,terms,read):
    def add(k,s,en):
        assert s not in terms or terms[s]['en']==en,(s,en)
        terms.setdefault(s,dict(en=en,source=k))
        edits[k]=en
    for x in ['StoryMap','StoryRoadmap','WorldMapInfo','StatusParam']:
        for k,s in read(x).items():
            _,g,r,j=k.split('/')
            g,j=int(g),int(j)
            if x=='StatusParam':
                if j==0:add(k,s,full[g])
                if j==1:edits[k]=games[g]
                if j==2 and g<len(weapons):edits[k]=weapons[g]
                if j==4:edits[k]=terms[s]['en']
            elif j==0:add(k,s,places[g])
            elif j==2:
                levels=re.findall('[0-9]+',unicodedata.normalize('NFKC',s))
                edits[k]='Average Vule Level\nEasy %s\nNormal %s\nHard %s'%tuple(levels)
    for x,labels in [('EnemyData',mobs),('BossData',bosses)]:
        for (k,s),en in zip(((k,s) for k,s in read(x).items() if k.endswith('/0/0')),labels):add(k,s,en)
    for x in ['EnemyData','EnemyArtsData','BossData','BossArtsData']:
        for k,s in read(x).items():
            if not k.endswith('/0/0'):continue
            base,_,variant=s.partition('(')
            if base[0:4]=='ヴール・':base=base[4:];prefix='Vule '
            else:prefix=''
            base={'ムスシブラ':'ムスシプラ','レイブン':'レイヴン'}.get(base,base)
            if base in terms:
                suffix={'敵)':' (Foe)','敵2)':' (Foe 2)'}.get(variant,' ('+variant if variant else '')
                edits[k]=prefix+terms[base]['en']+suffix
    for s,en in zip(['ルフレス','レーヴァリア','夢見る目覚めのひと','ヴール'],['Rufres','Revalia','Awakened Dreamers','Vules']):
        terms[s]=dict(en=en,source='sc_MainText0101/8',reference='https://www.abyssalchronicles.com/news/tales-of-the-world-reve-unitia-tactics-game-announced-for-the-nintendo-3ds')




