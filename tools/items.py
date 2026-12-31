import textwrap
skills='Vitality|Spirit|Strength|Magic|Defense|Resistance|Dexterity|Evasion|Dash|Fire Guard|Water Guard|Wind Guard|Earth Guard|Light Guard|Dark Guard|Guard|Magic Guard|Guard Plus|Magic Guard Plus|Critical|Critical Keep|Nice Guy|Charm|Immunity|Natural Recovery|Limiter|Good Job|Luck Plus|Happiness|Guardian|Defender|Single Hit|Multi-Hit|AP Plus|Hit and Run|Counter|Support|ZOC'.split('|')
stats=['max HP','max AP','P. ATK','A. ATK','P. DEF','A. DEF','DEX','AGI','Move']
elements='fire water wind earth light dark'.split()
effects=['Boosts '+s+'.' for s in stats]+['Raises '+s+' resistance.' for s in elements]+[
'Chance to cut non-spell damage by 20%.','Chance to cut spell damage by 20%.','Guard blocks more damage.','Magic Guard blocks more damage.','Raises critical hit rate.','All attacks land critical hits in Over Limit.','Gain extra affinity.','Gain extra affinity.','Chance to prevent ailments.','Cures ailments after three active turns.','Extends Over Limit by one turn.','Boosts HP recovery from items.','Multiplies enemy drop rates by 1.1.','Earn 10% more EXP.','Chance to cover nearby allies at affinity Lv1 or higher.','Reduces damage taken when covering allies.','Boosts single-hit artes.','Multi-hit artes fill the OVL gauge faster.','Recover more AP each active turn.','If you attack or use an item before moving, you can still move this turn.','Chance to counter with a normal attack when hit.','Assist the active unit when it attacks.','Strengthens your zone of control.']
def wrap(s):
    return textwrap.fill(s,32,break_on_hyphens=False)
def items():
    for fruit,amount in zip(['Apple','Orange','Lemon','Pineapple'],['500 HP','10 AP','1000 HP','20 AP']):
        yield fruit+' Gel',f'A {fruit.lower()} gel that restores {amount}.'.replace('A apple','An apple').replace('A orange','An orange')
    yield 'Treat','Restores 500 HP to all allies in range.'
    yield 'Specific','Restores 10 AP to all allies in range.'
    yield 'Elixir','Revives, fully restores HP and cures all ailments.'
    yield 'Life Bottle','Revives with 30% of max HP.'
    yield 'Panacea Bottle','Cures all ailments.'
    yield 'Liqueur Bottle','Prevents ailments for 3 turns.'
    for name,s in zip(['Flare','Hard','Technical','Speed'],['P. ATK and A. ATK','P. DEF and A. DEF','DEX','AGI']):
        yield name+' Bottle',f'Raises {s} by 30% of base for 3 turns.'
    yield 'Mabo Curry','A spicy dish that fully restores AP.'
    yield 'Hourglass','Stops one foe from acting for 3 turns.'
    yield 'Love Gel','A sweet gel. Maxes out affinity with the recipient for the current level.'
    yield 'Skull Gel','A bitter gel. Lowers affinity with the recipient by one level.'
    for i,name in enumerate('Sage Savory Lavender Chamomile Verbena Basil Jasmine Saffron'.split()):
        yield name,f'An herb that raises {stats[i]} by {100 if i==0 else 10}.'
    for skill in skills:
        yield skill+' Book','Teaches '+skill+'.'
    yield 'Black Onyx','A black gem. Raises max HP by 30% of base.'
    yield 'Moonstone','A milky gem. Raises max AP by 15% of base.'
    for e,name,color in zip(elements,'Garnet Aquamarine Opal Ruby Diamond Amethyst'.split(),'purplish-red pale-blue rainbow scarlet clear violet'.split()):
        yield name,f'A {color} gem. Raises {e} resistance by 50%.'
    yield 'White Mist','Lowers your accuracy and enemy accuracy by 10%.'
    for name,s in zip(['Poison','Seal','Stone','Paralysis'],['poison','sealing','petrification','paralysis']):
        yield name+' Charm','50% chance to prevent '+s+'.'
        yield name+' Check','Prevents '+s+'.'
    yield 'World Check','Reduces the risk of all ailments.'
    yield 'Amulet','Prevents all ailments.'
    yield 'Heal Bangle','Recover 10% of max HP for each foe defeated.'
    yield 'Mental Bangle','Recover 5% of max AP for each foe defeated.'
    yield "Demon's Mark",'Earn 1.5x EXP but remain poisoned.'
    yield "Demon's Symbol",'Earn double EXP but stay poisoned and take double damage.'
    for name,s in zip('Attack Magic Protect Resist Dexterity Agility'.split(),stats[2:]):
        for suffix,pct in [(' Mark',10),(' Symbol',20)]:
            yield name+suffix,f'Raises {s} by {pct}% of base.'
    yield 'Limit Symbol','Fills the OVL gauge faster.'
    yield 'Holy Symbol','Recover 5% of max HP each active turn.'
    for name,pct in zip(['Boots','Iron Leggings','Silver Leggings','Gold Leggings','Persian Boots'],[3,5,8,10,15]):
        yield name,f'Raises P. DEF, A. DEF and AGI by {pct}% of base.'
    yield 'Winged Boots','Move +1.'
    yield 'Jet Boots','Move +2.'
    for e in elements:
        yield e.title()+' Cape',f'Raises {e} resistance by 25%.'
    for name,pct in [('Exceed',5),('Zeceed',10)]:
        yield name,f'Recover {pct}% more AP at turn start and when waiting without acting.'
    for name,m in [('Sephira',1.5),('Blue Sephira',2)]:
        yield name,f'Earn {m}x gald. Does not stack with similar effects.'
    yield 'Monocle','Multiplies enemy item drop rates by 1.5.'
    yield "Hunter's Monocle",'Doubles enemy item drop rates.'
    for name,effect in zip('Noishe Mieu Coda Repede Mecha-Sophie Teepo Rollo'.split(),['Raises AGI by 20% of base and Move by 1.','Lowers enemy accuracy by 15%.','Raises max HP by 15% of base. Recover 10% HP per foe defeated.','Raises accuracy by 15%.','Raises P. ATK and P. DEF by 20% of base.','Raises A. ATK and A. DEF by 20% of base.','Earn 1.2x skill points.']):
        yield name+' Plush',effect
