# Each block gives top and bottom scanlines, optional heading and body.
blocks={
5:[(102,208,'Over Limit','Damage foes to fill the OVL gauge. At full charge, you can use OVL. The gauge carries over to the next battle.')],
6:[(105,208,'','Over Limit boosts stats for 3 turns. If you know a mystic arte, you can use it now. Using it ends Over Limit.')],
7:[(102,208,'Strike Artes','Some strikes reach beyond normal attack range or deal heavy damage. Unlike spells, they take effect at once.')],
8:[(88,208,'','Strikes cost Artes Points (AP). Stronger strikes cost more. You recover 10% AP at turn start. Items also restore AP.')],
9:[(4,208,'System Menu','Press START to open the menu.~~Objectives shows how to win or lose the current battle.~Battle Book opens the help guide.~Options lets you change text speed and audio levels.~Save records your progress in the current battle.')],
10:[(102,208,'Spells','Spells take time to cast. Some hit a wide area, restore HP, cure ailments or briefly raise stats.')],
11:[(70,208,'Casting Time','Each spell takes a set number of turns to cast. Stronger spells take longer. You are vulnerable while casting, so choose your facing carefully.')],
12:[(6,208,'Enemy Behavior','Check the lower screen to see how each foe picks a target.~~Normal foes tend to target the nearest unit or one that hurt them. Others go after units that use certain actions, like casting spells. Plan around their habits to fight more effectively.')],
13:[(114,208,'Ailments and Stat Changes','Special attacks, strikes and spells can change a unit\'s condition or stats.')],
14:[(1,138,'','Stat changes last 3 turns. Poison, stone and paralysis may cause damage at turn start or limit actions. Cure ailments with spells or items. Gear and skills can prevent them.')],
15:[(18,208,'Unit Strengths','Knowing your units gives you an edge. Send a unit with high P. DEF against a foe with high P. ATK. Cast spells on enemies with low A. DEF. Choose actions that make the most of your strengths.')],
16:[(0,54,'Status Screen','Tap the tabs on the right to change the lower screen.')]+[(y,y+23,'',s) for y,s in zip((59,91,124,157),('       Basic stats','       Learned artes','       Affinity','       Profile'))],
17:[(0,43,'','Tap an arte to see its hit count, area of effect and more.')],
18:[(0,75,'Affinity','Pair allies in battle. Use items or healing artes on certain allies to build affinity.') ,(94,154,'','At the threshold, Talk appears. Use it for an affinity chat. It costs no turn.')],
19:[(9,208,'Affinity Levels','Talk to raise affinity levels for perks like stronger assists and lower AP costs. You must talk before you can gain more affinity. There are three levels. At the highest level, the display reads Lv.MAX.')],
20:[(0,106,'Support','A unit with Support can assist an attack. Press Y on the attack forecast to see who can help.'),(148,208,'','Assists per battle equal your Support level.')],
21:[(0,208,'Requesting Support','Ask for help on single-target attacks only. You cannot request it on attacks that cover two or more tiles, mystic artes or spells that take time to cast.~~An ally can assist with area attacks, healing and buffs. Assist spells cast instantly. Some powerful artes cannot be used to assist.')],
22:[(0,101,'Zone of Control','The ZOC skill slows foes in an area around the unit. With the free cursor, point at a unit and press A to see its ZOC.')],
23:[(4,208,'Using ZOC','Put units with ZOC in front to keep foes away from your back line. They are harder to flank from behind, so they take fewer hits.~~Some foes have ZOC too. Position your units to get behind them.')],
24:[(0,49,'Resistance and Weakness','Units resist some elements and are weak to others.'),(88,208,'','Attacks with a resisted element deal far less damage. Attacks that exploit a weakness deal more. Aim for the element your foe is weak to.')],
25:[(0,36,'Resistance and Weakness','Resisted - Grave (earth)'),(99,121,'','Weak - Fireball (fire)')],
26:[(0,22,'','Normal attack'),(67,88,'','Support attack'),(135,208,'','Artes used in support are usually weaker than when used normally.')],
27:[(33,208,'Choosing a Partner','Each unit can build affinity with several specific partners, but normally only one can reach Lv.MAX. Choose that partner carefully.')],
28:[(0,124,'Base','Prepare for battle at your base. Use L or R to switch between Town for shops and Menu for skills and gear. The lower screen explains each command.')],
29:[(30,208,'Shop Upgrades','In Town, visit the Shop and spend gald on upgrades to expand its stock. If battles get tough, upgrade the shop and improve your gear.')],
30:[(0,208,'Skills','Open Skills in Menu. Spend skill points (SP) earned in battle to learn skills. Each unit can learn different skills. To unlock a new one, use a skill book from Items.~~Some skills are easier for a unit to learn than others, so SP costs vary.')],
31:[(10,104,'World Map','Free and EX maps are now open. Press L or R to switch between Story and Free.')],
32:[(18,208,'Free Maps','Fight Vules on maps you have cleared. Earn EXP, SP and gald in battle. If a story map gives you trouble, use free maps to strengthen your units.')],
33:[(12,208,'EX Maps','Progress through the story to unlock EX maps. Take on strong foes and recruit new allies here. You must win the battle to recruit a character, so prepare at base before you go.')]}
def layout(i,width):
    for top,bottom,title,body in blocks[i]:
        if title:
            yield (5,top,285,top+16),title,True
            top+=17
        lines=[]
        for para in body.split('~'):
            text=''
            for word in para.split(' '):
                new=text+' '+word if text else word
                if width(new)>272:
                    lines.append(text)
                    text=word
                else:text=new
            lines.append(text)
        height=min(16,(bottom-top)//len(lines))
        assert height>=12,(i,height,lines)
        for n,line in enumerate(lines):
            if line:
                x=38 if i==16 and top else 8
                yield (x,top+n*height,282,top+(n+1)*height),line.strip(),False
