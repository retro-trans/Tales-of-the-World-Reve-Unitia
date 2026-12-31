"""Localized rectangles in native pixel coordinates. Preserve button glyphs and frames."""
white='white'
hint='#dcc1a0'
ink='#713416'
gold='#fbe5cb'
teal='#b8f5fa'
navy='#18174a'
def group(color,*entries):
    return [(rect,text,color) for rect,text in entries]
regions={
'Battlebook':group(white,((2,0,82,16),'Battle Book'))+group(hint,((19,17,44,31),'OK'),((62,17,87,31),'Back')),
'Battle_title_btn':[((4,y,102,y+22),'Back to Base',color,edge) for y,color,edge in [(55,'#abaaff',navy),(80,white,'#8586cf')]]+
 [((112,y,230,y+22),'Back to Title',color,edge) for y,color,edge in [(55,'#abaaff',navy),(80,white,'#8586cf')]]+
 [((184,3,256,25),'Back to','#abaaff',navy),((183,27,256,49),'World Map','#abaaff',navy),((4,104,169,126),'Back to World Map',white,'#8586cf')],
'Battle_title':[((325,245,347,505),'.','#00000000'),((349,392,456,414),'.','#00000000'),((325,311,347,505),'And no one ever saw them','#aaaaff',navy,True),((349,394,404,416),'again...','#aaaaff',navy)],
'Chara_name':group(ink,((0,0,98,12),'Lloyd Irving')),
'Mapmenu_info':group(hint,((16,47,90,63),'Battle Book')),
'Upper_common':group(hint,((63,103,87,116),'OK'),((103,103,127,116),'Back'),((143,103,167,116),'Use'),((63,116,147,128),'Level Up')),
'Map_common':group(hint,((93,51,118,65),'Select'),((136,51,161,65),'OK'),((183,71,229,85),'Title'))+
 [((4,68,97,85),'World Map',white,'#26150b'),((100,68,181,85),'Rufres Town',white,'#26150b'),((167,191,183,241),'Shop',hint,None,True)],
'Status_profile':[((3+31*i,y,34+31*i,y+14),'No.'+str(i+1),ink if y==27 else white,white if y==27 else '#301809') for i in range(3) for y in (27,42)],
'BattleU_menu':group(white,((154,132,220,147),'Move Cursor'),((342,225,368,239),'OK'),((342,239,368,253),'Go'),((406,225,454,239),'Support'),((406,239,464,253),'Cancel'),((467,225,512,239),'Deploy')),
}

regions.update({
'Upper_bg':group(hint,((449,39,471,53),'Next'),((424,55,448,69),'OK'),((408,72,476,86),'Start Game'),((424,87,478,101),'Select'),((436,103,506,117),'Character')),
# The status panel samples only the top 12 rows. Match the source's 156 x 11 ink area.
'Name_015natalia':group(ink,((0,0,156,11),'Natalia L.K. Lanvaldear')),
'Saveload_SaveInfo':group(ink,*[((0,y,256,y+15),t) for y,t in [(5,'Saving...'),(29,'Game saved.'),(108,'Initializing save data...'),(132,'Save data initialized.'),(156,'Deleting save data...'),(180,'Save data deleted.'),(317,'Game saved.'),(332,'Returning to title.'),(356,'Loading...'),(380,'Game loaded.')]])+
 group('#e60800',*(( (0,54+i*15,256,69+i*15),t) for i,t in enumerate(['Save data is corrupt.','Existing data will be deleted','and new data created.'])))+
 group('#ff9e00',*[( (0,y+i*15,256,y+i*15+15),t) for y,verb in [(206,'write'),(262,'read')] for i,t in enumerate(['Could not '+verb+' save data.','Leave the card inserted','and turn off the power.'])]),
'Saveload_record':group('#00000000',((94,3,126,16),'.'),((134,3,157,16),'.'))+group(teal,((204,0,256,16),'Records')),
'Saveload_slot':group(teal,((358,0,442,16),'Save/Load'),((340,19,377,34),'Load'),((420,36,473,50),'Clear Data'))+
 group(gold,((452,0,510,15),'Load'),((452,15,510,30),'Save'),((378,19,418,34),'Load'),((379,36,419,50),'Save'))+group(ink,((348,51,478,64),'No save data')),
'Gradeshop':group(teal,((2,1,105,17),'Grade Shop'))+group('#ffd97b',((4,18,95,34),'Grade Left'))+group(gold,((4,35,63,49),'Cost'),((45,51,114,64),'Start Game')),
'Result_menu':group(hint,((19,54,42,70),'Next'),((62,54,107,70),'Skip'))+group(gold,((174,54,224,70),'Results'),((182,88,249,102),'Items'),((181,103,249,119),'EXP')),
'Shop_text':group(gold,((1,0,76,15),'Buy Items'),((78,0,152,15),'Sell Items'),((154,0,256,15),'Upgrade Shop'),((1,16,223,32),'Shop level maxed out!')),
'Item_build':group(gold,((123,0,214,16),'Shop Lv.'),((0,46,156,63),'Next upgrade unlocks')),
'Item_menu':group(teal,((0,7,51,23),'Shop'),((55,7,107,23),'Items'))+group(gold,((57,23,121,36),'Buy'),((126,0,296,13),'Choose a character.'),((296,0,346,13),'Sell'),((352,0,431,13),'Upgrade'),((433,0,512,13),'LV. MAX'),((406,16,431,28),'Qty'),((438,16,463,28),'Held'),((472,16,507,28),'Needed')),
'Equip':group(teal,((37,8,68,24),'Gear'))+group(hint,((344,49,369,63),'Held'),((447,39,482,53),'Off'))+
 group(ink,*[((232+i*28,y,256+i*28,y+14),t) for y,row in [(12,['ATK','DEF','AAT','ADF']),(28,['DEX','AGI','MOV']),(43,['Res','Weak'])] for i,t in enumerate(row)]),
'Logo_para':group(ink,((0,91,25,106),'Res'),((0,108,25,123),'Weak')),
'Lower_dlcinfo':group(ink,*[((2,16*i,245,16*i+15),t) for i,t in enumerate(['Retrieving list...','Checking download code...','Deleting data...','Connecting...'])]),
'Upper_dlc':group(gold,((94,5,127,18),'Diff.'),((54,43,104,57),'Buy'),((54,59,104,73),'Play'),((1,95,108,111),'Play DLC Map'),((1,111,108,127),'Buy DLC Map'),((134,63,243,79),'Play DLC Map'),((134,79,243,95),'Buy DLC Map'))+group(teal,((1,79,87,95),'DLC Shop')),
'Memoryhouse':group(hint,((17,0,90,15),'Character'),((105,0,155,15),'Scene'),((174,0,199,15),'OK'),((219,0,243,15),'Back'),((0,15,181,28),'Choose a partner.'),((0,67,116,80),'Choose a hero.'))+group(teal,((128,28,193,44),'Gallery')),
'Map_menu':group(gold,((92,3,118,17),'Gear'),((3,18,63,32),'Status'),((66,18,101,32),'Skills'),((3,32,51,45),'Items'),((53,32,127,45),'Battle Book'),((3,45,63,58),'Options'))+group(teal,((4,115,90,128),'Melancholium')),
'Mapmenu_menu':group(teal,((0,241,55,256),'Menu'))+[((239,28,254,88),'Move',hint,None,True),((238,151,254,176),'OK',hint,None,True),((238,190,254,252),'Battle Book',hint,None,True)],
'Status_common':group(hint,((150,102,205,115),'Favorite'))+group('#25e9ed',((150,115,205,128),'Favorite')),
'Status_list':group(hint,((470,0,500,14),'Sort'),((288,211,311,226),'OK'),((330,211,353,226),'Back'),((435,32,492,46),'Character'),((378,216,459,229),'Favorites'))+group(teal,((359,119,420,136),'Deployment'),((359,138,392,156),'Left'),((352,231,458,249),'Party List'))+group('#00eeee',((435,48,492,62),'Character'),((378,199,459,213),'Favorites'))+
 [((486,151,504,214),'View Map',hint,None,True)]+
 [((434+i*30,y,461+i*30,y+15),t,col) for y,row in [(96,['PATK','PDEF']),(128,['AATK','ADEF']),(160,['DEX','AGI']),(192,['','MOV'])] for i,t in enumerate(row) if t for col in [white]]+
 [((434+i*30,y+16,461+i*30,y+31),t,'#0ff') for y,row in [(96,['PATK','PDEF']),(128,['AATK','ADEF']),(160,['DEX','AGI']),(192,['','MOV'])] for i,t in enumerate(row) if t],
'Arena_menu':group(teal,((95,98,141,115),'Arena')),
'Lower_dlc':[((243,1,256,74),'Extra Maps',hint,None,True),((243,76,256,117),'Buy',hint,None,True)],
'Sortie_menu':[((109,15,125,61),'Menu','#ffb300',None,True)],
'Common_talk':group(teal,((3,1,65,18),'Warfield'),((72,1,139,18),'Dome')),
})

def row(name,y,h,starts,words,color=teal):
    words=words.split('|')
    assert len(words)==len(starts)-1
    for l,r,t in zip(starts,starts[1:],words):
        if t:regions.setdefault(name,[]).append(((l,y,r,y+h),t,color))
regions['Common_talk']=group(teal,((3,1,66,18),'Mad Shore'),((72,1,138,18),'Void'))
for i,(starts,line) in enumerate([
([0,87,178,263,392,457],'Slumber Woods|Path of Hearts|Rufres Town|Rufres Outskirts|Confusion R.'),
([0,63,129,207,337,425,505],'Obsession|Lonely Peak|Dream Bridge|Rufres Main Gate|Anguish Pool|Groan Marsh'),
([0,81,160,237,305,399,481],'Suspicion|Old Regrets|Envy Ruins|Parting Cliff|Hate Desert|Despair Wastes'),
([0,80,215,263,328,392,473],'Grief Gorge|Melancholium Hall|Void|Lonely Peak|Groan Marsh|Doubt Cave'),
([0,80,144,224,305,389,470],'Regret Castle|Sanctum|Rift|Confusion Tree|Dark Crucible|Wrath Ridge'),
([0,82,161,239,303,382,465],'Fear Grove|Ice Cave of Lies|Crags of Doom|Sorrow Plain|Pride Meadow|Solitude Pass')]):
    row('Common_talk',109+24*i,20,starts,line)
for i,t in enumerate(['1. Slumber Woods','2. Path of Hearts','3. Rufres Town','4. Rufres Outskirts','5. Confusion R.','6. Obsession','7. Lonely Peak','8. Dream Bridge','9. Rufres Main Gate','10. Anguish Pool','11. Groan Marsh','12. Doubt Cave','13. Regret Castle','14. Envy Ruins','15. Parting Cliff']):
    row('Worldmap_name',16*i,16,[0,[87,97,91,126,72,72,72,85,123,98,79,91,91,91,79][i]],t,gold)
for i,t in enumerate(['17. Despair','18. Grief Gorge','19. Melancholium Hall','20. Sanctum','EX1. Fear Grove','EX2. Trap','EX3. Ridge','EX4. Great Tree','EX5. Ice Cave','EX6. Crucible','16. Hate Desert']):
    row('Worldmap_name',16*i,16,[106 if i in (2,10) else 133,[221,227,244,218,228,236,241,241,241,241,233][i]],t,gold)

for i,(starts,line) in enumerate([
([0,77,123,151,242],'World Map|Shop|Arena|Save/Load'),
([0,75,148,222,242],'DLC Shop|1. Fear Grove|2. Deceit Pit|Hall'),
([0,73,147,223,242],'3. Wrath Ridge|4. Great Tree|5. Ice Cave|Hall'),
([0,73,160,241],'6. Crucible|1. Woods|2. Heart Path'),
([0,79,190,242],'3. Rufres Town|4. Rufres Outskirts|Gallery'),
([0,73,136,242],'7. Lonely Peak|8. Bridge|9. Rufres Main Gate'),
([0,59,145,240],'6. Hill|10. Anguish|16. Hate Desert'),
([0,66,145,225],'11. Marsh|12. Cave|13. Castle'),
([0,78,145,227],'14. Ruins|15. Cliff|17. Despair'),
([0,77,143,218,238],'18. Grief Gorge|5. River|20. Sanctum|EX')]):
    row('Mapmenu_name',i*12,12,starts,line,gold)
regions['Mapmenu_name'].append(((243,0,256,117),'19. Melancholium Hall',gold,None,True))
for i,(starts,line) in enumerate([([0,63,127],'1. Sorrow|6. Madness'),([0,75,127],'2. Pride|10. Temple'),([0,75,93,128],'3. Solitude|Hall|5. Me-'),([0,75,128],'7. Crags|lancholium')]):
    row('Mapmenu_Nname',i*16,15,starts,line,gold)
from pathlib import Path
party=next(line.split('=')[1] for line in Path('tools/ui.txt').read_text(encoding='utf8').splitlines() if line.startswith('CharacterData=')).split('|')
solid={}
for i,t in enumerate(party):
    x,y=72*(i//8),24*(i%8)
    solid.setdefault('Status_list',[]).append(((x+21,y+4,x+62,y+17),t,'#3c1908',gold))
for i,t in enumerate(['PATK','PDEF','AATK','ADEF','DEX','AGI','MOV']):
    solid.setdefault('Logo_para',[]).append(((97,i*18,127,i*18+16),t,'#eadfd3',ink))
for i in range(3):
    solid.setdefault('btn_profile',[]).append(((68,5+i*20,111,20+i*20),'Note '+str(i+1),'#ffffbc',ink))
for i in range(2):
    for j,t in enumerate(['Buy','Delete','D/L']):
        solid.setdefault('Lower_dlc',[]).append(((118+56*i,4+j*22,164+56*i,20+j*22),t,'#ffe5b7',ink))
    for j,t in enumerate(['Items','Gear']):
        solid.setdefault('Item_menu',[]).append(((426+40*j,34+i*16,458+51*j,45+i*16),t,'#793d13',white))
solid['Item_menu'] += [((134,17,185,30),'Gald','#ffffff',ink),((259,17,282,30),'Total','#ffffff',ink)]
solid['Item_build']=[((14,5,66,20),'Gald','#ffffff',ink),((14,22,66,37),'Cost','#ffffff',ink)]
solid['Arena_menu']=[((9,204,69,220),'Gald','#ffffff',ink),((176,192,228,208),'Difficulty','#fbe8ce',ink)]
for i in range(2):
    solid['Arena_menu'].append(((189,72+i*16,247,83+i*16),'EX Mission','#773604' if i else '#3c1908',white))



regions["Status_para"]=group(ink,((166,38,194,52),"Wpn"))
regions["Status_profile"]+=group(teal,((141,0,157,12),"yr"))
regions["Lower_dlc"]+=group(hint,((181,113,221,128),"Page"))
for i in range(2):
    regions["Lower_dlc"].append(((227,4+i*46,241,44+i*46),["Owned","Saved"][i],gold,None,True))
    regions["Arena_menu"].append(((105+16*i,136,117+16*i,198),"Missions",white,None,True))
# Illustration callouts embedded within the 34 tutorial panels.
def inset(index,rect,text,bg='#163132',fg=white):
    key='TutorialWindow_'+('Sample_Window' if index<28 else 'menu_Window')+('%02d'%(index%28))
    solid.setdefault(key,[]).append((rect,text,bg,fg))
for i,box,title in [(1,(49,36,100,52),'Move'),(2,(51,31,103,46),'Attack'),(18,(119,158,153,173),'Talk')]:inset(i,box,title,'#009e97')
inset(1,(32,58,95,65),'Attack')
inset(2,(40,22,92,29),'Move')
inset(3,(83,63,163,73),'A Go   B Cancel','#241407')
inset(3,(74,90,120,101),'Lloyd')
inset(3,(166,90,210,101),'Wolf')
for x in [105,213]:
    for i,t in enumerate(['PATK','PDEF','AATK','ADEF','DEX','AGI']):inset(6,(x,6+16*i,x+28,21+16*i),t,'#ebded3',ink)
inset(8,(66,33,160,49),'Demon Fang','#009e97')
inset(8,(55,56,158,71),'Earth Shaker')
for y,t in [(43,'Killer Bee'),(96,'Natalia')]:
    inset(13,(40,y,110,y+14),t,'#10120a')
    inset(13,(189,y,247,y+14),'Asbel','#10120a')
inset(14,(34,141,145,154),'Poison Charm','#361c0a','#ffbf15')
inset(14,(35,156,246,170),'50% chance to prevent poison.','#361c0a')
inset(17,(21,49,121,63),'Tiger Blade','#fffbf4',ink)
inset(17,(21,66,122,81),'First Aid','#fffbf4',ink)
inset(17,(124,94,208,106),'Tiger Blade','#b9eee9','#007586')
inset(17,(97,109,231,121),'Tiger Blade','#432a16','#ffbf15')
for y,t in [(123,'Power     D       Hits     2'),(135,'Range     1       Area     1')]:
    inset(17,(95,y,242,y+12),t,'#533827','#aaf5f7')
inset(17,(95,147,282,160),'[Base] Slash up, then strike down.','#533827')
for x in [45,196]:inset(18,(x,80,x+29,89),'Asbel','#311b0f')
inset(20,(161,118,200,133),'Asbel','#008a80')
for y,t in [(53,'Res'),(70,'Weak')]:inset(24,(93,y,120,y+14),t,'#fffaf4',ink)
for y,t in [(40,'Norma'),(125,'Rubia')]:
    inset(25,(55,y,170,y+13),'A Go     B Cancel','#341f0e')
    inset(25,(49,y+40,101,y+53),t)
    inset(25,(182,y+40,256,y+53),'Wood Golem','#361c0a')
for y in [28,94]:inset(26,(59,y,173,y+13),'A Go     B Cancel','#341f0e')
for box,t,bg in [((54,154,108,165),'World Map','#8a2612'),((53,172,96,182),'Shop','#40200b'),((199,148,233,161),'Skills','#314962'),((189,168,216,180),'Gear','#40200b')]:inset(28,box,t,bg)
inset(31,(21,136,92,149),'6. Obsession','#8a2612')
inset(31,(182,136,255,149),'1. Woods','#314962')
# Static notice, preserving the meaning and order of the supplied notice.
solid['CESA_3DS_W400']=[((50,13,350,45),'Notice','#efefef','#d6411d')]+[
 ((46,y,355,y+23),t,'#efefef','#585858') for y,t in zip([47,70,93,116,139,172,195],
 ['Distributing game software online','without the permission of the rights','holder, or knowingly downloading','an illegally distributed copy,','is strictly prohibited by law.','Thank you for your understanding','and cooperation.'])]



for i,t in enumerate(party):
    x,y=i//32*104,i%32*16
    solid.setdefault('namelabel',[]).append(((x+47,y+1,x+97,y+14),t,'#321b08','white'))
regions['Skill_menu0']=group(teal,((3,1,46,17),'Skills'))+group(gold,((4,36,42,49),'Cost'))
regions['StaffRoll_series']=group(white,((0,228,128,240),'Tales of the World'),((0,240,128,252),'Radiant Mythology 3'))
for n,w in [('Lower_playinfo',10),('playinfo',11)]:
    regions[n]=group('#663011',((0,32,w,43),'Ch'),((0,54,51,64),'Cleared'))
    regions[n].append(((26,32,41,43),'.','#00000000'))


# Common, title and map labels. Preserve all three copyright marks.
regions['Basemap_bg']=[((369,y,r,y+16),t,gold,'#361804') for y,r,t in [
 (8,459,'World Map'),(28,417,'Arena'),(48,421,'Shop'),(68,443,'DLC Shop'),(88,405,'Save'),(108,428,'Gallery')]]
regions['Title_logo']=[((154,233,234,249),'Mutsumi Inomata',white,'#090713'),((246,233,339,249),'Kosuke Fujishima',white,'#090713')]
regions['dammy']=group('#250513',((34,18,108,46),'Status'))
# Clear clipped source lettering and stray edges at the atlas boundaries.
def erase(n,*boxes):
    regions.setdefault(n,[]).extend((b,'.','#00000000') for b in boxes)
erase('Battle_title_btn',(235,100,256,128))
erase('Map_menu',(71,46,128,57),(95,115,128,128),(62,18,66,31))
erase('Worldmap_name',(228,64,244,80),(236,80,245,96))
erase('Common_battleicon',(33,119,128,128),(23,83,38,98))
regions['Common_battleicon']+=group('#006779',((23,83,37,98),'S'))




